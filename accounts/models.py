from django.contrib.auth.models import AbstractUser
from django.db import models
from .managers import CustomUserManager
from cloudinary.models import CloudinaryField


class User(AbstractUser):
    class Role(models.TextChoices):
        STUDENT = "STUDENT", "Student"
        TEACHER = "TEACHER", "Teacher"
        FACULTY = "FACULTY", "Faculty Member"
        TECHNICIAN = "TECHNICIAN", "Technician"
        AUTHORITY = "AUTHORITY", "Higher Authority"
        ADMIN = "ADMIN", "Admin"

    email = models.EmailField(unique=True)
    role = models.CharField(max_length=20, choices=Role.choices, default=Role.STUDENT)
    phone = models.CharField(max_length=20, blank=True)
    department = models.CharField(max_length=100, blank=True)

    specialization = models.ForeignKey(
        "complaints.ComplaintCategory",
        on_delete=models.SET_NULL,
        null=True,
        blank=True
    )

    avatar = CloudinaryField('avatar', folder='ptut_ums/avatars', blank=True, null=True)

    USERNAME_FIELD = "username"
    REQUIRED_FIELDS = ["email"]

    objects = CustomUserManager()

    def __str__(self):
        return f"{self.get_full_name() or self.username} ({self.role})"