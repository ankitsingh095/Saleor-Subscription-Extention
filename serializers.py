from rest_framework import serializers
from .models import SubscriptionPlan, Subscription

class SubscriptionPlanSerializer(serializers.ModelSerializer):
    class Meta:
        model = SubscriptionPlan
        fields = '__all__'

class SubscriptionSerializer(serializers.ModelSerializer):
    plan = SubscriptionPlanSerializer(read_only=True)
    plan_id = serializers.PrimaryKeyRelatedField(queryset=SubscriptionPlan.objects.all(), source='plan', write_only=True)
    class Meta:
        model = Subscription
        fields = ['id','user','plan','plan_id','status','start_date','end_date','stripe_subscription_id','metadata','created_at','updated_at']
        read_only_fields = ['created_at','updated_at']
