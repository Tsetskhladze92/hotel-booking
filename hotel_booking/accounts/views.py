from .models import Profile
from django.contrib import messages
from django.contrib.auth.models import User
from django.shortcuts import redirect, render
from django.urls import reverse_lazy
from django.views import View
from django.contrib.auth.mixins import LoginRequiredMixin
from django.views.generic.edit import CreateView
from .forms import RegisterForm, UserUpdateForm, ProfileUpdateForm
from django.contrib.auth.views import LoginView, LogoutView
from django.http import HttpResponse
from django.core.mail import send_mail
from django.conf import settings


class UserRegisterView(CreateView):
    model = User
    form_class = RegisterForm
    template_name = 'accounts/register.html'
    success_url = reverse_lazy('login')


class UserLoginView(LoginView):
    template_name = 'accounts/login.html'
    next_page = reverse_lazy('home')


class UserLogoutView(LogoutView):
    next_page = reverse_lazy('login')


class ProfileView(LoginRequiredMixin, View):
    template_name = 'accounts/profile.html'

    def get_or_create_profile(self, user):
        profile, created = Profile.objects.get_or_create(user=user)
        return profile

    def get(self, request):
        profile = self.get_or_create_profile(request.user)

        u_form = UserUpdateForm(instance=request.user)
        p_form = ProfileUpdateForm(instance=profile)
        context = {
            'u_form': u_form,
            'p_form': p_form,
            'profile': profile,
        }

        return render(request, self.template_name, context)
    
    def post(self, request):
        profile = self.get_or_create_profile(request.user)

        u_form = UserUpdateForm(request.POST, instance=request.user)
        p_form = ProfileUpdateForm(request.POST, request.FILES, instance=profile)

        if u_form.is_valid() and p_form.is_valid():
            if p_form.cleaned_data.get('delete_image'):
                if profile.image and profile.image.name != 'profile_pics/default.jpg':
                    profile.image.delete(save=False)
                    profile.image = 'profile_pics/default.jpg'

            # u_form.save()
            # p_form.save()
            user = u_form.save()
            new_password = u_form.cleaned_data.get('new_password')
            if new_password:
                user.set_password(new_password)
                from django.contrib.auth import update_session_auth_hash
                update_session_auth_hash(request, user)
            user.save()
            p_form.save()

            messages.success(request, 'Your profile has been successfully updated!')
            return redirect('profile')
        else:
            messages.error(request, 'error, check the fields.')

            context = {
                'u_form': u_form,
                'p_form': p_form,
                'profile': profile
            }

            return render(request, self.template_name, context)
    

class TestEmailView(View):
    def get(self, request, *args, **kwargs):
        send_mail(
            subject='Test Email from Django',
            message='This is a test message sent using SMTP settings.',
            from_email=settings.EMAIL_HOST_USER,
            recipient_list=['tsetskhladzebela92@gmail.com'],
            fail_silently=False,
        )
        return HttpResponse("Test email sent successfully!")