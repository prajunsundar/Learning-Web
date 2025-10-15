from django.urls import path
from .views import *
app_name='userapp'

urlpatterns=[
    path('register/', Registration, name='register'),
    path('login/', LoginUser, name='login'),
    path('logout/', Logout, name='logout'),



]