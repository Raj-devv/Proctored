from django.db import models
from django.contrib.auth.models import User

class AnimalSequence(models.Model):
    user = models.OneToOneField(User, on_delete=models.CASCADE)

    animal_1 = models.CharField(max_length=50)
    animal_2 = models.CharField(max_length=50)
    animal_3 = models.CharField(max_length=50)

    def __str__(self):
        return self.user.username


class ColorSequence(models.Model):
    user = models.OneToOneField(User, on_delete=models.CASCADE)

    color_1 = models.CharField(max_length=50)
    color_2 = models.CharField(max_length=50)
    color_3 = models.CharField(max_length=50)

    def __str__(self):
        return self.user.username