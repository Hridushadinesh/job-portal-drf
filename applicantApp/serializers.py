from rest_framework import serializers
from applicantApp.models import Application

class ApplicantSerializer(serializers.ModelSerializer):
    class Meta:
        model=Application
        fields="__all__"
        read_only_fields=["owner","applied_date"]