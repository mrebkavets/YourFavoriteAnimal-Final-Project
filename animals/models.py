from django.conf import settings
from django.contrib.auth.models import AbstractUser
from django.db import models


class User(AbstractUser):
    email = models.EmailField(unique=True)


class Animal(models.Model):
    name = models.CharField(max_length=50, unique=True)
    image = models.ImageField(upload_to="animals/", blank=True)

    class Meta:
        ordering = ["name"]

    def __str__(self):
        return self.name


class Vote(models.Model):
    # OneToOneField means the database allows only one vote per user
    user = models.OneToOneField(settings.AUTH_USER_MODEL, on_delete=models.CASCADE)
    animal = models.ForeignKey(Animal, on_delete=models.CASCADE, related_name="votes")

    def __str__(self):
        return f"{self.user} voted for {self.animal}"
