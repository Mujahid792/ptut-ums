from django.urls import path
from . import views

app_name = "locations"

urlpatterns = [
    path("buildings/", views.building_list, name="buildings"),
    path("floors/", views.floor_list, name="floors"),
    path("rooms/", views.room_list, name="rooms"),
    path("departments/", views.department_list, name="departments"),
]