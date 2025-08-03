from django import forms
from .models import Event, Booking


class EventForm(forms.ModelForm):
    class Meta:
        model = Event
        fields = ['name', 'description', 'location', 'date', 'total_tickets']
        widgets = {
            'name': forms.TextInput(attrs={'class': 'form-control', 'placeholder': 'Event Name'}),
            'description': forms.Textarea(attrs={'class': 'form-control', 'placeholder': 'Event Description'}),
            'location': forms.TextInput(attrs={'class': 'form-control', 'placeholder': 'Event Location'}),
            'date': forms.DateInput(attrs={'type': 'date', 'class': 'form-control'}),
            'total_tickets': forms.NumberInput(attrs={'class': 'form-control', 'min': 1}),
        }


class BookingForm(forms.ModelForm):
    class Meta:
        model = Booking
        fields = ['tickets']
        widgets = {
            'tickets': forms.NumberInput(attrs={'class': 'form-control', 'min': 1}),
        }
