from django.db import models

class Building(models.Model):
    name = models.CharField(max_length=100)
    code = models.CharField(max_length=20, blank=True)
    def __str__(self): return self.name

class Department(models.Model):
    name = models.CharField(max_length=100)
    def __str__(self): return self.name

class Floor(models.Model):
    # CHANGED: Now links to Department instead of Building
    department = models.ForeignKey(Department, on_delete=models.CASCADE, related_name="floors")
    number = models.CharField(max_length=10)
    def __str__(self): return f"{self.department.name} - Floor {self.number}"

class Room(models.Model):
    floor = models.ForeignKey(Floor, on_delete=models.CASCADE, related_name="rooms")
    name = models.CharField(max_length=100)
    department = models.ForeignKey(Department, on_delete=models.SET_NULL, null=True, blank=True, related_name="room_set")
    def __str__(self): return f"{self.name} (Floor {self.floor.number})"