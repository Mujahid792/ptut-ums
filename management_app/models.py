from django.db import models
from django.conf import settings

class ReviewLog(models.Model):
    complaint = models.ForeignKey("complaints.Complaint", on_delete=models.CASCADE, related_name="reviews")
    reviewer = models.ForeignKey(settings.AUTH_USER_MODEL, on_delete=models.CASCADE)
    decision = models.CharField(max_length=20, choices=[
        ("APPROVED", "Approved"),
        ("REJECTED", "Rejected"),
        ("NEEDS_INFO", "Needs More Info"),
    ])
    remarks = models.TextField(blank=True)
    reviewed_at = models.DateTimeField(auto_now_add=True)

    def __str__(self):
        return f"{self.complaint.complaint_id} - {self.decision}"