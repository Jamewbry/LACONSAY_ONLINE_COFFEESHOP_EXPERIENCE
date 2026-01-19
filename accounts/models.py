from django.db import models
from django.contrib.auth.models import AbstractUser


class CustomUser(AbstractUser):
    age= models.IntegerField(null=True, blank=True)
    phone_number= models.CharField(max_length=11, null=True, blank=True)
    gender=models.PositiveIntegerField(default=0)