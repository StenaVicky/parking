from django.contrib import admin

from .models import VehicleRegistration


@admin.register(VehicleRegistration)
class VehicleRegistrationAdmin(admin.ModelAdmin):
	list_display = ('number_plate', 'driver_name', 'vehicle_type', 'date', 'arrival_time', 'departure_time', 'paid')
	list_filter = ('vehicle_type', 'paid', 'date')
	search_fields = ('number_plate', 'driver_name')

# Register your models here.
