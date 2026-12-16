from django.urls import path
from . import views

app_name = "management"

urlpatterns = [
    path("", views.authority_dashboard, name="dashboard"),
    path("all/", views.all_complaints, name="all_complaints"),
    path("review/<int:pk>/", views.review_complaint, name="review"),
    path("assign/<int:pk>/", views.assign_technician, name="assign"),
    path("reports/", views.reports_view, name="reports"),
    path("categories/", views.manage_categories, name="categories"),

    # ADD THIS LINE:
    path("reports/export/", views.export_complaints_csv, name="export_csv"),
]