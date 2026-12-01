from django import forms
from complaints.choices import STATUS_CHOICES


class WorkStatusForm(forms.Form):
    # Only allow the technician to set these specific statuses
    status = forms.ChoiceField(
        choices=[c for c in STATUS_CHOICES if c[0] in ("ASSIGNED", "IN_PROGRESS", "RESOLVED")],
        widget=forms.Select(attrs={"class": "form-select"})
    )

    note = forms.CharField(
        required=False,
        widget=forms.Textarea(attrs={
            "rows": 3,
            "class": "form-control",
            "placeholder": "Started the repair work..."
        })
    )

    work_done = forms.CharField(
        required=False,
        widget=forms.Textarea(attrs={
            "rows": 3,
            "class": "form-control",
            "placeholder": "Describe what was fixed..."
        })
    )

    evidence = forms.ImageField(
        required=False,
        widget=forms.ClearableFileInput(attrs={"class": "form-control"})
    )