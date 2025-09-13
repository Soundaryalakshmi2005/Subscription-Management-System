from django.urls import path
from .views import (
    MySubscriptionsView, SubscribeView, CancelSubscriptionView,
    ChangeSubscriptionView, RenewSubscriptionView, AdminSubscriptionListView
)

urlpatterns = [
    path('my/', MySubscriptionsView.as_view(), name='my-subscriptions'),
    path('subscribe/', SubscribeView.as_view(), name='subscribe'),
    path('<int:pk>/cancel/', CancelSubscriptionView.as_view(), name='cancel-subscription'),
    path('<int:pk>/change/', ChangeSubscriptionView.as_view(), name='change-subscription'),
    path('<int:pk>/renew/', RenewSubscriptionView.as_view(), name='renew-subscription'),
    path('all/', AdminSubscriptionListView.as_view(), name='all-subscriptions'),
]
