from django.urls import path
from .views import *
app_name='studentapp'

urlpatterns=[

    path('student-dashboard',StudentDash,name='student-dash'),

    path('profile-reset',PorfileReset,name='profile-reset'),

    path('all-courses',AllCourses,name='allcourse'),
    path('select-courses/<int:course_id>/', SelectCourse, name='select-course'),

    path('all-material', Materials, name='all-material'),
    path("progress/update/<int:content_id>/", update_progress, name="update_progress"),

    path('quiz-view',Quizz,name='quiz-view'),
    path('quiz-attempt/<int:quiz_id>/', AttemptQuiz, name='attempt-quiz'),
    path('quiz-score', QuizScore, name='quiz-score'),


]