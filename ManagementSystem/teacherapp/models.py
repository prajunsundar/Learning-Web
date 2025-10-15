from django.conf import settings
from django.db import models
from adminapp.models import Category

class Instructor(models.Model):
    teacher = models.OneToOneField(settings.AUTH_USER_MODEL, on_delete=models.CASCADE,related_name='instructor')
    qualification=models.CharField(max_length=200)

    def __str__(self):
        return f"{self.teacher.first_name}-{self.qualification}"




class Course(models.Model):
    instructor=models.ForeignKey(Instructor,on_delete=models.CASCADE,related_name='courses')
    title=models.CharField(max_length=200)
    category=models.ForeignKey(Category,on_delete=models.CASCADE,related_name='courses')
    description=models.TextField(blank=True,null=True)
    thumbnail=models.ImageField(upload_to='thumbnail',blank=True,null=True)
    created_at = models.DateTimeField(auto_now_add=True)

    def __str__(self):
        return f"{self.title}-{self.instructor}"


class Content(models.Model):
    CONTENT_TYPE=[('video','Video'),
                  ('pdf','PDF'),
                  ('ppt','PPT')]
    course=models.ForeignKey(Course,on_delete=models.CASCADE,related_name='content')
    file=models.FileField(upload_to='materials')
    content_type=models.CharField(max_length=10,choices=CONTENT_TYPE)
    module=models.CharField(max_length=200)

    uploaded_at=models.DateTimeField(auto_now_add=True)

    def __str__(self):
        return f"{self.course}"




class Quiz(models.Model):
    course = models.ForeignKey(Course, on_delete=models.CASCADE, related_name="quizzes")
    teacher = models.ForeignKey(Instructor, on_delete=models.CASCADE, related_name="quizzes")
    module = models.CharField(max_length=255)
    allow_retry=models.BooleanField(default=False)
    duration_minutes=models.PositiveIntegerField(default=5)
    created_at = models.DateTimeField(auto_now_add=True)

    def __str__(self):
        return f"{self.module} ({self.course.title})"

    @property
    def total_question(self):
        return self.questions.count()



class Question(models.Model):
    quiz = models.ForeignKey(Quiz, on_delete=models.CASCADE, related_name="questions")
    text = models.CharField(max_length=500)

    def __str__(self):
        return self.text



class Choice(models.Model):
    question = models.ForeignKey(Question, on_delete=models.CASCADE, related_name="choices")
    text = models.CharField(max_length=300)
    is_correct = models.BooleanField(default=False)  # Marks the correct answer

    def __str__(self):
        return f"{self.text} ({'Correct' if self.is_correct else 'Wrong'})"






