from django.shortcuts import render,redirect,get_object_or_404
from teacherapp.models import Instructor,Course,Content,Quiz
from studentapp.models import *
from .models import Notification,Category
from userapp.models import UserProfile
from django.contrib import messages
from django.db.models import Count, Sum
from django.contrib.auth.decorators import login_required


def Index(request):
    return render(request,'index.html')


@login_required
def AdminDash(request):
    teachers=Instructor.objects.all()
    students=Student.objects.all()
    courses = Course.objects.all()
    materials = Content.objects.all()

    num_courses = Course.objects.count()
    teacher_count=Instructor.objects.count()
    students_count=Student.objects.count()
    num_users = int(teacher_count)+int(students_count)
    num_quizzes = Quiz.objects.count()


    top_students = (
        StudentAttempt.objects
        .values("student__student__first_name")
        .annotate(total_score=Sum("score"))
        .order_by("-total_score")[:5]
    )


    popular_courses = (
        Course.objects.annotate(num_students=Count("student",distinct=True))
        .order_by("-num_students")[:5]
    )


    student_names = [s["student__student__first_name"] for s in top_students]
    student_scores = [s["total_score"] for s in top_students]

    course_titles = [c.title for c in popular_courses]
    course_counts = [c.num_students for c in popular_courses]

    context={
        'student':students,
        'teacher':teachers,
        'course':courses,
        'material':materials,
        "num_courses": num_courses,
        "num_users": num_users,
        "num_quizzes": num_quizzes,
        "top_students": top_students,
        "popular_courses": popular_courses,
        "student_names": student_names,
        "student_scores": student_scores,
        "course_titles": course_titles,
        "course_counts": course_counts,

    }
    return render(request,'admin dash.html',context)

@login_required
def AllCategory(request):
    category=Category.objects.all()
    return render(request,'all category.html',{'category':category})

@login_required
def AddCategory(request):
    if request.method == 'POST':
        name=request.POST.get('name')
        Category.objects.create(name=name)
        messages.success(request,'New category is added')

        return redirect('adminapp:all-category')
    return render(request,'add category.html')


@login_required
def EditCategory(request,cat_id):
    cat=get_object_or_404(Category,id=cat_id)
    if request.method == 'POST':
        name=request.POST.get('name')
        cat.name=name
        cat.save()

        messages.success(request,'Category is updated')
        return redirect('adminapp:all-category')
    return render(request,'edit category.html',{'cat':cat})


@login_required
def CancelCategory(request,cat_id):
    cat=get_object_or_404(Category,id=cat_id)
    cat.delete()
    messages.success(request,'category is deleted')
    return redirect('adminapp:all-category')



@login_required
def AllAdminTeachers(request):
    teachers=Instructor.objects.all()
    return render(request,'admin teacher.html',{'teacher':teachers})


@login_required
def AllAdminStudents(request):
    students=Student.objects.all()
    return render(request,'admin student.html',{'student':students})



@login_required
def AllAdminCourses(request):
    courses = Course.objects.all()
    return render(request,'admin course.html',{'course':courses})




@login_required
def EditIntructor(request,instructor_id):
    instructor=get_object_or_404(Instructor,id=instructor_id)
    user=UserProfile.objects.get(id=instructor.teacher_id)
    if request.method == 'POST':
        first_name=request.POST.get('first_name')
        last_name = request.POST.get('last_name')
        username = request.POST.get('username')
        email = request.POST.get('email')
        qualification = request.POST.get('qualification')

        user.first_name=first_name
        user.last_name=last_name
        user.email=email
        user.save()
        instructor.qualification=qualification
        instructor.save()
        messages.success(request,'Instructor details updated')
        return redirect('adminapp:admin-teacher')
    return render(request,'edit teacher details.html',{'instructor':instructor,'user':user})



@login_required
def EditStudent(request, student_id):
    student= get_object_or_404(Student, id=student_id)
    user = UserProfile.objects.get(id=student.student_id)
    course=Course.objects.all()
    if request.method == 'POST':
        first_name = request.POST.get('first_name')
        last_name = request.POST.get('last_name')
        username = request.POST.get('username')
        email = request.POST.get('email')
        course_id = request.POST.get('course')

        user.first_name = first_name
        user.last_name = last_name
        user.email = email
        user.save()

        student.course.add(course_id)

        messages.success(request, 'Student details updated')
        return redirect('adminapp:admin-student')
    return render(request,'edit student details.html',{'student':student,'user':user,'course':course})

@login_required
def CancelStudent(request,student_id):
    student= get_object_or_404(Student, id=student_id)
    user = UserProfile.objects.get(id=student.student_id)
    fullname = user.get_full_name()
    student.delete()
    user.delete()
    messages.success(request,f"{fullname} data deleted")
    return redirect('adminapp:admin-student')

@login_required
def CancelInstructor(request,instructor_id):
    instructor=get_object_or_404(Instructor,id=instructor_id)
    user=UserProfile.objects.get(id=instructor.teacher_id)
    fullname = user.get_full_name()

    instructor.delete()
    user.delete()
    messages.success(request,f"{fullname} data deleted")
    return redirect('adminapp:admin-teacher')


@login_required
def CancelCourse(request,course_id):
    course=get_object_or_404(Course,id=course_id)
    course.delete()
    messages.success(request,f" Course {course.title} deleted")
    return redirect('adminapp:admin-course')



@login_required
def IntructorPasswordReset(request,instructor_id):
    instructor=get_object_or_404(Instructor,id=instructor_id)
    user=UserProfile.objects.get(id=instructor.teacher_id)
    fullname = user.get_full_name()
    if request.method == 'POST':
        pwd1=request.POST.get('password1')
        pwd2 = request.POST.get('password2')

        if pwd1 == pwd2:
            user.set_password(pwd1)
            user.force_password_change=True
            user.save()
            Notification.objects.create(user=user,message="Your password was reseted")
            messages.success(request,f"Instructor {fullname} password reseted")
            return redirect('adminapp:admin-teacher')
        else:
            messages.warning(request, f"Password is not matching")
            return redirect('adminapp:reset-instructor')
    return render(request,'teacher reset.html')



@login_required
def StudentPasswordReset(request, student_id):
    student = get_object_or_404(Student, id=student_id)
    user = UserProfile.objects.get(id=student.student_id)
    fullname = user.get_full_name()
    if request.method == 'POST':
        pwd1 = request.POST.get('password1')
        pwd2 = request.POST.get('password2')

        if pwd1 == pwd2:
            user.set_password(pwd1)
            user.force_password_change = True
            user.save()
            Notification.objects.create(user=user, message="Your password was reseted ")
            messages.success(request, f"Student {fullname} password reseted")
            return redirect('adminapp:admin-student')
        else:
            messages.warning(request, f"Password is not matching")
            return redirect('adminapp:reset-student')
    return render(request,'student reset.html')


@login_required
def DeleteCourse(request,course_id):
    course=get_object_or_404(Course,id=course_id)
    course.delete()
    messages.success(request,f"{course.title} is deleted")
    return redirect('adminapp:admin-dash')




@login_required
def AdminMaterialView(request,):
    teacher=Instructor.objects.filter(courses__content__isnull=False).distinct()
    return render(request,'admin material view.html',{'teacher':teacher})


@login_required
def MaterialView(request,teacher_id):
    content=Content.objects.filter(course__instructor_id__teacher_id=teacher_id)
    return render(request,'admin material.html',{'material':content})


@login_required
def RemoveMaterial(request,material_id):
    material=get_object_or_404(Content,id=material_id)
    material.delete()
    messages.success(request,f"{material.module} content is removed")
    return redirect('adminapp:admin-material-view')



@login_required
def AdminQuizView(request):
    teacher = Instructor.objects.filter(quizzes__isnull=False).distinct()
    return render(request, 'admin quiz view.html', {'teacher': teacher})

@login_required
def QuizView(request,teacher_id):
    quiz=Quiz.objects.filter(course__instructor_id__teacher_id=teacher_id)
    return render(request,'admin quiz.html',{'quiz':quiz})


@login_required
def QuizSingleView(request,quiz_id):
    quiz=get_object_or_404(Quiz,id=quiz_id)
    return render(request,'single quiz view.html',{'quiz':quiz})


@login_required
def RemoveQuiz(request,quiz_id):
    quiz=get_object_or_404(Quiz,id=quiz_id)
    quiz.delete()
    messages.success(request,f"{quiz.module} is deleted")
    return redirect('adminapp:admin-quiz-view')