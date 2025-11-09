# Celery tasks for renewals and periodic checks
from celery import shared_task
from django.utils import timezone
from .models import Subscription
from datetime import timedelta

@shared_task
def check_and_renew_subscriptions():
    now = timezone.now()
    due = Subscription.objects.filter(end_date__lte=now, status='active')
    for sub in due:
        # For demo: mark cancelled and record metadata
        sub.status = 'cancelled'
        sub.metadata = {'auto_action':'marked_cancelled_by_task'}
        sub.save()

@shared_task
def cleanup_trial_subscriptions(days=7):
    cutoff = timezone.now() - timedelta(days=days)
    Subscription.objects.filter(status='trialing', start_date__lte=cutoff).delete()
