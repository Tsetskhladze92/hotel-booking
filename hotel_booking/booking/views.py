from django.contrib.auth.mixins import LoginRequiredMixin, UserPassesTestMixin
from django.urls import reverse_lazy
from django.views.generic import TemplateView, ListView, CreateView, UpdateView, DeleteView, DetailView
from django.db.models import Q
from .models import Hotel, Room, Booking, FavoriteRoom
from . forms import BookingForm
from django.contrib import messages
from django.http import HttpResponseRedirect
from django.views import View
from .mixins import QueryParamsMix
from django.conf import settings
from django.core.paginator import Paginator


class OwnerBookingsListView(LoginRequiredMixin, UserPassesTestMixin, ListView):
    model = Booking
    template_name = 'booking/owner_bookings.html'
    context_object_name = 'bookings'

    def test_func(self):
        return self.request.user.is_staff or self.request.user.is_superuser



class HomeView(TemplateView):
    template_name = 'booking/home.html'
    paginate_by = settings.PAGINATE_BY
    

    def get_context_data(self, **kwargs):
        context =  super().get_context_data(**kwargs)

        favorites = FavoriteRoom.objects.all().select_related('room')

        unique_rooms = []
        seen_room_ids = set()
        for favorite in favorites:
            if favorite.room.id not in seen_room_ids:
                unique_rooms.append(favorite.room)
                seen_room_ids.add(favorite.room.id)

        paginator = Paginator(unique_rooms, self.paginate_by)
        page_number = self.request.GET.get('page')
        page_obj = paginator.get_page(page_number)

        context['page_obj'] = page_obj
        context['favorite_rooms'] = page_obj.object_list
        return context


class HotelListView(ListView, QueryParamsMix):
    model = Hotel
    template_name = 'booking/hotels.html'
    context_object_name = 'hotels'
    paginate_by = settings.PAGINATE_BY

    def get_queryset(self):
        city_filter = self.request.GET.get('city')
        if city_filter:
            return Hotel.objects.filter(location__icontains=city_filter)
        return Hotel.objects.all()
    
    def get_context_data(self, **kwargs):
        context =  super().get_context_data(**kwargs)
        context['cities'] = Hotel.objects.values_list('location', flat=True).distinct()
        context['selected_city'] = self.request.GET.get('city', '')

        for hotel in context['hotels']:
            try:
                first_room = Room.objects.filter(hotel=hotel).order_by('id').first()
                hotel.first_room_pk = first_room.pk if first_room else None
            except:
                hotel.first_room_pk = None
        return context


class RoomListView(ListView, QueryParamsMix):
    model = Room
    template_name = 'booking/rooms.html'
    context_object_name = 'rooms'
    paginate_by = settings.PAGINATE_BY

    def get_queryset(self):
        queryset = Room.objects.filter(is_available=True)
    
        room_type_filter = self.request.GET.get('room_type')
        if room_type_filter:
            queryset = queryset.filter(room_type__icontains = room_type_filter)
            
        min_price = self.request.GET.get('min_price')
        max_price = self.request.GET.get('max_price')
        if min_price and max_price:
            queryset = queryset.filter(price_per_night__range=(min_price, max_price))

        check_in = self.request.GET.get('check-in')
        check_out = self.request.GET.get('check_out')
        if check_in and check_out:
            queryset = queryset.exclude (
                bookings__check_in__lt = check_out,
                bookings__check_out__gt = check_in
            )

        return queryset
        
    

class RoomCreateView(LoginRequiredMixin, CreateView):
    model = Room
    fields = ['hotel', 'room_type', 'is_available', 'price_per_night', 'image']
    template_name = 'booking/room_form.html'
    success_url = reverse_lazy('rooms')


class RoomUpdateView(LoginRequiredMixin, UpdateView):
    model = Room
    fields = ['hotel', 'room_type', 'is_available', 'price_per_night', 'image']
    template_name = 'booking/room_form.html'
    success_url = reverse_lazy('rooms')


class RoomDeleteView(LoginRequiredMixin, DeleteView):
    model = Room
    template_name = 'booking/room_confirm_deletet.html'
    success_url = reverse_lazy('rooms')


class BookedRoomListView(LoginRequiredMixin, ListView):
    model = Booking
    template_name = 'booking/booked_rooms.html'
    context_object_name = 'bookings'

    def get_queryset(self):
        queryset =  Booking.objects.filter(user=self.request.user).select_related('room', 'room__hotel')
        
        location = self.request.GET.get('location')
        if location:
            queryset = queryset.filter(room__hotel__location = location)
        return queryset
        
     
    def get_context_data(self, **kwargs):
        context = super().get_context_data(**kwargs)
        context['total_sum'] = sum(b.total_price for b in context['bookings'])
        context['locations'] = Hotel.objects.values_list('location', flat=True).distinct()
        return context
      
    

class BookingCreateView(LoginRequiredMixin, CreateView):
    model = Booking
    form_class = BookingForm
    template_name = 'booking/booking_form.html'
    success_url = reverse_lazy('booked_rooms')


    def get_initial(self):
        initial = super().get_initial()
        room_id = self.request.GET.get('room_id')
        if room_id:
            initial['room'] = room_id
        return initial
    
    def get_context_data(self, **kwargs):
        context =  super().get_context_data(**kwargs)
        room_id = self.request.GET.get('room_id')
        if room_id:
            try: 
                context['room'] = Room.objects.get(pk=room_id)
            except Room.DoesNotExist:
                context['room'] = None
                messages.error(self.request, 'Invalid room ID provided.')
        return context


    def form_valid(self, form):
        check_in = form.cleaned_data['check_in']
        check_out = form.cleaned_data['check_out']
        room_id = self.request.GET.get('room_id')

        try:
            room = Room.objects.get(pk=room_id)
        except Room.DoesNotExist:
            messages.error(self.request, 'Invalid room ID provided.')
            return self.form_invalid(form)
        
        overlapping_bookings = Booking.objects.filter(
            room = room,
            check_in__lt = check_out,
            check_out__gt=check_in,
        )

        if overlapping_bookings.exists():
            messages.error(self.request, 'This room is not available from the selected dates.')
            return self.form_invalid(form)
        
        form.instance.user = self.request.user
        form.instance.room = room
        form.instance.is_checked = False

        return super().form_valid(form)
    

    def form_invalid(self, form):
        response =  super().form_invalid(form)
        return response
   

class BookingCancelView(LoginRequiredMixin, DeleteView):
    model = Booking
    template_name = 'booking/booking_confirm_cancel.html'
    success_url = reverse_lazy('booked_rooms')

    def get_queryset(self):
        return Booking.objects.filter(user=self.request.user)


class RoomDetailView(DetailView):
    model = Room
    template_name = 'booking/room_detail.html'
    context_object_name = 'room'

    def get_context_data(self, **kwargs):
        context =  super().get_context_data(**kwargs)
        if self.request.user.is_authenticated:
            favorites = FavoriteRoom.objects.filter(user = self.request.user).select_related('room')
            context['favorite_rooms'] = [fav.room for fav in favorites]
        else:
            context['favorite_rooms'] = []
        return context

class ToggleFavoriteView(LoginRequiredMixin, View):
    def post(self, request, room_id, *args, **kwargs):
        try:
            room = Room.objects.get(id=room_id)
        except Room.DoesNotExist:
            return HttpResponseRedirect(reverse_lazy('home'))
        
        favorite, created = FavoriteRoom.objects.get_or_create(user=request.user, room=room)

        if not created:
            favorite.delete()
        
        return HttpResponseRedirect(reverse_lazy('room_detail', kwargs={'pk': room_id}))
