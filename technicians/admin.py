from django.contrib import admin
from .models import TechnicianProfile, TechnicianSkill, TechnicianAssignment, MaintenanceWorkReport
admin.site.register([TechnicianProfile, TechnicianSkill, TechnicianAssignment, MaintenanceWorkReport])