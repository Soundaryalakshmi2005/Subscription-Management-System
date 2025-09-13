from django.urls import path
from .views import PlanRecommendationView

urlpatterns = [
    path('recommend/', PlanRecommendationView.as_view(), name='plan-recommendation'),
]
