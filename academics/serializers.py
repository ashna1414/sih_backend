from rest_framework import serializers
from .models import Course, Attendance, Marks

class CourseSerializer(serializers.ModelSerializer):
    class Meta:
        model = Course
        fields = ['id', 'name', 'code', 'faculty', 'students']

class AttendanceSerializer(serializers.ModelSerializer):
    class Meta:
        model = Attendance
        fields = ['id', 'course', 'student', 'date', 'status']

class MarksSerializer(serializers.ModelSerializer):
    class Meta:
        model = Marks
        fields = ['id', 'course', 'student', 'exam_type', 'score']
        