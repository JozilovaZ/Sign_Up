from django.db import models
from django.contrib.auth.models import AbstractBaseUser

class Sign(models.Model):
    username=models.CharField(max_length=200)
    fullname=models.CharField(max_length=200)
    password1=models.CharField(max_length=12)
    password2=models.CharField(max_length=12)
    email=models.EmailField()
    phone_number=models.CharField(max_length=17)
    updated_at=models.DateTimeField(auto_now=True)

    def __str__(self):
        return self.username


