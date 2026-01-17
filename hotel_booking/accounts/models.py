from django.db import models
from django.contrib.auth. models import User


class Profile(models.Model):
    user = models.OneToOneField(User, on_delete=models.CASCADE)
    image = models.ImageField(default='profile_pics/default.jpg', upload_to='profile_pics', blank=True, null=True)
    phone_number = models.CharField(max_length=32, blank=True, null=True)



    def __str__(self):
        return f'{self.user.username} Profile'
    