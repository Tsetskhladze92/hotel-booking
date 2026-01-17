from django import forms
from .models import Booking



class BookingForm(forms.ModelForm):
    
    class Meta:
        model = Booking
        fields = ['guest_name', 'guest_email', 'guest_phone', 'check_in', 'check_out']
        widgest = {
            'check_in': forms.DateInput(attrs={'type': 'date'}),
            'check_out': forms.DateInput(attrs={'type': 'date'}),
        }
      

        def clean(self):
            cleaned_data = super().clean()
            check_in = cleaned_data.get('check_in')
            check_out = cleaned_data.get('check_out')

            if check_in and check_out:
                if check_in >= check_out:
                    raise forms.ValidationError('Check-out date must be after check-in date.')
            
            return cleaned_data

            

    

        