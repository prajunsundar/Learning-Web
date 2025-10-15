from django.shortcuts import render,redirect,get_object_or_404
from  .models import *
from adminapp.models import Notification,Category
from teacherapp.models import Instructor,Course,Quiz,Choice,Question
from django.contrib import messages
from django.views.decorators.csrf import csrf_exempt
from django.utils.decorators import method_decorator
import json
from userapp.models import UserProfile
from django.contrib.auth.decorators import login_required
from django.db.models import Count, Sum



@login_required
def StudentDash(request):
    courses=[]
    chat_partners=[]

    if hasattr(request.user,'student'):
        student=request.user.student
        courses=student.course.all()
        chat_partners = student.get_all_teachers()


    else:
        courses=[]


    notification=Notification.objects.filter(user=request.user).order_by('-created_at')


    course_progress = []
    for course in courses:

        videos = Content.objects.filter(course=course, content_type='video')
        total_videos = videos.count()
        if total_videos == 0:
            percentage = 0
        else:
            progress_list = ContentProgress.objects.filter(
                student=student,
                content__in=videos
            ).values_list('watched_percentage', flat=True)
            percentage = round(sum(progress_list) / total_videos, 2)

        course_progress.append({
            'course': course,
            'percentage': percentage,

        })


    context={ 'course_progress': course_progress,
              'notification':notification,
              'chat_partners':chat_partners,
              }

    return render(request,'student dash.html',context)


@login_required
def AllCourses(request):
    course=Course.objects.all()
    cat = Category.objects.all()
    teach = Instructor.objects.all()


    cat_filter=request.GET.get('category')
    teacher_filter = request.GET.get('instructor')
    course_filter = request.GET.get('popular')

    if cat_filter:
        course=Course.objects.filter(category_id=cat_filter)
    if teacher_filter:
        course = Course.objects.filter(instructor_id=teacher_filter)
    if course_filter:
        course=(Course.objects.annotate(num_students=Count("student", distinct=True))
        .order_by("-num_students")[:2])


    return render(request,'available course.html',{'course':course,'cat':cat,'teach':teach})




@login_required
def PorfileReset(request):
    user = get_object_or_404(UserProfile,id=request.user.id)
    course = Course.objects.all()
    if request.method == 'POST':
        first_name = request.POST.get('first_name')
        last_name = request.POST.get('last_name')
        username = request.POST.get('username')
        email = request.POST.get('email')
        image=request.FILES.get('profile_image')
        course_id = request.POST.get('course')

        user.first_name = first_name
        user.last_name = last_name
        user.email = email
        user.profile_image=image
        user.save()

        messages.success(request, ' details updated')
        return redirect('studentapp:student-dash')
    return render(request, 'profile reset.html', { 'user': user,})




@login_required
def SelectCourse(request,course_id):
    new_course=get_object_or_404(Course,id=course_id)
    student,created=Student.objects.get_or_create(student=request.user)


    if student.course.filter(id=new_course.id).exists():
        messages.warning(request, 'you have already selected the course')

    else:
        student.course.add(new_course)
        messages.success(request, f"{new_course.title} sccuessfully selected")

    return redirect('studentapp:student-dash')

@login_required
def Materials(request):
    student=get_object_or_404(Student,student=request.user)
    course=student.course.all()
    content=Content.objects.filter(course__in=course)

    return render(request,'material.html',{'content':content})



@csrf_exempt
@login_required
def update_progress(request, content_id):
    if request.method == "POST":
        data = json.loads(request.body)
        percentage = data.get("percentage", 0)

        student = get_object_or_404(Student,student=request.user)
        content = Content.objects.get(id=content_id)


        progress, created = ContentProgress.objects.get_or_create(
            student=student,
            content=content,
            defaults={"watched_percentage": percentage}
        )
        if not created:
            progress.watched_percentage = max(progress.watched_percentage, percentage)
            progress.save()

        return JsonResponse({"status": "success", "watched": progress.watched_percentage})





@login_required
def Quizz(request):
    student=get_object_or_404(Student,student=request.user)
    course=student.course.all()
    quizz=Quiz.objects.filter(course__in=course)

    context={
        'quiz':quizz,
    }
    return render(request,'quizz.html',context)




@login_required
def AttemptQuiz(request, quiz_id):
    try:
        student = Student.objects.get(student=request.user)
    except Student.DoesNotExist:
        return redirect('some_error_page')

    quiz = get_object_or_404(Quiz, id=quiz_id)
    questions = quiz.questions.all()
    total = quiz.questions.count()


    if request.method == 'POST':

        total_score = 0

        for question in questions:

            selected_choice_id = request.POST.get(f'question_{question.id}')

            if selected_choice_id:
                try:
                    selected_choice = Choice.objects.get(id=selected_choice_id)

                    if selected_choice.is_correct and selected_choice.question_id == question.id:
                        total_score += 1
                except Choice.DoesNotExist:
                    pass


        StudentAttempt.objects.update_or_create(
            student=student,
            quiz=quiz,
            defaults={'score':total_score}
        )



        messages.success(request, f"You scored {total_score} out of {total}")
        return redirect('studentapp:quiz-score')

    context = {
        "quiz": quiz,
        "questions": questions,

    }


    return render(request, "attempt quiz.html",context)


@login_required
def QuizScore(request):
    student=Student.objects.get(student=request.user)
    attempt=StudentAttempt.objects.filter(student=student)
    print(attempt)
    return render(request,'quiz score.html',{'student':attempt})


