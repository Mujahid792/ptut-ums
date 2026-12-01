from django.shortcuts import render, redirect
from django.contrib import messages
from accounts.decorators import role_required
from .models import Building, Floor, Room, Department
from .forms import BuildingForm, FloorForm, RoomForm, DepartmentForm

@role_required("AUTHORITY", "ADMIN")
def building_list(request):
    buildings = Building.objects.all()
    if request.method == "POST":
        form = BuildingForm(request.POST)
        if form.is_valid():
            form.save()
            messages.success(request, "Building added successfully.")
            return redirect("locations:buildings")
    else:
        form = BuildingForm()
    return render(request, "locations/building_list.html", {"buildings": buildings, "form": form})

@role_required("AUTHORITY", "ADMIN")
def floor_list(request):
    floors = Floor.objects.select_related("department").all()
    if request.method == "POST":
        form = FloorForm(request.POST)
        if form.is_valid():
            form.save()
            messages.success(request, "Floor added successfully.")
            return redirect("locations:floors")
    else:
        form = FloorForm()
    return render(request, "locations/floor_list.html", {"floors": floors, "form": form})

@role_required("AUTHORITY", "ADMIN")
def room_list(request):
    # Added department to select_related
    rooms = Room.objects.select_related("floor__department", "department").all()
    if request.method == "POST":
        form = RoomForm(request.POST)
        if form.is_valid():
            form.save()
            messages.success(request, "Room added successfully.")
            return redirect("locations:rooms")
    else:
        form = RoomForm()
    return render(request, "locations/room_list.html", {"rooms": rooms, "form": form})

@role_required("AUTHORITY", "ADMIN")
def department_list(request):
    departments = Department.objects.all()
    if request.method == "POST":
        form = DepartmentForm(request.POST)
        if form.is_valid():
            form.save()
            messages.success(request, "Department added successfully.")
            return redirect("locations:departments")
    else:
        form = DepartmentForm()
    return render(request, "locations/department_list.html", {"departments": departments, "form": form})