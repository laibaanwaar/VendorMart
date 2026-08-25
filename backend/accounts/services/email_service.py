from datetime import timedelta
from secrets import randbelow

from django.conf import settings
from django.core.mail import send_mail
from django.utils import timezone

from accounts.models import EmailOTP


OTP_EXPIRY_MINUTES = 10


def generate_otp():
    return f"{randbelow(1000000):06d}"


def create_and_send_otp(user):
    EmailOTP.objects.filter(
        user=user,
        is_used=False,
    ).update(is_used=True)

    otp = generate_otp()

    email_otp = EmailOTP.objects.create(
        user=user,
        otp=otp,
        expires_at=timezone.now() + timedelta(
            minutes=OTP_EXPIRY_MINUTES
        ),
    )

    try:
        send_mail(
            subject="VendorMart Email Verification",
            message=(
                f"Hello {user.first_name},\n\n"
                f"Your VendorMart verification code is: {otp}\n\n"
                f"This code will expire in {OTP_EXPIRY_MINUTES} minutes.\n\n"
                "If you did not create this account, you can ignore this email."
            ),
            from_email=settings.DEFAULT_FROM_EMAIL,
            recipient_list=[user.email],
            fail_silently=False,
        )
    except Exception:
        email_otp.delete()
        raise

    return email_otp