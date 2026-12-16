from django.urls import path
from . import views

app_name = "locations"

urlpatterns = [
    path("buildings/", views.building_list, name="buildings"),
    path("floors/", views.floor_list, name="floors"),
    path("rooms/", views.room_list, name="rooms"),
    path("departments/", views.department_list, name="departments"),

    # Department Edit/Delete
    path("departments/edit/<int:pk>/", views.edit_department, name="edit_department"),
    path("departments/delete/<int:pk>/", views.delete_department, name="delete_department"),

    # Floor Edit/Delete
    path("floors/edit/<int:pk>/", views.edit_floor, name="edit_floor"),
    path("floors/delete/<int:pk>/", views.delete_floor, name="delete_floor"),

    # Room Edit/Delete
    path("rooms/edit/<int:pk>/", views.edit_room, name="edit_room"),
    path("rooms/delete/<int:pk>/", views.delete_room, name="delete_room"),
]