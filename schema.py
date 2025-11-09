import graphene
from graphene_django import DjangoObjectType
from .models import SubscriptionPlan, Subscription

class SubscriptionPlanType(DjangoObjectType):
    class Meta:
        model = SubscriptionPlan
        fields = '__all__'

class SubscriptionType(DjangoObjectType):
    class Meta:
        model = Subscription
        fields = '__all__'

class Query(graphene.ObjectType):
    plans = graphene.List(SubscriptionPlanType)
    my_subscriptions = graphene.List(SubscriptionType)

    def resolve_plans(root, info):
        return SubscriptionPlan.objects.filter(active=True)

    def resolve_my_subscriptions(root, info):
        user = info.context.user
        if user.is_anonymous:
            return Subscription.objects.none()
        return Subscription.objects.filter(user=user)

class CreateSubscription(graphene.Mutation):
    subscription = graphene.Field(SubscriptionType)
    class Arguments:
        plan_id = graphene.ID(required=True)
    def mutate(self, info, plan_id):
        user = info.context.user
        plan = SubscriptionPlan.objects.get(pk=plan_id)
        sub = Subscription.objects.create(user=user, plan=plan, status='active')
        return CreateSubscription(subscription=sub)

class Mutation(graphene.ObjectType):
    create_subscription = CreateSubscription.Field()

schema = graphene.Schema(query=Query, mutation=Mutation)
