from rest_framework import generics, status, filters
from rest_framework.response import Response
from .models import Subscription
from .serializers import SubscriptionSerializer
from users.permissions import IsAdmin, IsCustomer
from drf_spectacular.utils import extend_schema
from plans.models import Plan
from discounts.models import Discount
from audits.utils import create_audit_log   # ✅ NEW

# --- Customers: View their subscriptions ---
@extend_schema(tags=["Subscriptions"], description="View all subscriptions for the logged-in user.")
class MySubscriptionsView(generics.ListAPIView):
    serializer_class = SubscriptionSerializer
    permission_classes = [IsCustomer]

    def get_queryset(self):
        return Subscription.objects.filter(user=self.request.user)


# --- Customers: Subscribe to a plan ---
@extend_schema(tags=["Subscriptions"], description="Subscribe to a new plan (customer only).")
class SubscribeView(generics.CreateAPIView):
    serializer_class = SubscriptionSerializer
    permission_classes = [IsCustomer]

    def perform_create(self, serializer):
        plan = serializer.validated_data['plan']
        price = plan.price

        # Apply discount if available
        discount = Discount.objects.filter(plan=plan, is_active=True).first()
        if discount:
            price = discount.apply_discount(price)

        subscription = serializer.save(
            user=self.request.user,
            price=price,
            status="active"
        )
        subscription.renew()

        # ✅ Audit log
        create_audit_log(self.request.user, "subscription", f"Subscribed to {plan.name} at price {price}")


# --- Customers: Cancel subscription ---
@extend_schema(tags=["Subscriptions"], description="Cancel a subscription (customer only).")
class CancelSubscriptionView(generics.UpdateAPIView):
    queryset = Subscription.objects.all()
    serializer_class = SubscriptionSerializer
    permission_classes = [IsCustomer]
    lookup_field = 'pk'

    def update(self, request, *args, **kwargs):
        subscription = self.get_object()
        if subscription.user != request.user:
            return Response({"detail": "Not allowed."}, status=status.HTTP_403_FORBIDDEN)

        subscription.status = 'cancelled'
        subscription.save()

        # ✅ Audit log
        create_audit_log(request.user, "subscription", f"Cancelled subscription for {subscription.plan.name}")

        return Response({"detail": "Subscription cancelled."}, status=status.HTTP_200_OK)


# --- Customers: Change (upgrade/downgrade) subscription ---
@extend_schema(tags=["Subscriptions"], description="Upgrade or downgrade your subscription to a different plan.")
class ChangeSubscriptionView(generics.UpdateAPIView):
    queryset = Subscription.objects.all()
    serializer_class = SubscriptionSerializer
    permission_classes = [IsCustomer]
    lookup_field = 'pk'

    def update(self, request, *args, **kwargs):
        subscription = self.get_object()
        if subscription.user != request.user:
            return Response({"detail": "Not allowed."}, status=status.HTTP_403_FORBIDDEN)

        plan_id = request.data.get("plan_id")
        if not plan_id:
            return Response({"detail": "plan_id is required."}, status=status.HTTP_400_BAD_REQUEST)

        try:
            new_plan = Plan.objects.get(id=plan_id)
        except Plan.DoesNotExist:
            return Response({"detail": "Invalid plan_id."}, status=status.HTTP_400_BAD_REQUEST)

        price = new_plan.price
        # Apply discount if available
        discount = Discount.objects.filter(plan=new_plan, is_active=True).first()
        if discount:
            price = discount.apply_discount(price)

        subscription.plan = new_plan
        subscription.price = price
        subscription.status = "active"
        subscription.renew()
        subscription.save()

        # ✅ Audit log
        create_audit_log(request.user, "subscription", f"Changed subscription to {new_plan.name} at price {price}")

        return Response(
            {"detail": f"Subscription changed to {new_plan.name} ({new_plan.duration}), final price {price}"},
            status=status.HTTP_200_OK
        )


# --- Customers: Renew subscription ---
@extend_schema(tags=["Subscriptions"], description="Renew your subscription (extends end_date).")
class RenewSubscriptionView(generics.UpdateAPIView):
    queryset = Subscription.objects.all()
    serializer_class = SubscriptionSerializer
    permission_classes = [IsCustomer]
    lookup_field = 'pk'

    def update(self, request, *args, **kwargs):
        subscription = self.get_object()
        if subscription.user != request.user:
            return Response({"detail": "Not allowed."}, status=status.HTTP_403_FORBIDDEN)

        price = subscription.plan.price
        # Apply discount if available
        discount = Discount.objects.filter(plan=subscription.plan, is_active=True).first()
        if discount:
            price = discount.apply_discount(price)

        subscription.price = price
        subscription.renew()
        subscription.save()

        # ✅ Audit log
        create_audit_log(request.user, "subscription", f"Renewed subscription for {subscription.plan.name} at price {price}")

        return Response(
            {"detail": f"Subscription renewed until {subscription.end_date}, final price {price}"},
            status=status.HTTP_200_OK
        )


# --- Admin: View all subscriptions ---
@extend_schema(tags=["Subscriptions"], description="List all subscriptions (admin only).")
class AdminSubscriptionListView(generics.ListAPIView):
    queryset = Subscription.objects.all()
    serializer_class = SubscriptionSerializer
    permission_classes = [IsAdmin]

    filter_backends = [filters.SearchFilter, filters.OrderingFilter]
    search_fields = ['user__username', 'plan__name', 'status']
    ordering_fields = ['price', 'start_date', 'end_date']
    ordering = ['-start_date']
