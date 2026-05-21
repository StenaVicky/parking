from django.db import models
from django.utils import timezone

# Create your models here.
class VehicleRegistration(models.Model):
    VEHICLE_TYPES = [
        ('truck', 'Truck'),
        ('personal_car', 'Personal Car'),
        ('taxi', 'Taxi'),
        ('coaster', 'Coaster'),
        ('boda-boda', 'Boda-boda'),
    ]

    driver_name = models.CharField(max_length=100, )
    vehicle_type = models.CharField(max_length=20, choices=VEHICLE_TYPES)
    number_plate = models.CharField(max_length=10, unique=True)
    vehicle_model = models.CharField(max_length=50)
    color = models.CharField(max_length=30)
    arrival_time = models.DateField(default=timezone.now)
    phone_number = models.CharField(max_length=15)
    nin_number = models.CharField(max_length=20, blank=True, null=True)
    paid = models.BooleanField(default=False)
    departure_time = models.DateTimeField(blank=True, null=True)

    def __str__(self):
        return f"{self.number_plate} - {self.driver_name}"
    


    