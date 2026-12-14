from django.shortcuts import render
from rest_framework.generics import CreateAPIView,ListAPIView,RetrieveAPIView,UpdateAPIView,DestroyAPIView
from rest_framework.views import APIView
from .models import Job
from userApp.models import Profile
from .serializer import RecruiterSerializer
from rest_framework import authentication,permissions
from rest_framework.response import Response
from rest_framework.exceptions import ValidationError,PermissionDenied

# Create your views here.

class JobCreateListView(CreateAPIView,ListAPIView):
    authentication_classes=[authentication.TokenAuthentication]
    permission_classes=[permissions.IsAuthenticated]
    serializer_class=RecruiterSerializer

    def perform_create(self, serializer):
        profile=Profile.objects.get(owner=self.request.user)
        if profile.role=="recruiter":
            serializer.save(owner=self.request.user)
        else:
            raise ValidationError("only recruiters can post job")

    def get_queryset(self):
        return Job.objects.filter(owner=self.request.user)


class JobRetrieveUpdateDeleteView(RetrieveAPIView,UpdateAPIView,DestroyAPIView):
    authentication_classes=[authentication.TokenAuthentication]
    permission_classes=[permissions.IsAuthenticated]
    serializer_class=RecruiterSerializer
    lookup_url_kwarg="id"
    def get_queryset(self):
        profile=Profile.objects.get(owner=self.request.user)
        if profile.role=="recruiter":
            return Job.objects.filter(owner=self.request.user)
        else:
            raise PermissionDenied("unauthorised access for recruiter")

    def destroy(self, request, *args, **kwargs):
        job=self.get_object()
        # print(job)
        job.delete()
        return Response({"msg":"Job deleted successfully"})
    



        

















































    # def post(self,request,*args,**kwargs):
    #     user=request.user
    #     if user.user_profile.role=="recruiter":
    #         serializer=RecruiterSerializer(data=request.data)
    #         if serializer.is_valid():
    #             serializer.save(owner=request.user)
    #             return Response({"msg":"Job created successfully","job_details":serializer.data})
    #     else:
    #         return Response({"msg":"Only recruiter can add job posting"},status=status.HTTP_401_UNAUTHORIZED)
            



