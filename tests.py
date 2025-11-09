from django.test import TestCase
from django.contrib.auth import get_user_model
from .models import SubscriptionPlan, Subscription

User = get_user_model()

class SubscriptionModelsTest(TestCase):
    def setUp(self):
        self.user = User.objects.create_user(username='testuser', password='pass')
        self.plan = SubscriptionPlan.objects.create(name='Pro', slug='pro', price='9.99')

    def test_create_subscription(self):
        sub = Subscription.objects.create(user=self.user, plan=self.plan, status='active')
        self.assertIn('Pro', str(sub))
