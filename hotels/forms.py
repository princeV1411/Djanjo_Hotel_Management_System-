from django import forms
from .models import Hotel

class HotelRegistrationForm(forms.ModelForm):
    class Meta:
        model = Hotel
        
        fields = [
            'hotel_name',
            'hotel_description',
            'hotel_address',
            'hotel_city',
            'hotel_states',
            'hotel_pincode',
            'hotel_contact',
            'hotel_email',
            'hotel_images',
        ]

        widgets = {
            'hotel_description' : forms.Textarea(attrs={'rows':3}),
            'hotel_address' : forms.Textarea(attrs={'rows':3}),   
        }