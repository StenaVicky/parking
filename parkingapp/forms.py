from django import forms
from .models import VehicleRegistration



class VehicleRegistrationForm(forms.ModelForm):
    class Meta:
        model = VehicleRegistration
        fields = '__all__'

        widgets = {
            'driver_name': forms.TextInput(attrs={'class': 'form-control'}),
            'vehicle_type': forms.Select(attrs={'class': 'form-control'}),
            'number_plate': forms.TextInput(attrs={'class': 'form-control'}),
            'vehicle_model': forms.TextInput(attrs={'class': 'form-control'}),
            'color': forms.TextInput(attrs={'class': 'form-control'}),
            'phone_number': forms.TextInput(attrs={'class': 'form-control'}),
            'nin_number': forms.TextInput(attrs={'class': 'form-control'}),
        }

    
         # Validation: Name starts with capital letter
    def clean_driver_name(self):
        name = self.cleaned_data.get('driver_name')
        if name and not name[0].isupper():
            raise forms.ValidationError('Name must start with a capital letter')
        return name
    
    # Validation: Number plate starts with U
    def clean_number_plate(self):
        plate = self.cleaned_data.get('number_plate')
        if plate:
            plate = plate.upper()
            if not plate.startswith('U'):
                raise forms.ValidationError('Number plate must start with U')
        return plate
    
    # Validation: Phone starts with 07
    def clean_phone_number(self):
        phone = self.cleaned_data.get('phone_number')
        if phone and not phone.startswith('07'):
            raise forms.ValidationError('Phone number must start with 07')
        return phone
    
    # Validation: NIN required for Boda-boda
    def clean_nin_number(self):
        nin = self.cleaned_data.get('nin_number')
        vehicle_type = self.cleaned_data.get('vehicle_type')
        if vehicle_type == 'boda-boda' and not nin:
            raise forms.ValidationError('NIN is required for Boda-boda')
        return nin