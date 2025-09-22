from rest_framework import generics, permissions
from rest_framework.views import APIView
from rest_framework.response import Response
from .models import Course, Attendance, Marks
from .serializers import CourseSerializer, AttendanceSerializer, MarksSerializer

# ========== CRUD ==========

class CourseListCreateView(generics.ListCreateAPIView):
    queryset = Course.objects.all()
    serializer_class = CourseSerializer
    permission_classes = [permissions.IsAuthenticated]


class AttendanceListCreateView(generics.ListCreateAPIView):
    queryset = Attendance.objects.all()
    serializer_class = AttendanceSerializer
    permission_classes = [permissions.IsAuthenticated]


class MarksListCreateView(generics.ListCreateAPIView):
    queryset = Marks.objects.all()
    serializer_class = MarksSerializer
    permission_classes = [permissions.IsAuthenticated]

# ========== DASHBOARDS ==========

class StudentDashboard(APIView):
    permission_classes = [permissions.IsAuthenticated]

    def get(self, request):
        if request.user.role != "student":
            return Response({"error": "Only students allowed"}, status=403)
        courses = request.user.enrolled_courses.all()
        marks = Marks.objects.filter(student=request.user)
        attendance = Attendance.objects.filter(student=request.user)
        return Response({
            "courses": [c.name for c in courses],
            "marks": [
                {"course": m.course.code, "exam": m.exam_type, "score": m.score}
                for m in marks
            ],
            "attendance": [
                {"course": a.course.code, "date": str(a.date), "status": a.status}
                for a in attendance
            ],
        })


class FacultyDashboard(APIView):
    permission_classes = [permissions.IsAuthenticated]

    def get(self, request):
        if request.user.role != "faculty":
            return Response({"error": "Only faculty allowed"}, status=403)
        courses = request.user.teaching_courses.all()
        return Response({"courses": [c.name for c in courses]})


class AdminDashboard(APIView):
    permission_classes = [permissions.IsAuthenticated]

    def get(self, request):
        if request.user.role != "admin":
            return Response({"error": "Only admins allowed"}, status=403)
        return Response({
            "total_users": request.user.__class__.objects.count(),
            "total_courses": Course.objects.count(),
            "total_attendance_records": Attendance.objects.count(),
            "total_marks_records": Marks.objects.count(),
        })