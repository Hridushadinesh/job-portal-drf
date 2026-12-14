from django.db import models
from django.contrib.auth.models import User
# Create your models here.

class Job(models.Model):
    JOB_CHOICES=(
        ("full-time","full-time"),
        ("part-time","part-time"),
        ("remote","remote"),
        ("internship","internship")
    )
    title=models.CharField(max_length=50)
    description=models.TextField()
    company_name=models.CharField(max_length=30)
    salary=models.DecimalField(max_digits=10,decimal_places=2)
    deadline=models.DateField()
    added_date=models.DateTimeField(auto_now_add=True)
    experience=models.CharField(max_length=30)
    location=models.CharField(max_length=30)
    owner=models.ForeignKey(User,on_delete=models.CASCADE)
    job_type=models.CharField(max_length=40,choices=JOB_CHOICES)


    def __str__(self):
        return self.title