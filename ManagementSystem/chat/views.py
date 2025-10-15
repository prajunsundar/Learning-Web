from django.shortcuts import render,redirect,get_object_or_404
from adminapp.models import Notification
from teacherapp.models import Instructor,Course,Quiz,Choice,Question
from studentapp.models import Student,StudentAttempt,ContentProgress
from userapp.models import UserProfile
from .models import *
from django.http import JsonResponse
from django.db.models import Q
from django.contrib.auth.decorators import login_required




@login_required
def chat_room(request, partner_id):

    user =get_object_or_404(UserProfile,id=request.user.id)

    partner = get_object_or_404(UserProfile, id=partner_id)
    print(user,partner)

    common_courses = Course.objects.none()

    if hasattr(user, "student"):

        try:

            instructor = Instructor.objects.get(teacher=partner)
            common_courses = Course.objects.filter(
                student__student=user,
                instructor__teacher=partner
            )
        except Instructor.DoesNotExist:
            pass

    elif hasattr(user, "instructor"):

        try:

            student = Student.objects.get(student=partner)
            common_courses = Course.objects.filter(
                instructor__teacher=user,
                student__student=partner
            )
        except Student.DoesNotExist:
            pass


    if not common_courses.exists():
        if hasattr(user, "student"):
            return redirect('studentapp:student-dash')
        elif hasattr(user, "instructor"):
            return redirect('teacherapp:teacher-dash')

        return redirect('some-default-dash')

    course = common_courses.first()

    messages = ChatMessage.objects.filter(
        Q(sender=user, receiver=partner) | Q(sender=partner, receiver=user),
        course=course
    ).order_by('timestamp')

    if request.method == "POST":
        msg = request.POST.get("message")
        if msg and course:
            ChatMessage.objects.create(sender=user, receiver=partner, course=course, message=msg)
        return redirect("chat:chat_room", partner_id=partner.id)

    context = {
        "partner": partner,
        "messages": messages,
        "course": course,
    }

    return render(request, "chat_room.html", context)


@login_required
def fetch_messages(request, partner_id):

    user = request.user
    partner = get_object_or_404(UserProfile, id=partner_id)

    messages = ChatMessage.objects.filter(
        sender__in=[user, partner],
        receiver__in=[user, partner]
    ).order_by("timestamp")

    data = [
        {
            "id":m.id,
            "sender": m.sender.username,
            "sender_id":m.sender.id,
            "message": m.message,
            "time": m.timestamp.strftime("%H:%M"),
        }
        for m in messages
    ]
    return JsonResponse(data, safe=False)
