from django.db import models
from django.contrib.postgres.fields import ArrayField, JSONField
from django.contrib.auth.models import AbstractUser

class UserLogin(AbstractUser):

    def __str__(self):
        return self.username

      
      