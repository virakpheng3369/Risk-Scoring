from django.urls import path
from .views import (
    dashboard_summary,
    deposits_vs_loans_chart,
    customer_types_chart,
    monthly_transactions_chart,
    customer_growth,
    age_distribution,
    location_distribution,
)

urlpatterns = [
    path('dashboard/summary/', dashboard_summary, name='dashboard-summary'),
    path('dashboard/charts/deposits-vs-loans/', deposits_vs_loans_chart, name='deposits-vs-loans'),
    path('dashboard/charts/customer-types/', customer_types_chart, name='customer-types'),
    path('dashboard/charts/monthly-transactions/', monthly_transactions_chart, name='monthly-transactions'),
    path('customer-growth/', customer_growth, name='customer-growth'),
    path('age-distribution/', age_distribution, name='age-distribution'),
    path('location-distribution/', location_distribution, name='location-distribution'),
]

