from django.urls import path
from .views import (
    PlanListView, PlanCreateView, PlanUpdateView, PlanDeleteView
)

urlpatterns = [
    path('', PlanListView.as_view(), name='plan-list'),
    path('create/', PlanCreateView.as_view(), name='plan-create'),
    path('<int:pk>/update/', PlanUpdateView.as_view(), name='plan-update'),
    path('<int:pk>/delete/', PlanDeleteView.as_view(), name='plan-delete'),
]
