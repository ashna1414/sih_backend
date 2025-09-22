from django.db import models
from users.models import CustomUser

class Course(models.Model):
    name = models.CharField(max_length=100)
    code = models.CharField(max_length=20, unique=True)
    faculty = models.ForeignKey(
        CustomUser,
        on_delete=models.CASCADE,
        limit_choices_to={'role': 'faculty'},
        related_name='teaching_courses'
    )
    students = models.ManyToManyField(
        CustomUser,
        related_name='enrolled_courses',
        limit_choices_to={'role': 'student'}
    )

    def __str__(self):
        return f"{self.code} - {self.name}"


class Attendance(models.Model):
    course = models.ForeignKey(Course, on_delete=models.CASCADE)
    student = models.ForeignKey(CustomUser, on_delete=models.CASCADE, limit_choices_to={'role': 'student'})
    date = models.DateField()
    status = models.BooleanField(default=True)  # True=present, False=absent

    def __str__(self):
        return f"{self.student.username} - {self.course.code} - {self.date}"


class Marks(models.Model):
    course = models.ForeignKey(Course, on_delete=models.CASCADE)
    student = models.ForeignKey(CustomUser, on_delete=models.CASCADE, limit_choices_to={'role': 'student'})
    exam_type = models.CharField(max_length=50)  # "Midterm", "Final", etc.
    score = models.FloatField()

    def __str__(self):
        return f"{self.student.username} - {self.course.code} - {self.exam_type}"