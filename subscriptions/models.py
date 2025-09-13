from django.db import models
from django.conf import settings
from plans.models import Plan
from datetime import timedelta
from django.utils.timezone import now

class Subscription(models.Model):
    STATUS_CHOICES = (
        ('active', 'Active'),
        ('cancelled', 'Cancelled'),
        ('expired', 'Expired'),
    )

    user = models.ForeignKey(settings.AUTH_USER_MODEL, on_delete=models.CASCADE, related_name='subscriptions')
    plan = models.ForeignKey(Plan, on_delete=models.CASCADE, related_name='subscriptions')
    price = models.DecimalField(max_digits=8, decimal_places=2, help_text="Final price paid at subscription time")
    status = models.CharField(max_length=20, choices=STATUS_CHOICES, default='active')
    start_date = models.DateTimeField(auto_now_add=True)
    end_date = models.DateTimeField(null=True, blank=True)

    def __str__(self):
        return f"{self.user.username} - {self.plan.name} ({self.status})"

    def renew(self):
        """Extend subscription end_date based on plan duration"""
        if self.plan.duration == 'daily':
            self.end_date = now() + timedelta(days=1)
        elif self.plan.duration == 'monthly':
            self.end_date = now() + timedelta(days=30)
        elif self.plan.duration == 'yearly':
            self.end_date = now() + timedelta(days=365)
        self.status = 'active'
        self.save()
