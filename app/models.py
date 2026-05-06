from django.db import models
from django.contrib.auth.models import AbstractUser
from uuid import uuid4


# Create your models here.


class User(AbstractUser):
    pass


class One(models.Model):
    id = models.IntegerField(primary_key=True, default=uuid4)
    name = models.CharField(max_length=100)


class Two(models.Model):
    id = models.IntegerField(primary_key=True, default=uuid4)
    name = models.CharField(max_length=100)
    oneid = models.ForeignKey(One, on_delete=models.CASCADE)


