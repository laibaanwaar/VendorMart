from django.urls import path

from .views import (
    CustomerRegisterView,
    VerifyOTPView,
    ResendOTPView,
)


urlpatterns = [
    path(
        "customer/register/",
        CustomerRegisterView.as_view(),
        name="customer-register",
    ),
    path(
        "verify-otp/",
        VerifyOTPView.as_view(),
        name="verify-otp",
    ),
    path(
        "resend-otp/",
        ResendOTPView.as_view(),
        name="resend-otp",
    ),
]