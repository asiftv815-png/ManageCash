from django.db import models
from django.contrib.auth.models import AbstractUser

# Create your models here.

class User(AbstractUser):
    def __str__(self):
        return f'{self.username}'

class AddCash(models.Model):
    user = models.ForeignKey(User, on_delete=models.CASCADE, null=True, related_name='user_addcash')
    source = models.CharField(max_length=100, null=True)
    amount = models.FloatField(null=True)
    datetime = models.DateTimeField(null=True)
    description = models.TextField(null=True)

    def __str__(self):
        return f'{self.user}'
    

class Expence(models.Model):
    user = models.ForeignKey(User, on_delete=models.CASCADE, null=True, related_name='user_expence')
    amount = models.FloatField(null=True)
    datetime = models.DateTimeField(null=True)
    description = models.TextField(null=True)

    def __str__(self):
        return f'{self.user}'

