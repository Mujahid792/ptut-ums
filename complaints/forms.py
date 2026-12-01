from django import forms
from .models import Complaint, ComplaintFeedback, ComplaintCategory
from .choices import PRIORITY_CHOICES

# 1. Form used by Students
class ComplaintForm(forms.ModelForm):
    priority = forms.ChoiceField(
        choices=PRIORITY_CHOICES,
        initial="MEDIUM",
        widget=forms.Select(attrs={"class": "form-select"})
    )

    class Meta:
        model = Complaint
        fields = ["category", "location", "description", "priority"]
        widgets = {
            "category": forms.Select(attrs={"class": "form-select"}),
            "location": forms.Select(attrs={"class": "form-select"}),
            "description": forms.Textarea(attrs={
                "class": "form-control",
                "rows": 5,
                "maxlength": 500,
                "placeholder": "Describe the issue in detail...",
            }),
        }

# 2. Form used for Feedback
class FeedbackForm(forms.ModelForm):
    class Meta:
        model = ComplaintFeedback
        fields = ["rating", "comment"]
        widgets = {
            "rating": forms.Select(choices=[(i, f"{i} ★") for i in range(1, 6)]),
            "comment": forms.Textarea(attrs={"rows": 4, "class": "form-control"}),
        }

# 3. Form used by Admin to add categories
class ComplaintCategoryForm(forms.ModelForm):
    class Meta:
        model = ComplaintCategory
        fields = ["name", "code"]
        widgets = {
            "name": forms.TextInput(attrs={"class": "form-control", "placeholder": "e.g., Plumber Problem"}),
            "code": forms.TextInput(attrs={"class": "form-control", "placeholder": "e.g., PLUMBER"}), # CHANGED TO TextInput
        }