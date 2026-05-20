from django.db import models
from django.utils import timezone

# Create your models here.
class VehicleRegistration(models.Model):
    VEHICLE_TYPES = [
        ('TRUCK', 'Truck'),
        ('PERSONAL_CAR', 'Personal Car'),
        ('TAXI', 'Taxi'),
        ('COASTER', 'Coaster'),
        ('BODA_BODA', 'Boda-boda'),
    ]

    driver_name = models.CharField(max_length=100, )
    vehicle_type = models.CharField(max_length=20, choices=VEHICLE_TYPES)
    number_plate = models.CharField(max_length=6, unique=True)
    vehicle_model = models.CharField(max_length=50)
    color = models.CharField(max_length=30)
    arrival_time = models.TimeField(default=timezone.now)
    date = models.DateField()
    phone_number = models.CharField(max_length=13, )
    nin_number = models.CharField(max_length=14, blank=True, null=True)
    paid = models.BooleanField(default=False)
    departure_time = models.DateTimeField(blank=True, null=True)
    