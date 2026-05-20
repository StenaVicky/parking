from django import forms
from .models import VehicleRegistration



class VehicleRegistrationForm(forms.ModelForm):
    class Meta:
        model = VehicleRegistration
        fields = [
            'driver_name',
            'vehicle_type',
            'number_plate',
            'vehicle_model',
            'color',
            'date',
            'arrival_time',
            'phone_number',
            'nin_number',
        ]

        widgets = {
            'date': forms.DateInput(attrs={'type': 'date'}),
            'arrival_time': forms.TimeInput(attrs={'type': 'time'}),
        }