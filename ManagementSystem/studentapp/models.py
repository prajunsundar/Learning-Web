from django.conf import settings
from django.db import models
from teacherapp.models import Course,Content,Quiz
from teacherapp.models import Instructor


class Student(models.Model):
    student = models.OneToOneField(settings.AUTH_USER_MODEL, on_delete=models.CASCADE,related_name='student')
    course=models.ManyToManyField(Course,blank=True,related_name='student')

    def __str__(self):
        return f"{self.student.first_name}-{self.course}"

    def get_all_teachers(self):
        instructors = Instructor.objects.filter(courses__student=self).distinct()
        return instructors


class StudentAttempt(models.Model):
    student = models.ForeignKey(Student, on_delete=models.CASCADE)
    quiz = models.ForeignKey(Quiz, on_delete=models.CASCADE, related_name="attempts")
    score = models.IntegerField(default=0)
    attempted_at = models.DateTimeField(auto_now_add=True)

    class Meta:
        unique_together=('student','quiz')

    def __str__(self):
        return f"{self.student.student.username} - {self.quiz.module} ({self.score})"



class ContentProgress(models.Model):
    student = models.ForeignKey(Student, on_delete=models.CASCADE,related_name='progress')
    content = models.ForeignKey(Content, on_delete=models.CASCADE,related_name='progress')
    watched_percentage = models.FloatField(default=0.0)  # % of video watched
    completed = models.BooleanField(default=False)
    last_watched_at = models.DateTimeField(auto_now=True)

    class Meta:
        unique_together = ('student', 'content')

    def __str__(self):
        return f"{self.student.user.username} - {self.content.title} ({self.progress}%)"