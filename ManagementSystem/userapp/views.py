from django.contrib import messages
from django.contrib.auth import authenticate, login, logout
from django.contrib.auth.models import User
from django.shortcuts import render, redirect,get_object_or_404
from .models import UserProfile
from teacherapp.models import Instructor
from django.contrib.auth.decorators import login_required



def Registration(request):
    if request.method == 'POST':
        first=request.POST['first_name']
        last=request.POST['last_name']
        name=request.POST['username']
        email = request.POST['email']
        type = request.POST['user_type']
        image=request.FILES['profile_image']
        pwd1 = request.POST['password1']
        pwd2 = request.POST['password2']

        if type == 'Instructor':
            qualification=request.POST['qualification']



        if pwd1 == pwd2:
            if UserProfile.objects.filter(email=email).exists():
                messages.warning(request,'Email Already Exists')
                return redirect('adminapp:index')

            if UserProfile.objects.filter(username=name).exists():
                messages.warning(request,'Username Already Exists')
                return redirect('adminapp:index')

            if type == 'Instructor':
                user=UserProfile.objects.create_user(first_name=first,last_name=last,username=name, email=email, user_type=type,profile_image=image, password=pwd1)
                Instructor.objects.create(teacher=user,qualification=qualification)

                messages.success(request, 'User created successfully')
                return redirect('userapp:login')

            elif type =='Student':
                user = UserProfile.objects.create_user(first_name=first, last_name=last, username=name, email=email,
                                                       user_type=type,profile_image=image, password=pwd1)

                messages.success(request, 'User created successfully')
                return redirect('userapp:login')

        else:
            messages.warning(request,'Password Is Not matching')
            return redirect('adminapp:index')

    return render('adminapp:index')




def LoginUser(request):
    if request.method == 'POST':
        user = request.POST.get('username')
        pwd = request.POST.get('password')

        user=authenticate(username=user,password=pwd)
        if user is not None:
            login(request, user)
            if user.is_superuser:
                messages.info(request, 'admin logged in ')
                return redirect('adminapp:admin-dash')

            elif user.is_instructor():
                fullname=user.get_full_name()
                messages.info(request,f"{fullname} logged in")
                return redirect('teacherapp:teacher-dash')

            elif user.is_student():
                fullname = user.get_full_name()
                messages.info(request, f"{fullname} logged in")
                return redirect('studentapp:student-dash')
        else:
            messages.error(request, 'Something Went Wrong')
            return redirect('adminapp:index')
    return redirect('adminapp:index')


def Logout(request):
    logout(request)
    messages.success(request,'successfully logged out')
    return redirect('adminapp:index')

