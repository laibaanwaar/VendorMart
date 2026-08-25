import re

from django.contrib.auth import get_user_model
from django.contrib.auth.password_validation import validate_password
from django.core.exceptions import ValidationError as DjangoValidationError
from django.db import transaction
from rest_framework import serializers

from .models import EmailOTP


User = get_user_model()


class CustomerRegisterSerializer(serializers.ModelSerializer):
    first_name = serializers.CharField(
        required=True,
        max_length=150,
    )

    last_name = serializers.CharField(
        required=True,
        max_length=150,
    )

    email = serializers.EmailField(
        required=True,
    )

    password = serializers.CharField(
        write_only=True,
        required=True,
        min_length=8,
        max_length=12,
        trim_whitespace=False,
        style={"input_type": "password"},
    )

    confirm_password = serializers.CharField(
        write_only=True,
        required=True,
        min_length=8,
        max_length=12,
        trim_whitespace=False,
        style={"input_type": "password"},
    )

    class Meta:
        model = User
        fields = (
            "first_name",
            "last_name",
            "email",
            "password",
            "confirm_password",
        )

    def validate_first_name(self, value):
        value = value.strip()

        if not value:
            raise serializers.ValidationError(
                "First name is required."
            )

        if not re.fullmatch(r"[A-Za-z\s'-]+", value):
            raise serializers.ValidationError(
                "First name can only contain letters."
            )

        return value

    def validate_last_name(self, value):
        value = value.strip()

        if not value:
            raise serializers.ValidationError(
                "Last name is required."
            )

        if not re.fullmatch(r"[A-Za-z\s'-]+", value):
            raise serializers.ValidationError(
                "Last name can only contain letters."
            )

        return value

    def validate_email(self, value):
        email = value.strip().lower()

        if User.objects.filter(email__iexact=email).exists():
            raise serializers.ValidationError(
                "An account with this email already exists."
            )

        return email

    def validate_password(self, value):
        if len(value) < 8:
            raise serializers.ValidationError(
                "Password must contain at least 8 characters."
            )

        if len(value) > 12:
            raise serializers.ValidationError(
                "Password cannot contain more than 12 characters."
            )

        if not re.search(r"[A-Z]", value):
            raise serializers.ValidationError(
                "Password must contain at least one uppercase letter."
            )

        if not re.search(r"[a-z]", value):
            raise serializers.ValidationError(
                "Password must contain at least one lowercase letter."
            )

        if not re.search(r"\d", value):
            raise serializers.ValidationError(
                "Password must contain at least one number."
            )

        if not re.search(r"[^A-Za-z0-9]", value):
            raise serializers.ValidationError(
                "Password must contain at least one special character."
            )

        if re.search(r"\s", value):
            raise serializers.ValidationError(
                "Password cannot contain spaces."
            )

        try:
            validate_password(value)
        except DjangoValidationError as error:
            raise serializers.ValidationError(
                list(error.messages)
            )

        return value

    def validate(self, attrs):
        password = attrs.get("password")
        confirm_password = attrs.get("confirm_password")

        if password != confirm_password:
            raise serializers.ValidationError(
                {
                    "confirm_password":
                    "Password and confirm password do not match."
                }
            )

        return attrs

    def create(self, validated_data):
        validated_data.pop("confirm_password")

        password = validated_data.pop("password")

        user = User.objects.create_user(
            email=validated_data["email"],
            password=password,
            first_name=validated_data["first_name"],
            last_name=validated_data["last_name"],
            role=User.Role.CUSTOMER,
            is_verified=False,
        )

        return user


class VerifyOTPSerializer(serializers.Serializer):
    email = serializers.EmailField(required=True)

    otp = serializers.CharField(
        required=True,
        min_length=6,
        max_length=6,
        trim_whitespace=True,
    )

    def validate_email(self, value):
        return value.strip().lower()

    def validate_otp(self, value):
        if not value.isdigit():
            raise serializers.ValidationError(
                "OTP must contain exactly 6 digits."
            )

        return value

    def validate(self, attrs):
        email = attrs["email"]
        otp = attrs["otp"]

        try:
            user = User.objects.get(email__iexact=email)
        except User.DoesNotExist:
            raise serializers.ValidationError(
                {"email": "No account found with this email."}
            )

        if user.is_verified:
            raise serializers.ValidationError(
                {"email": "Email is already verified."}
            )

        email_otp = (
            EmailOTP.objects
            .filter(
                user=user,
                is_used=False,
            )
            .order_by("-created_at")
            .first()
        )

        if email_otp is None:
            raise serializers.ValidationError(
                {"otp": "No active OTP found. Please request a new OTP."}
            )

        if email_otp.is_expired():
            raise serializers.ValidationError(
                {"otp": "OTP has expired. Please request a new OTP."}
            )

        if email_otp.otp != otp:
            raise serializers.ValidationError(
                {"otp": "Invalid OTP."}
            )

        self.user = user
        self.email_otp = email_otp

        return attrs

    def create(self, validated_data):
        with transaction.atomic():
            self.email_otp.is_used = True
            self.email_otp.save(
                update_fields=["is_used"]
            )

            self.user.is_verified = True
            self.user.save(
                update_fields=["is_verified"]
            )

        return self.user


class ResendOTPSerializer(serializers.Serializer):
    email = serializers.EmailField(required=True)

    def validate_email(self, value):
        email = value.strip().lower()

        try:
            user = User.objects.get(email__iexact=email)
        except User.DoesNotExist:
            raise serializers.ValidationError(
                "No account found with this email."
            )

        if user.is_verified:
            raise serializers.ValidationError(
                "Email is already verified."
            )

        self.user = user

        return email

    def create(self, validated_data):
        return self.user