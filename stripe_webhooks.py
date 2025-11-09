# Minimal webhook view (Django) to process stripe events. This is intentionally simple.
from django.http import JsonResponse, HttpResponseBadRequest
from django.views.decorators.csrf import csrf_exempt
import json
from .models import Subscription

@csrf_exempt
def stripe_webhook_view(request):
    try:
        event = json.loads(request.body)
    except Exception:
        return HttpResponseBadRequest('invalid payload')
    # Example handling
    typ = event.get('type')
    data = event.get('data', {}).get('object', {})
    if typ == 'invoice.payment_failed':
        sub_id = data.get('subscription')
        # locate local subscription and mark past_due
        Subscription.objects.filter(stripe_subscription_id=sub_id).update(status='past_due')
    elif typ == 'customer.subscription.deleted':
        sub_id = data.get('id')
        Subscription.objects.filter(stripe_subscription_id=sub_id).update(status='cancelled')
    return JsonResponse({'status':'ok'})
