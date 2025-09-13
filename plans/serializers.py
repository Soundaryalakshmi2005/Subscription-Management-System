from rest_framework import serializers
from .models import Plan

class PlanSerializer(serializers.ModelSerializer):
    class Meta:
        model = Plan
        fields = [
            'id',
            'name',
            'description',
            'price',
            'quota',
            'duration',
            'is_active',   # included in API
            'created_at',
            'updated_at'
        ]
