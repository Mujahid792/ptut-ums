from django.shortcuts import render, redirect, get_object_or_404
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

# ==========================================
# DELETE VIEWS
# ==========================================
@role_required("AUTHORITY", "ADMIN")
def delete_department(request, pk):
    dept = get_object_or_404(Department, pk=pk)
    dept.delete()
    messages.success(request, "Department deleted successfully.")
    return redirect("locations:departments")

@role_required("AUTHORITY", "ADMIN")
def delete_floor(request, pk):
    floor = get_object_or_404(Floor, pk=pk)
    floor.delete()
    messages.success(request, "Floor deleted successfully.")
    return redirect("locations:floors")

@role_required("AUTHORITY", "ADMIN")
def delete_room(request, pk):
    room = get_object_or_404(Room, pk=pk)
    room.delete()
    messages.success(request, "Room deleted successfully.")
    return redirect("locations:rooms")

# ==========================================
# EDIT VIEWS
# ==========================================
@role_required("AUTHORITY", "ADMIN")
def edit_department(request, pk):
    dept = get_object_or_404(Department, pk=pk)
    if request.method == "POST":
        form = DepartmentForm(request.POST, instance=dept)
        if form.is_valid():
            form.save()
            messages.success(request, "Department updated successfully.")
            return redirect("locations:departments")
    else:
        form = DepartmentForm(instance=dept)
    return render(request, "locations/edit_department.html", {"form": form, "dept": dept})

@role_required("AUTHORITY", "ADMIN")
def edit_floor(request, pk):
    floor = get_object_or_404(Floor, pk=pk)
    if request.method == "POST":
        form = FloorForm(request.POST, instance=floor)
        if form.is_valid():
            form.save()
            messages.success(request, "Floor updated successfully.")
            return redirect("locations:floors")
    else:
        form = FloorForm(instance=floor)
    return render(request, "locations/edit_floor.html", {"form": form, "floor": floor})

@role_required("AUTHORITY", "ADMIN")
def edit_room(request, pk):
    room = get_object_or_404(Room, pk=pk)
    if request.method == "POST":
        form = RoomForm(request.POST, instance=room)
        if form.is_valid():
            form.save()
            messages.success(request, "Room updated successfully.")
            return redirect("locations:rooms")
    else:
        form = RoomForm(instance=room)
    return render(request, "locations/edit_room.html", {"form": form, "room": room})