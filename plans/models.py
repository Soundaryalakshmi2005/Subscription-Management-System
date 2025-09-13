from django.db import models

class Plan(models.Model):
    DURATION_CHOICES = (
        ('daily', 'Daily'),
        ('monthly', 'Monthly'),
        ('yearly', 'Yearly'),
    )

    name = models.CharField(max_length=100, unique=True)
    description = models.TextField(blank=True)
    price = models.DecimalField(max_digits=8, decimal_places=2)
    quota = models.IntegerField(help_text="Data quota in GB")
    duration = models.CharField(max_length=20, choices=DURATION_CHOICES, default='monthly')
    is_active = models.BooleanField(default=True)  # NEW FIELD
    created_at = models.DateTimeField(auto_now_add=True)
    updated_at = models.DateTimeField(auto_now=True)

    def __str__(self):
        status = "Active" if self.is_active else "Inactive"
        return f"{self.name} ({self.duration}) - {self.price} INR [{status}]"
