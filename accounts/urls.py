from django.urls import path
from .views import *
urlpatterns=[
    path('register', register , name='register'),
    path('login', user_login , name='login'),
    path('user_logout', user_logout , name='user_logout'),
    path('change-pass', change_password , name='change-pass'),

]