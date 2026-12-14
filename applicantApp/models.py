from django.db import models
from django.contrib.auth.models import User
from recruiterApp.models import Job

# Create your models here.

class Application(models.Model):
    owner=models.ForeignKey(User,on_delete=models.CASCADE)
    job=models.ForeignKey(Job,on_delete=models.CASCADE)
    resume=models.FileField(upload_to="resumes")
    applied_date=models.DateTimeField(auto_now_add=True)

    class Meta:
        unique_together=("owner","job")
    def __str__(self):
        return self.owner.username
