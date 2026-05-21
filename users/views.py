from django.shortcuts import render, redirect
from django.contrib.auth import login, authenticate, logout
from django.contrib import messages
from .forms import UserRegistrationForm

def register_user(request):
    if request.method == "POST":
        form = UserRegistrationForm(request.POST)
        if form.is_valid():
            form.save()
            messages.success(request, 'Account created! You can now login.')
            return redirect('login')
    else:
        form = UserRegistrationForm()
    return render(request, "registration/registration.html", {"form": form})

def login_user(request):
    # If already logged in, go to active parkings
    if request.user.is_authenticated:
        return redirect('active_parkings')
    
    if request.method == "POST":
        username = request.POST.get('username')
        password = request.POST.get('password')
        
        user = authenticate(request, username=username, password=password)
        
        if user is not None:
            login(request, user)
            # Clear any old messages
            messages.success(request, f'Welcome back, {username}!')
            return redirect('active_parkings')
        else:
            # Single error message (not multiple)
            messages.error(request, 'Invalid username or password. Please try again.')
    
    return render(request, 'registration/login.html')

def logout_user(request):
    logout(request)
    messages.info(request, 'You have been logged out.')
    return redirect('login')