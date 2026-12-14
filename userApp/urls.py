from django.urls import path
from userApp import views



urlpatterns=[
    path('register/',views.UserRegisterView.as_view()),
    path('profile/',views.ProfileCreateView.as_view())
]