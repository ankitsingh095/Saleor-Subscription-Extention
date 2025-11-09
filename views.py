from rest_framework import viewsets, permissions, status
from rest_framework.response import Response
from .models import SubscriptionPlan, Subscription
from .serializers import SubscriptionPlanSerializer, SubscriptionSerializer
from .stripe_integration import create_stripe_subscription

class SubscriptionPlanViewSet(viewsets.ReadOnlyModelViewSet):
    queryset = SubscriptionPlan.objects.filter(active=True)
    serializer_class = SubscriptionPlanSerializer
    permission_classes = [permissions.IsAuthenticatedOrReadOnly]

class SubscriptionViewSet(viewsets.ModelViewSet):
    queryset = Subscription.objects.select_related('plan','user').all()
    serializer_class = SubscriptionSerializer
    permission_classes = [permissions.IsAuthenticated]

    def get_queryset(self):
        user = self.request.user
        if user.is_staff:
            return self.queryset
        return self.queryset.filter(user=user)

    def perform_create(self, serializer):
        # create local subscription and then create a stripe subscription (mocked)
        instance = serializer.save(user=self.request.user)
        stripe_id = create_stripe_subscription(instance)
        instance.stripe_subscription_id = stripe_id
        instance.status = 'active'
        instance.save()
