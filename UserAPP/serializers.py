from rest_framework.serializers import  Serializer
from rest_framework import serializers
from .models import User

class RegisterSerializer(serializers.Serializer):
    username = serializers.CharField(max_length=20)
    fullname = serializers.CharField(max_length=30)
    email = serializers.EmailField(max_length=40)
    password = serializers.CharField(max_length=20)


class SendEmailSerializer(serializers.Serializer):
    email = serializers.EmailField()
    son1 = serializers.IntegerField()
    son2 = serializers.IntegerField()
    natija = serializers.IntegerField()


class VerifyOTPEmailCodeSerializer(serializers.Serializer):
    email = serializers.EmailField()
    otp = serializers.CharField(max_length=6)