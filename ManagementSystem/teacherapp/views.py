from django.shortcuts import render,redirect,get_object_or_404
from .models import *
from studentapp.models import Student,StudentAttempt,ContentProgress
from django.contrib import messages
from adminapp.models import Notification,Category
import json
from django.http import JsonResponse
from django.views.decorators.csrf import csrf_exempt
from django.contrib.auth.decorators import login_required



@login_required
def TeacherDash(request):
    user = get_object_or_404(Instructor, teacher=request.user)
    course=Course.objects.filter(instructor=user)
    notification=Notification.objects.filter(user=request.user).order_by('-created_at')

    students = Student.objects.filter(course__in=user.courses.all()).distinct()
    chat_partners = students

    context={
        'course':course,
        'notification':notification,
        "chat_partners": chat_partners,

    }
    return render(request,'teacher dash.html',context)

@login_required
def AllStudent(request):
    teacher=request.user
    student = Student.objects.filter(course__instructor__teacher=teacher).select_related('student').prefetch_related('course')
    return render(request,'all student.html',{'student':student})


@login_required
def AllLessonCourses(request):
    teacher=Instructor.objects.filter(teacher=request.user)
    course=Course.objects.filter(instructor__in=teacher)
    return render(request,'all lesson course.html',{'course':course})


@login_required
def LessonsCompleted(request,course_id):
    course = Course.objects.get(id=course_id)

    progress_data = ContentProgress.objects.filter(content__course=course,content__content_type='video',watched_percentage__gte=90
                                                   ).select_related('student__student', 'content')

    context= {
        'course': course,
        'progress_data': progress_data,
    }

    return render(request,'lessons completed.html',context)






@login_required
def QuizCompleted(request):
    user = get_object_or_404(Instructor, teacher=request.user)
    quiz = Quiz.objects.filter(teacher=user)
    attempt = StudentAttempt.objects.filter(quiz__in=quiz).select_related('student', 'quiz')

    return render(request, 'quiz completed.html', {'attempt': attempt})




@login_required
def AddCourse(request):
    cat=Category.objects.all()
    if request.method == 'POST':
        title=request.POST.get('title')
        category_id = request.POST.get('category')
        description = request.POST.get('description')
        thumbnail = request.FILES.get('thumbnail')

        category=Category.objects.get(id=category_id)

        user=get_object_or_404(Instructor,teacher=request.user)

        Course.objects.create(instructor=user,title=title,category=category,description=description,thumbnail=thumbnail)
        messages.success(request,'New Course is added')
        return redirect("teacherapp:teacher-dash")

    return render(request,'add new course.html',{'cat':cat})



@login_required
def EditCourse(request,course_id):
    cat = Category.objects.all()
    course=get_object_or_404(Course,id=course_id)
    instructor=Instructor.objects.get(teacher=request.user)
    if request.method == 'POST':
        title=request.POST.get('title')
        category_id = request.POST.get('category')
        description = request.POST.get('description')
        thumbnail = request.FILES.get('thumbnail')

        category = Category.objects.get(id=category_id)

        course.title=title
        course.category=category
        course.description=description
        course.thumbnail=thumbnail
        course.instructor=instructor
        course.save()
        messages.success(request, 'Course details updated')
        return redirect("teacherapp:teacher-dash")

    return render(request,'edit course.html',{'course':course,'cat':cat})



@login_required
def DeleteCourse(request,course_id):
    course=get_object_or_404(Course,id=course_id)
    course.delete()
    messages.success(request,f"{course.title} is deleted")
    return redirect("teacherapp:teacher-dash")



@login_required
def AddContent(request):
    user = get_object_or_404(Instructor, teacher=request.user)
    course = Course.objects.filter(instructor=user)

    if request.method == 'POST':
        course_id=request.POST.get('course')
        file = request.FILES.get('file')
        type=request.POST.get('content_type')
        module = request.POST.get('module')

        course=Course.objects.get(id=course_id)


        Content.objects.create(course=course,file=file,content_type=type,module=module)
        messages.success(request,'New Materials is added')
        return redirect("teacherapp:teacher-dash")
    return render(request,'add content.html',{'content':Content.CONTENT_TYPE,'course':course})


@login_required
def CreateQuiz(request):
    user = get_object_or_404(Instructor, teacher=request.user)
    course = Course.objects.filter(instructor=user)


    if request.method == "POST":
        if request.method == "POST":
            module = request.POST.get("module")
            course_id = request.POST.get("course")
            duration = request.POST.get("duration_minutes", 5)
            allow_retry = "allow_retry" in request.POST

            course = get_object_or_404(Course, id=course_id)
            user = get_object_or_404(Instructor, teacher=request.user)

            quiz = Quiz.objects.create(
                course=course,
                teacher=user,
                module=module,
                duration_minutes=duration,
                allow_retry=allow_retry,
            )

            # Questions
            question_texts = request.POST.getlist("questions[]")
            for q_index, q_text in enumerate(question_texts):
                if not q_text.strip():
                    continue
                question = Question.objects.create(quiz=quiz, text=q_text)

                # Choices for this question
                choices_key = f"choices_{q_index}[]"
                correct_key = f"correct_choice_{q_index}"

                choices = request.POST.getlist(choices_key)
                correct_choice_index = request.POST.get(correct_key)

                for c_index, c_text in enumerate(choices):
                    is_correct = str(c_index) == correct_choice_index
                    Choice.objects.create(
                        question=question,
                        text=c_text,
                        is_correct=is_correct)

            messages.success(request, 'New Quiz is created')
            return redirect("teacherapp:teacher-dash")

    return render(request,'create quiz.html',{'course':course})








