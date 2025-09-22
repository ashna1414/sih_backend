from django.urls import path
from .views import (
    CourseListCreateView,
    AttendanceListCreateView,
    MarksListCreateView,
    StudentDashboard,
    FacultyDashboard,
    AdminDashboard
)

urlpatterns = [
    path("courses/", CourseListCreateView.as_view()),
    path("attendance/", AttendanceListCreateView.as_view()),
    path("marks/", MarksListCreateView.as_view()),
    path("student/dashboard/", StudentDashboard.as_view()),
    path("faculty/dashboard/", FacultyDashboard.as_view()),
    path("admin/dashboard/", AdminDashboard.as_view()),
]