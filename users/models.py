from django.contrib.auth.models import AbstractUser, BaseUserManager
from django.db import models

# ---- Custom User Manager ----
class CustomUserManager(BaseUserManager):
    def create_user(self, username, email, password=None, **extra_fields):
        if not username:
            raise ValueError("Username is required")
        if not email:
            raise ValueError("Email is required")
        if not extra_fields.get("registration_number"):
            raise ValueError("Registration number is required")
        email = self.normalize_email(email)
        user = self.model(username=username, email=email, **extra_fields)
        user.set_password(password)
        user.save(using=self._db)
        return user

    def create_superuser(self, username, email, password=None, **extra_fields):
        extra_fields.setdefault("is_staff", True)
        extra_fields.setdefault("is_superuser", True)
        extra_fields.setdefault("role", "admin")
        if not extra_fields.get("registration_number"):
            raise ValueError("Superuser must have registration_number")
        return self.create_user(username, email, password, **extra_fields)


# ---- CustomUser base ----
class CustomUser(AbstractUser):
    ROLES = (
        ("student", "Student"),
        ("faculty", "Faculty"),
        ("admin", "Admin"),
    )
    role = models.CharField(max_length=20, choices=ROLES, default="student")
    registration_number = models.CharField(max_length=20, unique=True)

    objects = CustomUserManager()

    REQUIRED_FIELDS = ["email", "registration_number"]

    def __str__(self):
        return f"{self.username} ({self.role})"


# ---- Proxy Managers ----
class StudentManager(models.Manager):
    def get_queryset(self):
        return super().get_queryset().filter(role="student")

class FacultyManager(models.Manager):
    def get_queryset(self):
        return super().get_queryset().filter(role="faculty")

class AdminManager(models.Manager):
    def get_queryset(self):
        return super().get_queryset().filter(role="admin")


# ---- Proxy Models ----
class Student(CustomUser):
    objects = StudentManager()
    class Meta:
        proxy = True
        verbose_name = "Student"
        verbose_name_plural = "Students"

class Faculty(CustomUser):
    objects = FacultyManager()
    class Meta:
        proxy = True
        verbose_name = "Faculty"
        verbose_name_plural = "Faculty"

class AdminUser(CustomUser):
    objects = AdminManager()
    class Meta:
        proxy = True
        verbose_name = "Admin"
        verbose_name_plural = "Admins"