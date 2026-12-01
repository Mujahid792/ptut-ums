from django.db import models
from django.conf import settings
from cloudinary.models import CloudinaryField
from .choices import STATUS_CHOICES, PRIORITY_CHOICES, CATEGORY_CHOICES


class ComplaintCategory(models.Model):
    name = models.CharField(max_length=100)
    # REMOVED choices=CATEGORY_CHOICES so you can type any custom code
    code = models.CharField(max_length=30, unique=True)

    def __str__(self):
        return self.name


# ... (keep the rest of your Complaint, ComplaintImage, etc. models exactly as they are) ...

class Complaint(models.Model):
    complaint_id = models.CharField(max_length=20, unique=True)
    student = models.ForeignKey(settings.AUTH_USER_MODEL, on_delete=models.CASCADE, related_name="complaints")
    category = models.ForeignKey(ComplaintCategory, on_delete=models.PROTECT)
    location = models.ForeignKey("locations.Room", on_delete=models.PROTECT, null=True, blank=True)
    description = models.TextField()
    priority = models.CharField(max_length=10, choices=PRIORITY_CHOICES, default="MEDIUM")
    status = models.CharField(max_length=20, choices=STATUS_CHOICES, default="PENDING_REVIEW")
    created_at = models.DateTimeField(auto_now_add=True)
    updated_at = models.DateTimeField(auto_now=True)

    class Meta:
        ordering = ["-created_at"]

    def __str__(self): return f"{self.complaint_id} - {self.category}"


class ComplaintImage(models.Model):
    complaint = models.ForeignKey(Complaint, on_delete=models.CASCADE, related_name="images")
    # CHANGE THIS LINE:
    image = CloudinaryField('image')
    uploaded_at = models.DateTimeField(auto_now_add=True)

class ComplaintStatusHistory(models.Model):
    complaint = models.ForeignKey(Complaint, on_delete=models.CASCADE, related_name="history")
    status = models.CharField(max_length=20, choices=STATUS_CHOICES)
    note = models.TextField(blank=True)
    changed_by = models.ForeignKey(settings.AUTH_USER_MODEL, on_delete=models.SET_NULL, null=True)
    changed_at = models.DateTimeField(auto_now_add=True)


class ComplaintFeedback(models.Model):
    complaint = models.OneToOneField(Complaint, on_delete=models.CASCADE, related_name="feedback")
    rating = models.PositiveSmallIntegerField(choices=[(i, str(i)) for i in range(1, 6)])
    comment = models.TextField(blank=True)
    created_at = models.DateTimeField(auto_now_add=True)