from django.db import models
from django.contrib.auth.models import User
# Create your models here.
class Profile(models.Model):
    STATUS_CHOICES=(
        ("recruiter","recruiter"),
        ("applicant","applicant")
    )
    owner=models.OneToOneField(User,on_delete=models.CASCADE,related_name="user_profile")
    profile_pic=models.ImageField(upload_to="profile_pic",null=True,blank=True)
    phone=models.CharField(max_length=20)
    role=models.CharField(max_length=20,choices=STATUS_CHOICES)

    def __str__(self):
        return self.owner.username