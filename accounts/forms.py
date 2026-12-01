from django import forms
from django.contrib.auth.forms import AuthenticationForm
from .models import User
from complaints.models import ComplaintCategory  # <-- Import categories


class LoginForm(AuthenticationForm):
    username = forms.CharField(
        widget=forms.TextInput(attrs={"placeholder": "Email or Username", "class": "form-control"})
    )
    password = forms.CharField(
        widget=forms.PasswordInput(attrs={"placeholder": "Password", "class": "form-control"})
    )


class RegisterForm(forms.ModelForm):
    password1 = forms.CharField(widget=forms.PasswordInput(attrs={"class": "form-control", "placeholder": "Password"}))
    password2 = forms.CharField(
        widget=forms.PasswordInput(attrs={"class": "form-control", "placeholder": "Confirm Password"}))

    class Meta:
        model = User
        # ADDED "specialization" to the fields list
        fields = ["first_name", "last_name", "username", "email", "phone", "role", "specialization"]
        widgets = {
            "first_name": forms.TextInput(attrs={"class": "form-control"}),
            "last_name": forms.TextInput(attrs={"class": "form-control"}),
            "username": forms.TextInput(attrs={"class": "form-control"}),
            "email": forms.EmailInput(attrs={"class": "form-control"}),
            "phone": forms.TextInput(attrs={"class": "form-control"}),
            # ADDED id="id_role" so JavaScript can find it
            "role": forms.Select(attrs={"class": "form-select", "id": "id_role"}),
            # ADDED specialization widget
            "specialization": forms.Select(attrs={"class": "form-select", "id": "id_specialization"}),
        }

    def clean(self):
        data = super().clean()
        if data.get("password1") != data.get("password2"):
            raise forms.ValidationError("Passwords do not match")
        return data

    def save(self, commit=True):
        user = super().save(commit=False)
        user.set_password(self.cleaned_data["password1"])

        # If the user is not a technician, clear their specialization
        if user.role != "TECHNICIAN":
            user.specialization = None

        if commit:
            user.save()
        return user