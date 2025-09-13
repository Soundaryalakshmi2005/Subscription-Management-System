from rest_framework import serializers
from .models import Subscription
from plans.models import Plan
from plans.serializers import PlanSerializer
from discounts.models import Discount

class SubscriptionSerializer(serializers.ModelSerializer):
    plan = PlanSerializer(read_only=True)
    plan_id = serializers.PrimaryKeyRelatedField(
        queryset=Plan.objects.all(),
        source='plan',
        write_only=True
    )
    discount_applied = serializers.SerializerMethodField()

    class Meta:
        model = Subscription
        fields = [
            'id',
            'user',
            'plan',
            'plan_id',
            'price',
            'status',
            'start_date',
            'end_date',
            'discount_applied'
        ]
        read_only_fields = ['id', 'user', 'price', 'status', 'start_date', 'end_date', 'discount_applied']

    def get_discount_applied(self, obj):
        """Return discount details if a discount was applied"""
        discount = Discount.objects.filter(plan=obj.plan, is_active=True).first()
        if discount and discount.is_valid():
            return {
                "name": discount.name,
                "type": discount.discount_type,
                "value": str(discount.value)
            }
        return None
