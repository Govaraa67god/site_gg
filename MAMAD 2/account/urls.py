from django.contrib import admin
from django.urls import path, include
from .views import *

urlpatterns = [
    path('login/' , login_view , name = "login"),
    path('logout/', logout_view, name='logout'),
    path('signup/', signup_view, name='signup'),
    path('password/', change_password_view, name='change_password')
]