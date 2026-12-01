from django.urls import path
from . import views

app_name = "management"

urlpatterns = [
    path("", views.authority_dashboard, name="dashboard"),
    path("all/", views.all_complaints, name="all_complaints"),
    path("review/<int:pk>/", views.review_complaint, name="review"), # <-- Needed for "Review" button
    path("assign/<int:pk>/", views.assign_technician, name="assign"), # <-- Needed for "Assign" button
    path("reports/", views.reports_view, name="reports"),
    path("categories/", views.manage_categories, name="categories"),
]