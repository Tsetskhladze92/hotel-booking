from django.conf import settings
from django.db import models
from django.contrib.auth.models import User


class Hotel(models.Model):
    name = models.CharField(max_length=100)
    location = models.CharField(max_length=100)
    image = models.ImageField(upload_to='hotel_images/', null=True, blank=True)

    def __str__(self):
        return self.name
    

class Room(models.Model):
    ROOM_TYPES = [
        ('single', 'Single Room'),
        ('double', 'Double Room'),
        ('deluxe', 'Deluxe Room'),
    ]

    hotel = models.ForeignKey(Hotel, on_delete=models.CASCADE)
    room_type = models.CharField(max_length=32, choices=ROOM_TYPES)
    image = models.ImageField(upload_to='room_images/', blank=True, null=True,)
    price_per_night = models.DecimalField(max_digits=10, decimal_places=2)
    is_available = models.BooleanField(default=True)

    def __str__(self):
        return f'{self.get_room_type_display()} - Room {self.hotel.name}'


class Booking(models.Model):
    user = models.ForeignKey(User, on_delete=models.CASCADE)
    room = models.ForeignKey(Room, on_delete=models.CASCADE, related_name="bookings")
    guest_name = models.CharField(max_length=100)
    guest_email = models.EmailField()
    guest_phone = models.CharField(max_length=20, blank=True, null=True)
    check_in = models.DateField()
    check_out = models.DateField()
    is_checked_in = models.BooleanField(default=False)
    is_checked_out = models.BooleanField(default=False)
    created_at = models.DateTimeField(auto_now=True)


    def __str__(self):
        return f'{self.guest_name} - {self.room.room_type} at {self.room.hotel.name}'


    @property
    def total_price(self):
        if self.check_in and self.check_out:
            nights = (self.check_out - self.check_in).days
            print("DEBUG nights:", nights)
            if nights > 0:
                return self.room.price_per_night * nights
            return 0
          

class FavoriteRoom(models.Model):
    user = models.ForeignKey(settings.AUTH_USER_MODEL, on_delete=models.CASCADE, related_name="favorite_rooms")
    room = models.ForeignKey(Room, on_delete=models.CASCADE, related_name="favorited_by")
    added_at = models.DateTimeField(auto_now_add=True)

    class Meta:
        constraints = [
            models.UniqueConstraint(fields=['user', 'room'], name='unique_user_room_combination')
        ]

    def __str__(self):
        return f"{self.user.username} -> {self.room}"
