from django.contrib.auth import get_user_model
from django.contrib.auth.models import AbstractUser
from django.db import models



class CustomUser(AbstractUser):
    username = None
    email = models.EmailField("Email", unique=True, blank=False)
    last_login = models.DateTimeField(auto_now=True)
    first_name = models.CharField(max_length=50, blank=True)
    last_name = models.CharField(max_length=50, blank=True)
    USERNAME_FIELD = "email"
    REQUIRED_FIELDS = []