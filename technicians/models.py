from django.db import models
from django.conf import settings


class TechnicianProfile(models.Model):
    user = models.OneToOneField(settings.AUTH_USER_MODEL, on_delete=models.CASCADE,
                                related_name="technician_profile")
    phone = models.CharField(max_length=20, blank=True)

    # Keep this as a CharField so we can save the category name as text
    specialization = models.CharField(max_length=100, blank=True)

    available = models.BooleanField(default=True)

    def __str__(self):
        return f"Technician: {self.user.get_full_name() or self.user.username}"

class TechnicianSkill(models.Model):
    technician = models.ForeignKey(TechnicianProfile, on_delete=models.CASCADE, related_name="skills")
    name = models.CharField(max_length=100)
    def __str__(self): return self.name


class TechnicianAssignment(models.Model):
    complaint = models.OneToOneField("complaints.Complaint", on_delete=models.CASCADE,
                                     related_name="assignment")
    technician = models.ForeignKey(TechnicianProfile, on_delete=models.CASCADE,
                                   related_name="assignments")
    assigned_at = models.DateTimeField(auto_now_add=True)
    note = models.TextField(blank=True)
    def __str__(self): return f"{self.complaint.complaint_id} -> {self.technician}"


class MaintenanceWorkReport(models.Model):
    assignment = models.ForeignKey(TechnicianAssignment, on_delete=models.CASCADE,
                                   related_name="reports")
    work_done = models.TextField()
    evidence = models.ImageField(upload_to="work_evidence/", blank=True, null=True)
    created_at = models.DateTimeField(auto_now_add=True)
    def __str__(self): return f"Report #{self.pk}"