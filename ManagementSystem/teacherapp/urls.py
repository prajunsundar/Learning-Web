from django.urls import path
from .views import *
app_name='teacherapp'

urlpatterns=[

    path('teacher-dashboard',TeacherDash,name='teacher-dash'),
    path('all-student', AllStudent, name='all-students'),

    path('all-lesson', AllLessonCourses, name='all-lessons'),
    path('lesson-completed-student/<int:course_id>/', LessonsCompleted, name='lessons-completed'),
    path('quiz-completed-student', QuizCompleted, name='quiz-submited'),

    path('add-new-course',AddCourse,name='add-course'),
    path('edit-course/<int:course_id>/', EditCourse, name='edit-course'),
    path('delete-course/<int:course_id>/', DeleteCourse, name='delete-course'),
    path('add-new-content', AddContent, name='add-material'),
    path('add-new-quiz', CreateQuiz, name='add-quiz'),



]