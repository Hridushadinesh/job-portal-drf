from django.shortcuts import render
from rest_framework.generics import CreateAPIView
from userApp.serializers import UserRegisterSerializer,ProfileModelSerializer
from django.contrib.auth.models import User
from rest_framework import authentication,permissions
from .models import Profile
from rest_framework.exceptions import ValidationError
# Create your views here.


class UserRegisterView(CreateAPIView):
    serializer_class=UserRegisterSerializer
    def perform_create(self, serializer):
        return User.objects.create_user(**serializer.validated_data)


class ProfileCreateView(CreateAPIView):
    serializer_class=ProfileModelSerializer
    authentication_classes=[authentication.TokenAuthentication]
    permission_classes=[permissions.IsAuthenticated]

    def perform_create(self, serializer):
        # print(serializer)
        if Profile.objects.filter(owner=self.request.user).exists():
            raise ValidationError("User with this profile already exists")
        serializer.save(owner=self.request.user)
