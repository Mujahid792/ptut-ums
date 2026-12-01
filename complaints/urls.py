from django.urls import path
from . import views

app_name = "complaints"

urlpatterns = [
    path("submit/", views.submit_complaint, name="submit"),
    path("", views.complaint_list, name="list"),
    path("<int:pk>/", views.complaint_detail, name="detail"),
    path("track/", views.track_complaint, name="track"),
    path("<int:pk>/feedback/", views.give_feedback, name="feedback"),
]