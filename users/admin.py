from django.contrib import admin
from django.contrib.auth.admin import UserAdmin
from .models import CustomUser, Student, Faculty, AdminUser

@admin.register(CustomUser)
class CustomUserAdmin(UserAdmin):
    model = CustomUser
    list_display = ["username", "email", "registration_number", "role", "is_staff"]
    list_filter = ["role", "is_staff"]
    search_fields = ["username", "email", "registration_number"]

# Separate menus for proxies
@admin.register(Student)
class StudentAdmin(UserAdmin):
    model = Student
    def get_queryset(self, request):
        return super().get_queryset(request).filter(role="student")

@admin.register(Faculty)
class FacultyAdmin(UserAdmin):
    model = Faculty
    def get_queryset(self, request):
        return super().get_queryset(request).filter(role="faculty")

@admin.register(AdminUser)
class AdminUserAdmin(UserAdmin):
    model = AdminUser
    def get_queryset(self, request):
        return super().get_queryset(request).filter(role="admin")