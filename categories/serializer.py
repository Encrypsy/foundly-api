from rest_framework import serializers
from .models import Categories
# from django.db import models

class CategorySerializer(serializers.ModelSerializer):
    class Meta:
        model = Categories
        fields = '__all__'