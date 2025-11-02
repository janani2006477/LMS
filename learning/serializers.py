from rest_framework import serializers
from .models import *   # Import all models from this app

class CourseSerializer(serializers.ModelSerializer):
    class Meta:
        model = Course
        fields = '__all__'
