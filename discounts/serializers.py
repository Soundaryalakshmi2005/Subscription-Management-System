from rest_framework import serializers
from .models import Discount

class DiscountSerializer(serializers.ModelSerializer):
    class Meta:
        model = Discount
        fields = [
            'id', 'name', 'description', 'discount_type', 'value',
            'plan', 'is_active', 'start_date', 'end_date', 'created_at'
        ]
        read_only_fields = ['id', 'created_at']
