from django.contrib import admin
from .models import Hotel, Room, Booking



@admin.register(Hotel)
class HotelAdmin(admin.ModelAdmin):
    list_display = ('name', 'location')
    search_fields = ('name', 'location')



@admin.register(Room)
class RoomAdmin(admin.ModelAdmin):
    list_display = ('hotel', 'room_type','image', 'is_available', 'price_per_night')
    list_filter = ('room_type', 'is_available')
    search_fields = ('hotel__name', )


@admin.register(Booking)
class BookingAdmin(admin.ModelAdmin):
    list_display = ('user', 'room', 'check_in', 'check_out')
    list_filter = ('is_checked_in', 'is_checked_out', 'check_in')
    search_fields = ('user__username', 'guest_name')