from django.shortcuts import render, redirect, get_object_or_404
from django.utils import timezone
from django.contrib import messages
from django.contrib.auth.decorators import login_required
from .models import VehicleRegistration
from .forms import VehicleRegistrationForm

# VEHICLE REGISTRATION
@login_required
def register_vehicle(request):
    """Register a new vehicle"""
    if request.method == 'POST':
        form = VehicleRegistrationForm(request.POST)
        if form.is_valid():
            vehicle = form.save()
            messages.success(request, f'Vehicle {vehicle.number_plate} registered!')
            return redirect('parking_fee', pk=vehicle.pk)
        else:
            for field, errors in form.errors.items():
                for error in errors:
                    messages.error(request, f'{field}: {error}')
    else:
        form = VehicleRegistrationForm()
    
    return render(request, 'parkingapp/register_vehicle.html', {'form': form})


# EDIT VEHICLE
@login_required
def edit_vehicle(request, pk):
    vehicle = get_object_or_404(VehicleRegistration, pk=pk)
    
    if request.method == 'POST':
        form = VehicleRegistrationForm(request.POST, instance=vehicle)
        if form.is_valid():
            form.save()
            messages.success(request, f'Vehicle {vehicle.number_plate} updated successfully!')
            return redirect('active_parkings')
    else:
        form = VehicleRegistrationForm(instance=vehicle)
    
    return render(request, 'parkingapp/edit_vehicle.html', {'form': form, 'vehicle': vehicle})

# DELETE VEHICLE
@login_required
def delete_vehicle(request, pk):
    vehicle = get_object_or_404(VehicleRegistration, pk=pk)
    
    if request.method == 'POST':
        number_plate = vehicle.number_plate
        vehicle.delete()
        messages.success(request, f'Vehicle {number_plate} deleted successfully!')
        return redirect('active_parkings')
    
    return render(request, 'parkingapp/delete_vehicle.html', {'vehicle': vehicle})


#  PARKING FEE CALCULATION 
@login_required
def parking_fee(request, pk):
    #Calculate and display parking fee
    vehicle = get_object_or_404(VehicleRegistration, pk=pk)
    
    # Calculate fee based on vehicle type and time
    fee_info = calculate_fee(vehicle)
    
    return render(request, 'parkingapp/parking_fee.html', {
        'vehicle': vehicle,
        'fee': fee_info['amount'],
        'duration': fee_info['duration'],
        'start_time': fee_info['start_time'],
        'end_time': fee_info['end_time'],
    })


#  SIGN OUT VEHICLE 
@login_required
def sign_out(request, pk):
    #Sign out a vehicle and process payment
    vehicle = get_object_or_404(VehicleRegistration, pk=pk)
    fee_info = calculate_fee(vehicle)
    
    if request.method == 'POST':
        vehicle.paid = True
        vehicle.departure_time = timezone.now()
        vehicle.save()
        messages.success(request, f'Vehicle {vehicle.number_plate} signed out. Amount paid: UGX {fee_info["amount"]}')
        return redirect('active_parkings')
    
    return render(request, 'parkingapp/sign_out.html', {
        'vehicle': vehicle,
        'fee': fee_info['amount'],
        'duration': fee_info['duration'],
    })


# ACTIVE PARKINGS (ADMIN) 
@login_required
def active_parkings(request):
    #Show all vehicles currently parked (not signed out)
    active_vehicles = VehicleRegistration.objects.filter(
        departure_time__isnull=True,  # Not signed out
        paid=False  # Not paid yet
    ).order_by('-arrival_time')
    
    return render(request, 'parkingapp/active_parkings.html', {
        'active_parkings': active_vehicles
    })


#  CALCULATE FEE
def calculate_fee(vehicle):
    
    #Calculate parking fee based on vehicle type and duration
    # Pricing based on project requirements
    prices = {
        'truck': {'day': 5000, 'night': 10000, 'under_3hrs': 2000},
        'personal_car': {'day': 3000, 'night': 2000, 'under_3hrs': 2000},
        'taxi': {'day': 3000, 'night': 2000, 'under_3hrs': 2000},
        'coaster': {'day': 4000, 'night': 2000, 'under_3hrs': 3000},
        'boda-boda': {'day': 2000, 'night': 2000, 'under_3hrs': 1000},
    }
    
    # Calculate duration
    now = timezone.now()
    arrival = vehicle.arrival_time
    delta = now - arrival
    hours = delta.total_seconds() / 3600
    
    # Check if under 3 hours
    is_under_3hrs = hours < 3
    
    # Check day/night (6am-7pm is day)
    current_hour = now.hour
    is_day = 6 <= current_hour < 19
    
    # Get price
    vehicle_type = vehicle.vehicle_type
    price_info = prices.get(vehicle_type, prices['personal_car'])
    
    if is_under_3hrs:
        amount = price_info['under_3hrs']
    elif is_day:
        amount = price_info['day']
    else:
        amount = price_info['night']
    
    return {
        'amount': amount,
        'duration': f"{int(hours)} hours {int((hours % 1) * 60)} minutes",
        'start_time': arrival.strftime('%Y-%m-%d %H:%M'),
        'end_time': now.strftime('%Y-%m-%d %H:%M'),
    }

def pay_fee(request, pk):
    vehicle = get_object_or_404(VehicleRegistration, pk=pk)
    vehicle.paid = True
    vehicle.save()
    return redirect('sign_out', pk=pk)