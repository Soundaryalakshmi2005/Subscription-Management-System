from rest_framework import generics, permissions, mixins, filters
from .models import Plan
from .serializers import PlanSerializer
from users.permissions import IsAdmin
from drf_spectacular.utils import extend_schema

# --- Customers & Admins: View plans with search & filter ---
@extend_schema(
    tags=["Plans"],
    description="List all available plans (customers see only active plans, admins see all)."
)
class PlanListView(generics.ListAPIView):
    serializer_class = PlanSerializer
    permission_classes = [permissions.IsAuthenticated]

    filter_backends = [filters.SearchFilter, filters.OrderingFilter]
    search_fields = ['name', 'description', 'duration']
    ordering_fields = ['price', 'quota', 'created_at']
    ordering = ['price']

    def get_queryset(self):
        queryset = Plan.objects.all()
        user = self.request.user
        # Customers only see active plans
        if not user.is_staff and getattr(user, "role", "customer") != "admin":
            queryset = queryset.filter(is_active=True)
        return queryset


# --- Admin: Create new plan ---
@extend_schema(
    tags=["Plans"],
    description="Create a new plan (admin only)."
)
class PlanCreateView(generics.CreateAPIView):
    queryset = Plan.objects.all()
    serializer_class = PlanSerializer
    permission_classes = [IsAdmin]


# --- Admin: Update existing plan ---
@extend_schema(
    tags=["Plans"],
    description="Update an existing plan (admin only)."
)
class PlanUpdateView(mixins.UpdateModelMixin,
                     generics.GenericAPIView):
    queryset = Plan.objects.all()
    serializer_class = PlanSerializer
    permission_classes = [IsAdmin]
    lookup_field = 'pk'

    def put(self, request, *args, **kwargs):
        return self.update(request, *args, **kwargs)

    def patch(self, request, *args, **kwargs):
        return self.partial_update(request, *args, **kwargs)


# --- Admin: Delete a plan ---
@extend_schema(
    tags=["Plans"],
    description="Delete a plan (admin only)."
)
class PlanDeleteView(generics.DestroyAPIView):
    queryset = Plan.objects.all()
    serializer_class = PlanSerializer
    permission_classes = [IsAdmin]
    lookup_field = 'pk'
