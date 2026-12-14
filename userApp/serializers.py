from rest_framework import serializers
from django.contrib.auth.models import User
from userApp.models import Profile
from rest_framework.exceptions import ValidationError
# from django.contrib.auth.password_validation import validate_password


class UserRegisterSerializer(serializers.ModelSerializer):
    class Meta:
        model=User
        fields=["id","username","password","email"]
        read_only_fields=["id"]
    def validate_email(self,value):
        if User.objects.filter(email=value).exists():
            raise ValidationError("Email already exists")
        return value
    # def validate_password(self, value):
    #     validate_password(value)
    #     return value


class ProfileModelSerializer(serializers.ModelSerializer):
    class Meta:
        model=Profile
        fields=["owner","profile_pic","phone","role"]
        read_only_fields=["owner"]

