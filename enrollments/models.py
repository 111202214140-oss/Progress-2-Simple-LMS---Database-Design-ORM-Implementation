from django.db import models
from accounts.models import User
from courses.models import Course, Lesson
from django.db.models import Count

class EnrollmentQuerySet(models.QuerySet):
    def for_student_dashboard(self, student):
        return self.filter(student=student) \
                   .select_related('course') \
                   .prefetch_related('course__lessons', 'progress_set')

class Enrollment(models.Model):
    student = models.ForeignKey(User, limit_choices_to={'role':'student'}, on_delete=models.CASCADE)
    course = models.ForeignKey(Course, on_delete=models.CASCADE)
    enrolled_at = models.DateTimeField(auto_now_add=True)

    objects = EnrollmentQuerySet.as_manager()

    class Meta:
        unique_together = ('student', 'course')

    def __str__(self):
        return f"{self.student.username} - {self.course.title}"

class Progress(models.Model):
    enrollment = models.ForeignKey(Enrollment, on_delete=models.CASCADE)
    lesson = models.ForeignKey(Lesson, on_delete=models.CASCADE)
    completed = models.BooleanField(default=False)

    class Meta:
        unique_together = ('enrollment', 'lesson')

    def __str__(self):
        return f"{self.enrollment} - {self.lesson.title} - {'Done' if self.completed else 'Pending'}"