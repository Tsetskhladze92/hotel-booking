from django.conf import settings
from django.contrib import admin
from django.urls import include, path, reverse_lazy
from django.conf.urls.static import static
from booking.views import HomeView
from django.contrib.auth import views as auth_views


urlpatterns = [
    path('admin/', admin.site.urls),
    path('accounts/', include('accounts.urls')),
    path('booking/', include('booking.urls')),
    path('', HomeView.as_view(), name='home'), 
]


if settings.DEBUG:
    urlpatterns += static(settings.MEDIA_URL, document_root=settings.MEDIA_ROOT)