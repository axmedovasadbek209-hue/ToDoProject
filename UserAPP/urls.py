from django.urls import path
from rest_framework.views import APIView

from .views import RegisterAPI,CreateRandomMath, SendVerificationCodeEmail,VerifyEmailOTP, home
from . import views

urlpatterns = [
    path('', views.home, name='home'),
    path('register/', RegisterAPI.as_view()),
    path('get_numbers_forcatpcha/',CreateRandomMath.as_view()),
    path('send-email/', SendVerificationCodeEmail.as_view()),
    path('verify-otp/', VerifyEmailOTP.as_view()),
]