# apps/accounts/views.py

from django.shortcuts import render, redirect
from django.contrib import messages
from django.contrib.auth import logout
from django.contrib.auth.decorators import login_required
from django.contrib.auth.views import LoginView
from django.views.decorators.http import require_http_methods

from .forms import CustomUserCreationForm


# ==========================================================
# CUSTOM LOGIN VIEW
# ==========================================================

class CustomLoginView(LoginView):
    """
    Custom Login View
    """

    template_name = "accounts/login.html"
    redirect_authenticated_user = True

    def get_success_url(self):
        return redirect("accounts:dashboard").url

    def form_valid(self, form):
        messages.success(
            self.request,
            f"Welcome back, {form.get_user().first_name or form.get_user().username}!"
        )
        return super().form_valid(form)

    def form_invalid(self, form):
        messages.error(
            self.request,
            "Invalid username or password."
        )
        return super().form_invalid(form)


# ==========================================================
# REGISTER
# ==========================================================

def register(request):
    """
    User Registration
    """

    if request.user.is_authenticated:
        return redirect("accounts:dashboard")

    if request.method == "POST":

        form = CustomUserCreationForm(request.POST)

        if form.is_valid():

            user = form.save()

            messages.success(
                request,
                f"Welcome {user.first_name or user.username}! Your account has been created successfully. Please log in."
            )

            return redirect("accounts:login")

        messages.error(
            request,
            "Please correct the errors below."
        )

    else:

        form = CustomUserCreationForm()

    return render(
        request,
        "accounts/register.html",
        {
            "title": "Create Account",
            "form": form,
        },
    )


# ==========================================================
# DASHBOARD
# ==========================================================

@login_required
def dashboard(request):
    """
    User Dashboard
    """

    context = {

        "title": "Dashboard",

        "user": request.user,

        # Placeholder statistics
        "total_projects": 0,
        "active_projects": 0,
        "completed_projects": 0,

        "total_equipment": 0,
        "available_equipment": 0,

        "notifications": 0,

    }

    return render(
        request,
        "accounts/dashboard.html",
        context,
    )


# ==========================================================
# PROFILE
# ==========================================================

@login_required
def profile(request):
    """
    User Profile
    """

    context = {

        "title": "My Profile",

        "user": request.user,

    }

    return render(
        request,
        "accounts/profile.html",
        context,
    )


# ==========================================================
# LOGOUT
# ==========================================================

@require_http_methods(["GET", "POST"])
def logout_view(request):
    """
    Logout User
    """

    logout(request)

    messages.success(
        request,
        "You have successfully logged out."
    )

    return redirect("core:home")


# ==========================================================
# CUSTOM ERROR PAGES (OPTIONAL)
# ==========================================================

def error_403(request, exception):
    return render(
        request,
        "errors/403.html",
        status=403,
    )


def error_404(request, exception):
    return render(
        request,
        "errors/404.html",
        status=404,
    )


def error_500(request):
    return render(
        request,
        "errors/500.html",
        status=500,
    )