
# Saleor Subscription Extension — Advanced Edition

This is an enhanced Django app that adds subscription/tier management plus:
- Stripe integration (example webhook handlers & billing helpers)
- Celery tasks for scheduled renewals & retries
- GraphQL schema (graphene-django) to match Saleor GraphQL style
- Dockerfile + docker-compose for local demo
- GitHub Actions CI workflow (runs tests)

## Quickstart (development)
1. Copy the `saleor_subscription` folder into your Django project.
2. Add `"saleor_subscription"`, `"rest_framework"`, `"graphene_django"` to `INSTALLED_APPS`.
3. Ensure Redis is available for Celery (or update settings).
4. Add Stripe secret keys to settings: `STRIPE_SECRET_KEY`, `STRIPE_WEBHOOK_SECRET`.
5. Include URLs: `path('subscriptions/', include('saleor_subscription.urls'))`
   and GraphQL: `path('graphql/', GraphQLView.as_view(graphiql=True))`
6. Run migrations and start the app.

## Features to extend
- Replace mock Stripe logic with `stripe` library calls and webhook signature verification
- Add real billing flows and invoices
- Deploy to AWS/GCP with Docker and managed Redis









Detailed Description - 

Saleor Subscription Extension is an advanced Django-based SaaS subscription management system built to integrate with any modern web app or e-commerce backend.
It provides APIs to handle user subscriptions, plan management, billing automation, and webhook handling for payment events.

The system uses:

Django + DRF for REST APIs

GraphQL (Graphene) for flexible frontend queries

Celery + Redis for asynchronous task handling (auto-renewals, cleanup jobs)

Stripe (mocked) for payment integration and webhook event processing

Docker & GitHub Actions CI for smooth deployment and automated testing

This project demonstrates strong understanding of backend architecture, async task scheduling, API design, and DevOps integration — all skills that are highly valued in real-world software engineering roles.
