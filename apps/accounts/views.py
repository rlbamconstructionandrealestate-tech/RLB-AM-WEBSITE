# apps/accounts/views.py
from django.shortcuts import render, redirect
from django.contrib.auth.decorators import login_required
from django.contrib import messages
from django.contrib.auth import logout
from .forms import CustomUserCreationForm  # We'll create this next

# Register View
def register(request):
    if request.user.is_authenticated:
        return redirect('accounts:dashboard')
    
    if request.method == 'POST':
        form = CustomUserCreationForm(request.POST)
        if form.is_valid():
            user = form.save()
            messages.success(request, f'Account created successfully! You can now log in.')
            return redirect('accounts:login')
    else:
        form = CustomUserCreationForm()
    
    return render(request, 'accounts/register.html', {'form': form})


# Dashboard (requires login)
@login_required
def dashboard(request):
    return render(request, 'accounts/dashboard.html', {
        'title': 'Dashboard'
    })


# Profile View
@login_required
def profile(request):
    return render(request, 'accounts/profile.html', {
        'title': 'My Profile'
    })


# Logout View (optional, since we can use built-in)
def logout_view(request):
    logout(request)
    messages.info(request, 'You have been logged out.')
    return redirect('core:home')