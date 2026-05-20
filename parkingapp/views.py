from django.shortcuts import render, redirect, get_object_or_404
from django.utils import timezone
from datetime import datetime

from .models import VehicleRegistration
from .forms import VehicleRegistrationForm
from django.contrib.auth.forms import UserCreationForm, AuthenticationForm
from django.contrib.auth.models import Group
from django.contrib.auth.decorators import login_required
from django.contrib.auth import login as auth_login


def register_vehicle(request):
    if request.method == 'POST':
        form = VehicleRegistrationForm(request.POST)
        if form.is_valid():
            vehicle = form.save()
            return redirect('parking_fee', pk=vehicle.pk)
    else:
        form = VehicleRegistrationForm()

    return render(request, 'register_vehicle.html', {'form': form})


def login_user(request):
    if request.user.is_authenticated:
        return redirect('parking_home')

    if request.method == 'POST':
        form = AuthenticationForm(request, data=request.POST)
        if form.is_valid():
            user = form.get_user()
            auth_login(request, user)
            next_url = request.POST.get('next') or request.GET.get('next') or 'parking_home'
            return redirect(next_url)
    else:
        form = AuthenticationForm()

    return render(request, 'registration/login.html', {'form': form})


@login_required
def register_user(request):
    if request.method == 'POST':
        form = UserCreationForm(request.POST)
        if form.is_valid():
            user = form.save()
            try:
                grp = Group.objects.get(name='parking_attendant')
                user.groups.add(grp)
            except Group.DoesNotExist:
                pass
            return redirect('login')
    else:
        form = UserCreationForm()

    return render(request, 'registration/registration.html', {'form': form})

@login_required
def _compute_fee_and_duration(vehicle):
    start_dt = datetime.combine(vehicle.date, vehicle.arrival_time)
    now = datetime.now()
    if now < start_dt:
        duration = 0
    else:
        delta = now - start_dt
        duration = delta

    
    minutes = duration.total_seconds() / 60 if duration else 0
    hours = minutes / 60
    rate_per_hour = 100
    amount_due = round(hours * rate_per_hour, 2)

    return {
        'start_time': start_dt.strftime('%Y-%m-%d %H:%M'),
        'end_time': now.strftime('%Y-%m-%d %H:%M'),
        'duration': f"{int(minutes // 60)}h {int(minutes % 60)}m" if duration else '0h 0m',
        'amount_due': amount_due,
    }

@login_required
def parking_fee(request, pk):
    vehicle = get_object_or_404(VehicleRegistration, pk=pk)
    ctx = _compute_fee_and_duration(vehicle)
    ctx['vehicle'] = vehicle
    return render(request, 'parking_fee.html', ctx)

@login_required
def sign_out(request, pk):
    vehicle = get_object_or_404(VehicleRegistration, pk=pk)
    ctx = _compute_fee_and_duration(vehicle)
    ctx['vehicle'] = vehicle
    if request.method == 'POST':
        action = request.POST.get('action')
        now = timezone.now()
        vehicle.departure_time = now
        if action == 'pay':
            vehicle.paid = True
        vehicle.save()
        return redirect('parking_home')

    return render(request, 'sign_out.html', ctx)

@login_required
def pay_fee(request, pk):
    vehicle = get_object_or_404(VehicleRegistration, pk=pk)
    now = timezone.now()
    vehicle.paid = True
    vehicle.departure_time = now
    vehicle.save()
    return redirect('sign_out', pk=pk)

@login_required
def active_parkings(request):
    
    active = VehicleRegistration.objects.filter(departure_time__isnull=True).order_by('-date', '-arrival_time')
    return render(request, 'active_parkings.html', {'active_parkings': active})