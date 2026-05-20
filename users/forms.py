from django import forms
from django.contrib.auth.forms import UserCreationForm
from django.contrib.auth.models import User

class UserRegistrationForm(UserCreationForm):
    ROLE_CHOICES =[
        ("system_admin","System_admin",),
        ("parking_attendant", "Parking_attendant"),
        ("section_manager", "Section_manager"),

    ]
    role = forms.ChoiceField(choices= ROLE_CHOICES)
    class Meta:
        model = User
        fields = [
            "username","email","password1","password2","role"
        ]