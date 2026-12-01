from django import forms
from .models import Building, Floor, Room, Department

class BuildingForm(forms.ModelForm):
    class Meta:
        model = Building
        fields = ["name", "code"]
        widgets = {
            "name": forms.TextInput(attrs={"class": "form-control", "placeholder": "e.g., Academic Block A"}),
            "code": forms.TextInput(attrs={"class": "form-control", "placeholder": "e.g., ABA"}),
        }

class FloorForm(forms.ModelForm):
    class Meta:
        model = Floor
        fields = ["department", "number"] # CHANGED to department
        widgets = {
            "department": forms.Select(attrs={"class": "form-select"}),
            "number": forms.TextInput(attrs={"class": "form-control", "placeholder": "e.g., Ground, 1st, 2nd"}),
        }

class RoomForm(forms.ModelForm):
    class Meta:
        model = Room
        fields = ["floor", "name", "department"]
        widgets = {
            "floor": forms.Select(attrs={"class": "form-select"}),
            "name": forms.TextInput(attrs={"class": "form-control", "placeholder": "e.g., Room 101, Library"}),
            "department": forms.Select(attrs={"class": "form-select"}),
        }

class DepartmentForm(forms.ModelForm):
    class Meta:
        model = Department
        fields = ["name"]
        widgets = {
            "name": forms.TextInput(attrs={"class": "form-control", "placeholder": "e.g., Computer Science"}),
        }