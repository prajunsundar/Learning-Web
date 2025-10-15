from django.urls import path
from .views import *
app_name='adminapp'

urlpatterns=[
    path('',Index,name='index'),
    path('admin-dash',AdminDash,name='admin-dash'),
    path('admin-all-student',AllAdminStudents,name='admin-student'),
    path('admin-all-teacher', AllAdminTeachers, name='admin-teacher'),
    path('admin-all-course', AllAdminCourses, name='admin-course'),

    path('all-course-category',AllCategory,name='all-category'),
    path('add-course-category', AddCategory, name='add-category'),
    path('edit-course-category/<int:cat_id>/', EditCategory, name='edit-category'),
    path('cancel-course-category/<int:cat_id>/', CancelCategory, name='cancel-category'),



    path('edit-teacher-details/<int:instructor_id>/', EditIntructor, name='edit-instructor'),
    path('cancel-teacher/<int:instructor_id>/', CancelInstructor, name='cancel-instructor'),
    path('reset-teacher-password/<int:instructor_id>/', IntructorPasswordReset, name='reset-instructor'),

    path('edit-student-details/<int:student_id>/', EditStudent, name='edit-student'),
    path('cancel-student/<int:student_id>/', CancelStudent, name='cancel-student'),
    path('reset-student-password/<int:student_id>/', StudentPasswordReset, name='reset-student'),

    path('cancel-course/<int:course_id>/', CancelCourse, name='cancel-course'),

    path('admin-material-view', AdminMaterialView, name='admin-material-view'),
    path('admin-material/<int:teacher_id>/',MaterialView,name='material-view'),
    path('remove-material/<int:material_id>/', RemoveMaterial, name='remove-material'),

    path('admin-quiz-view', AdminQuizView, name='admin-quiz-view'),
    path('admin-quiz/<int:teacher_id>/', QuizView, name='quiz-view'),
    path('admin-single-quiz/<int:quiz_id>/', QuizSingleView, name='quiz-single-view'),
    path('remove-quiz/<int:quiz_id>/', RemoveQuiz, name='remove-quiz'),




]