from django.shortcuts import render, redirect, get_object_or_404
from django.contrib.auth import authenticate, login, logout
from django.contrib.auth.decorators import login_required
from django.contrib import messages
from django.contrib.auth import get_user_model
from .forms import UserRegistrationForm, UserProfileForm
from services.models import Service
from orders.models import Order

User = get_user_model()

def register(request):
    """
    User registration view
    """
    if request.method == 'POST':
        form = UserRegistrationForm(request.POST)
        if form.is_valid():
            user = form.save()
            messages.success(request, 'Registration successful! Please log in.')
            return redirect('login')
        else:
            for field, errors in form.errors.items():
                for error in errors:
                    messages.error(request, f'{field}: {error}')
    else:
        form = UserRegistrationForm()
    
    return render(request, 'users/register.html', {'form': form})


def login_view(request):
    """
    User login view
    """
    if request.method == 'POST':
        username = request.POST.get('username')
        password = request.POST.get('password')
        user = authenticate(request, username=username, password=password)
        
        if user is not None:
            login(request, user)
            messages.success(request, f'Welcome back, {user.username}!')
            return redirect('services:home')
        else:
            messages.error(request, 'Invalid username or password.')
    
    return render(request, 'users/login.html')


def logout_view(request):
    """
    User logout view
    """
    logout(request)
    messages.success(request, 'You have been logged out.')
    return redirect('home')


@login_required
def profile(request, username):
    """
    User profile view
    """
    user = get_object_or_404(User, username=username)
    services = user.services.filter(status='active')
    reviews = user.reviews_received.all()
    
    context = {
        'profile_user': user,
        'services': services,
        'reviews': reviews,
        'is_own_profile': request.user == user,
    }
    return render(request, 'users/profile.html', context)


@login_required
def edit_profile(request):
    """
    Edit user profile view
    """
    if request.method == 'POST':
        form = UserProfileForm(request.POST, request.FILES, instance=request.user)
        if form.is_valid():
            form.save()
            messages.success(request, 'Profile updated successfully!')
            return redirect('profile', username=request.user.username)
    else:
        form = UserProfileForm(instance=request.user)
    
    return render(request, 'users/edit_profile.html', {'form': form})


@login_required
def dashboard(request):
    """
    User dashboard view
    """
    if request.user.is_freelancer():
        services = request.user.services.all()
        orders = Order.objects.filter(freelancer=request.user)
        context = {
            'services': services,
            'orders': orders,
            'is_freelancer': True,
        }
    else:
        orders = Order.objects.filter(client=request.user)
        context = {
            'orders': orders,
            'is_freelancer': False,
        }
    
    return render(request, 'users/dashboard.html', context)
