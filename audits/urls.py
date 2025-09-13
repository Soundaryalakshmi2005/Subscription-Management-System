from django.urls import path
from .views import AuditLogListAdminView, MyAuditLogListView

urlpatterns = [
    path('all/', AuditLogListAdminView.as_view(), name='audit-all'),
    path('me/', MyAuditLogListView.as_view(), name='audit-me'),
]
