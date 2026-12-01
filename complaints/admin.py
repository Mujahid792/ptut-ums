from django.contrib import admin
from .models import (Complaint, ComplaintCategory, ComplaintImage,
                     ComplaintStatusHistory, ComplaintFeedback)

class ImageInline(admin.TabularInline):
    model = ComplaintImage
    extra = 1

@admin.register(Complaint)
class ComplaintAdmin(admin.ModelAdmin):
    list_display = ("complaint_id", "category", "student", "status", "priority", "created_at")
    list_filter = ("status", "priority", "category")
    search_fields = ("complaint_id", "description")
    inlines = [ImageInline]

admin.site.register([ComplaintCategory, ComplaintStatusHistory, ComplaintFeedback])