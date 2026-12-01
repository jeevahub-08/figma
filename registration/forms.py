
from django import forms
from .models import EventRegistration

class EventRegistrationForm(forms.ModelForm):

    class Meta:
        model = EventRegistration
        fields = ['name', 'email', 'phone', 'event_name']

        widgets = {
            'name': forms.TextInput(attrs={'placeholder': 'Enter your name'}),
            'email': forms.EmailInput(attrs={'placeholder': 'Enter your email'}),
            'phone': forms.TextInput(attrs={'placeholder': 'Enter phone number'}),
            'event_name': forms.TextInput(attrs={'placeholder': 'Enter event name'}),
        }
