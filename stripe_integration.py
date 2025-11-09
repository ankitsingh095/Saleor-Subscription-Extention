# Mocked Stripe integration helpers (replace with real stripe library usage)
from django.conf import settings
import uuid

def create_stripe_subscription(subscription):
    # In real usage, use stripe.Subscription.create(...)
    # Here we return a fake id for demonstration / testing
    return f"sub_{uuid.uuid4().hex[:12]}"

def cancel_stripe_subscription(stripe_subscription_id):
    # Call stripe.Subscription.delete(...)
    return True
