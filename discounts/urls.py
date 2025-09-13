from django.urls import path
from .views import (
    DiscountListView, DiscountCreateView, DiscountUpdateView,
    DiscountDeleteView, ActiveDiscountsView
)

urlpatterns = [
    path('all/', DiscountListView.as_view(), name='discount-list'),
    path('create/', DiscountCreateView.as_view(), name='discount-create'),
    path('<int:pk>/update/', DiscountUpdateView.as_view(), name='discount-update'),
    path('<int:pk>/delete/', DiscountDeleteView.as_view(), name='discount-delete'),
    path('active/', ActiveDiscountsView.as_view(), name='active-discounts'),
]
