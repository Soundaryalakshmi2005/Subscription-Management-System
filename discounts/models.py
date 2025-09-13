from django.db import models
from plans.models import Plan
from django.utils.timezone import now

class Discount(models.Model):
    DISCOUNT_TYPE_CHOICES = (
        ('percentage', 'Percentage'),
        ('fixed', 'Fixed Amount'),
    )

    name = models.CharField(max_length=100)
    description = models.TextField(blank=True)
    discount_type = models.CharField(max_length=20, choices=DISCOUNT_TYPE_CHOICES)
    value = models.DecimalField(max_digits=5, decimal_places=2, help_text="Percentage (e.g., 10) or fixed amount (e.g., 100)")
    plan = models.ForeignKey(Plan, on_delete=models.CASCADE, related_name="discounts", null=True, blank=True)
    is_active = models.BooleanField(default=True)
    start_date = models.DateTimeField(null=True, blank=True)
    end_date = models.DateTimeField(null=True, blank=True)
    created_at = models.DateTimeField(auto_now_add=True)

    def __str__(self):
        return f"{self.name} - {self.discount_type} {self.value} ({'Active' if self.is_active else 'Inactive'})"

    def is_valid(self):
        """Check if discount is currently active and within date range"""
        if not self.is_active:
            return False
        if self.start_date and now() < self.start_date:
            return False
        if self.end_date and now() > self.end_date:
            return False
        return True

    def apply_discount(self, price):
        """Apply discount logic to given price"""
        if not self.is_valid():
            return price
        if self.discount_type == "percentage":
            return max(price - (price * (self.value / 100)), 0)
        elif self.discount_type == "fixed":
            return max(price - self.value, 0)
        return price
