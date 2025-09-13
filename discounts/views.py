from rest_framework import generics, permissions, filters
from .models import Discount
from .serializers import DiscountSerializer
from users.permissions import IsAdmin, IsCustomer
from drf_spectacular.utils import extend_schema

# --- Admin: Manage Discounts ---
@extend_schema(tags=["Discounts"], description="List all discounts (admin only).")
class DiscountListView(generics.ListAPIView):
    queryset = Discount.objects.all()
    serializer_class = DiscountSerializer
    permission_classes = [IsAdmin]
    filter_backends = [filters.SearchFilter, filters.OrderingFilter]
    search_fields = ['name', 'description', 'discount_type']
    ordering_fields = ['value', 'start_date', 'end_date']
    ordering = ['-created_at']

@extend_schema(tags=["Discounts"], description="Create a new discount (admin only).")
class DiscountCreateView(generics.CreateAPIView):
    queryset = Discount.objects.all()
    serializer_class = DiscountSerializer
    permission_classes = [IsAdmin]

@extend_schema(tags=["Discounts"], description="Update discount details (admin only).")
class DiscountUpdateView(generics.UpdateAPIView):
    queryset = Discount.objects.all()
    serializer_class = DiscountSerializer
    permission_classes = [IsAdmin]
    lookup_field = 'pk'

@extend_schema(tags=["Discounts"], description="Delete a discount (admin only).")
class DiscountDeleteView(generics.DestroyAPIView):
    queryset = Discount.objects.all()
    serializer_class = DiscountSerializer
    permission_classes = [IsAdmin]
    lookup_field = 'pk'


# --- Customers: View Active Discounts ---
@extend_schema(tags=["Discounts"], description="List only active discounts (customer).")
class ActiveDiscountsView(generics.ListAPIView):
    serializer_class = DiscountSerializer
    permission_classes = [IsCustomer]

    def get_queryset(self):
        return Discount.objects.filter(is_active=True)
