from django.urls import path
from .views import (
    CourseListCreateView,
    AttendanceListCreateView,
    MarksListCreateView,
    StudentDashboard,
    FacultyDashboard,
    AdminDashboard,
)

urlpatterns = [
    path("courses/", CourseListCreateView.as_view(), name="courses"),
    path("attendance/", AttendanceListCreateView.as_view(), name="attendance"),
    path("marks/", MarksListCreateView.as_view(), name="marks"),
    path("student/dashboard/", StudentDashboard.as_view(), name="student-dashboard"),
    path("faculty/dashboard/", FacultyDashboard.as_view(), name="faculty-dashboard"),
    path("admin/dashboard/", AdminDashboard.as_view(), name="admin-dashboard"),
]