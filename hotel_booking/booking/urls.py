from django.urls import path
from .views import *


urlpatterns = [
    path('hotels/', HotelListView.as_view(), name='hotels'),
    path('rooms/', RoomListView.as_view(), name='rooms'),
    path('room/<int:pk>/', RoomDetailView.as_view(), name='room_detail'),
    # path('rooms/add/', RoomCreateView.as_view(), name='room_add'),
    # path('rooms/<int:pk>/edit/', RoomUpdateView.as_view(), name='room_edit'),
    # path('rooms/<int:pk>/delete/', RoomDeleteView.as_view(), name='room_delete' ),
    path('room/<int:room_id>/favorite/', ToggleFavoriteView.as_view(), name='togle_favorite'),

    path('booked_rooms', BookedRoomListView.as_view(), name='booked_rooms'),
    path('booking/add/', BookingCreateView.as_view(), name='booking_add'),
    path('booking/cancel/<int:pk>/', BookingCancelView.as_view(), name='booking_cancel'),
    path('owner/bookings/', OwnerBookingsListView.as_view(), name='owner_bookings'),
]

