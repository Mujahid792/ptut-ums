from django.urls import path
from . import views
app_name = "technicians"
urlpatterns = [
    path("", views.technician_dashboard, name="dashboard"),
    path("assigned/", views.assigned_complaints, name="assigned"),
    path("update/<int:pk>/", views.update_work_status, name="update_status"),
]