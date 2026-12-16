from django.db import models

# Create your models here.

class User(models.Model):
    username = models.CharField(max_length=12,unique=True)
    full_name = models.CharField(max_length=30)
    email = models.EmailField(max_length=30,unique=False)
    password = models.CharField(max_length=128)
    image = models.ImageField(upload_to='images/', null=True)
    status = models.BooleanField(default=False)
    created_at = models.DateTimeField(auto_now_add=True)
    updated_at = models.DateTimeField(auto_now=True)

    def __str__(self) -> str:
        return self.full_name



class EmailOTP(models.Model):
    email = models.EmailField(max_length=30)
    otp = models.CharField(max_length=10)
    created_at = models.DateTimeField(auto_now_add=True)
