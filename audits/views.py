from rest_framework import generics, permissions, filters
from .models import AuditLog
from .serializers import AuditLogSerializer
from users.permissions import IsAdmin, IsCustomer
from drf_spectacular.utils import extend_schema

# --- Admin: See all logs ---
@extend_schema(tags=["Audit"], description="Admin can see all audit logs.")
class AuditLogListAdminView(generics.ListAPIView):
    queryset = AuditLog.objects.all().order_by('-timestamp')
    serializer_class = AuditLogSerializer
    permission_classes = [IsAdmin]
    filter_backends = [filters.SearchFilter, filters.OrderingFilter]
    search_fields = ['user__username', 'action', 'description']
    ordering_fields = ['timestamp']
    ordering = ['-timestamp']

# --- Customer: See only their logs ---
@extend_schema(tags=["Audit"], description="Customer can see only their own audit logs.")
class MyAuditLogListView(generics.ListAPIView):
    serializer_class = AuditLogSerializer
    permission_classes = [IsCustomer]

    def get_queryset(self):
        return AuditLog.objects.filter(user=self.request.user).order_by('-timestamp')
