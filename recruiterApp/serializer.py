from rest_framework import serializers
from .models import Job
from django.utils import timezone
from rest_framework.exceptions import ValidationError

class RecruiterSerializer(serializers.ModelSerializer):
    class Meta:
        model=Job
        fields=["id","title","description","company_name","salary","deadline","experience","location","owner","job_type"]
        read_only_fields=["owner"]

    def validate_deadline(self,value):
        print("Deadline validation is running")
        if value<timezone.localdate():
            raise ValidationError("Deadline cannot be a past date")
        return value
