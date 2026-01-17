from django import forms
from django.contrib.auth.forms import UserCreationForm, AuthenticationForm, PasswordResetForm
from django.contrib.auth.models import User
from .models import Profile


class RegisterForm(UserCreationForm):
    class Meta:
        model = User
        fields = ['username','first_name', 'last_name', 'email', 'password1', 'password2']


class LoginForm(AuthenticationForm):
    
    class Meta:
        model = User
        fields = ['username', 'password']


class UserUpdateForm(forms.ModelForm):
    email = forms.EmailField()
    
    new_password = forms.CharField(
        label='New Password',
        widget=forms.PasswordInput,
        required=False,
        help_text='Leave empty if you do not want to change your password.'
    )
    
    class Meta:
        model = User
        fields = ['username', 'email', 'first_name', 'last_name']

class ProfileUpdateForm(forms.ModelForm):
    delete_image = forms.BooleanField(required=False, label='delete image', widget=forms.CheckboxInput(attrs={'class': 'delete-checkbox'})) 
    
    class Meta:
        model = Profile
        fields = ['image', 'phone_number']

# class PasswordResetForm(PasswordResetForm):
#     pass