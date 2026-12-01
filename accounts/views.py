from django.contrib import messages
from django.contrib.auth import login, logout
from django.contrib.auth.decorators import login_required
from django.contrib.auth.views import LoginView
from django.shortcuts import render, redirect
from django.urls import reverse_lazy
from django.db.models import Q

from .forms import LoginForm, RegisterForm
from .models import User
from complaints.models import ComplaintCategory
from technicians.models import TechnicianProfile  # <-- NEW IMPORT


class CustomLoginView(LoginView):
    template_name = "accounts/login.html"
    authentication_form = LoginForm
    redirect_authenticated_user = True

    def get_success_url(self):
        return reverse_lazy("dashboard:index")


def logout_view(request):
    logout(request)
    return redirect("accounts:login")


def register_view(request):
    if request.method == "POST":
        form = RegisterForm(request.POST)
        if form.is_valid():
            user = form.save()

            # --- NEW BLOCK: Auto-create Technician Profile ---
            if user.role == "TECHNICIAN":
                TechnicianProfile.objects.create(
                    user=user,
                    specialization=user.specialization.name if user.specialization else "General"
                )
            # -------------------------------------------------

            login(request, user)
            messages.success(request, "Account created successfully. Welcome!")
            return redirect("dashboard:index")
    else:
        form = RegisterForm()

    categories = ComplaintCategory.objects.all()
    return render(request, "accounts/register.html", {"form": form, "categories": categories})


@login_required
def profile_view(request):
    if request.method == "POST":
        user = request.user
        user.first_name = request.POST.get("first_name", "")
        user.last_name = request.POST.get("last_name", "")
        user.email = request.POST.get("email", "")
        user.phone = request.POST.get("phone", "")
        user.department = request.POST.get("department", "")

        if "avatar" in request.FILES:
            user.avatar = request.FILES["avatar"]

        user.save()
        messages.success(request, "Your profile has been updated successfully!")
        return redirect("accounts:profile")

    return render(request, "accounts/profile.html", {"user": request.user})


@login_required
def user_management(request):
    if request.user.role not in ("ADMIN", "AUTHORITY") and not request.user.is_superuser:
        messages.error(request, "You do not have permission to view this page.")
        return redirect("dashboard:index")

    query = request.GET.get("q", "")
    users = User.objects.all().order_by("role", "username")

    if query:
        users = users.filter(
            Q(username__icontains=query) |
            Q(email__icontains=query) |
            Q(first_name__icontains=query) |
            Q(last_name__icontains=query)
        )

    return render(request, "accounts/user_management.html", {"users": users, "query": query})