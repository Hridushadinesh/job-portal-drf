from django.shortcuts import render
from rest_framework.generics import ListAPIView,RetrieveAPIView,CreateAPIView
from .serializers import ApplicantSerializer
from rest_framework import authentication,permissions
from .models import Application
from django.utils import timezone
from recruiterApp.models import Job
from recruiterApp.serializer import RecruiterSerializer
from rest_framework.views import APIView
from userApp.models import Profile
from rest_framework.exceptions import ValidationError
from rest_framework.response import Response
from django.utils import timezone

# Create your views here.

class JobListView(ListAPIView):
    serializer_class=RecruiterSerializer
    authentication_classes=[authentication.TokenAuthentication]
    permission_classes=[permissions.IsAuthenticated]
    def get_queryset(self):
        print(self.request.user)
        return Job.objects.all()

class JobDetailView(RetrieveAPIView):
    serializer_class=RecruiterSerializer
    authentication_classes=[authentication.TokenAuthentication]
    permission_classes=[permissions.IsAuthenticated]
    lookup_url_kwarg="id"
    queryset=Job.objects.all()
    

class ApplyJobView(CreateAPIView):
    authentication_classes=[authentication.TokenAuthentication]
    permission_classes=[permissions.IsAuthenticated]
    serializer_class=ApplicantSerializer
    def perform_create(self, serializer):
        profile=Profile.objects.get(owner=self.request.user)
        if profile.role=="applicant":
            job = serializer.validated_data["job"]
            if Application.objects.filter(owner=self.request.user,job=job).exists():
                raise ValidationError("You have already applied for this job")
            if job.deadline< timezone.localdate():
                raise ValidationError("The application deadline has expired")
            serializer.save(owner=self.request.user)
            
        else:
            raise ValidationError("only applicants can apply for a job")



class AppliedJobListView(ListAPIView):
    authentication_classes=[authentication.TokenAuthentication]
    permission_classes=[permissions.IsAuthenticated]
    serializer_class=ApplicantSerializer
    def get_queryset(self):
        profile=Profile.objects.get(owner=self.request.user)
        if profile.role=="applicant":
            return Application.objects.filter(owner=self.request.user)
        else:
            raise ValidationError("Only applicants can view applied jobs")



class JobFilterView(APIView):
    authentication_classes=[authentication.TokenAuthentication]
    permission_classes=[permissions.IsAuthenticated]

    def get(self,request,*args,**kwargs):
        params=request.query_params
        queryset=Job.objects.filter(deadline__gte=timezone.localdate())
        
        if "title" in params:
            title=params.get("title")
            queryset=queryset.filter(title__icontains=title)

        if "location" in params:
            location=params.get("location")
            queryset=queryset.filter(location__icontains=location)

        if "salary" in params:
            salary=params.get("salary")
            queryset = queryset.filter(salary__gte=salary)

        if "experience" in params:
                experience = params.get("experience")
                queryset = queryset.filter(experience__icontains=experience)

        if "job_type" in params:
                job_type = params.get("job_type")
                queryset = queryset.filter(job_type=job_type)

        serializer=RecruiterSerializer(queryset,many=True)
        return Response(serializer.data)
        



        
        
        








    



