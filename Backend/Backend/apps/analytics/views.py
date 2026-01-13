from rest_framework.decorators import api_view, permission_classes
from rest_framework.permissions import IsAuthenticated
from rest_framework.response import Response
from django.db.models import Sum, Count
from apps.customers.models import Customer
from apps.deposits.models import Deposit
from apps.loans.models import Loan
from apps.transactions.models import Transaction
from apps.branches.models import Branch
from .calculations import (
    calculate_total_deposits,
    calculate_total_loans,
    calculate_default_rate,
    group_customers_by_account_type,
    calculate_monthly_totals,
    group_customers_by_age,
    calculate_customer_growth,
)


@api_view(['GET'])
@permission_classes([IsAuthenticated])
def dashboard_summary(request):
    """Get dashboard summary KPIs"""
    customers = Customer.objects.all()
    deposits = Deposit.objects.all()
    loans = Loan.objects.all()
    
    total_customers = customers.count()
    total_deposits = float(calculate_total_deposits(deposits))
    total_loans = float(calculate_total_loans(loans))
    default_rate = calculate_default_rate(loans)
    
    return Response({
        'total_customers': total_customers,
        'total_deposits': total_deposits,
        'total_loans': total_loans,
        'default_rate': round(default_rate, 2)
    })


@api_view(['GET'])
@permission_classes([IsAuthenticated])
def deposits_vs_loans_chart(request):
    """Get deposits vs loans chart data by month"""
    deposits = Deposit.objects.all()
    loans = Loan.objects.all()
    
    # Process deposits by open date
    monthly_data = {}
    months = ['Jan', 'Feb', 'Mar', 'Apr', 'May', 'Jun', 'Jul', 'Aug', 'Sep', 'Oct', 'Nov', 'Dec']
    
    for month in months:
        monthly_data[month] = {'deposits': 0, 'loans': 0}
    
    for deposit in deposits:
        month_name = deposit.open_date.strftime('%b')
        if month_name in monthly_data:
            monthly_data[month_name]['deposits'] += float(deposit.balance)
    
    for loan in loans:
        month_name = loan.approval_date.strftime('%b')
        if month_name in monthly_data:
            monthly_data[month_name]['loans'] += float(loan.amount)
    
    return Response({
        'labels': months,
        'deposits': [monthly_data[month]['deposits'] for month in months],
        'loans': [monthly_data[month]['loans'] for month in months]
    })


@api_view(['GET'])
@permission_classes([IsAuthenticated])
def customer_types_chart(request):
    """Get customer types pie chart data"""
    customers = Customer.objects.all()
    account_types = group_customers_by_account_type(customers)
    
    return Response({
        'labels': list(account_types.keys()),
        'data': list(account_types.values())
    })


@api_view(['GET'])
@permission_classes([IsAuthenticated])
def monthly_transactions_chart(request):
    """Get monthly transactions chart data"""
    transactions = Transaction.objects.all()
    monthly_data = calculate_monthly_totals(transactions, 'date', 'amount')
    
    return Response({
        'labels': [item['month'] for item in monthly_data],
        'data': [item['total'] for item in monthly_data]
    })


@api_view(['GET'])
@permission_classes([IsAuthenticated])
def customer_growth(request):
    """Get customer growth over time"""
    customers = Customer.objects.all()
    growth_data = calculate_customer_growth(customers)
    
    return Response({
        'labels': [item['date'] for item in growth_data],
        'data': [item['count'] for item in growth_data]
    })


@api_view(['GET'])
@permission_classes([IsAuthenticated])
def age_distribution(request):
    """Get customer age distribution"""
    customers = Customer.objects.all()
    age_groups = group_customers_by_age(customers)
    
    return Response({
        'labels': list(age_groups.keys()),
        'data': list(age_groups.values())
    })


@api_view(['GET'])
@permission_classes([IsAuthenticated])
def location_distribution(request):
    """Get customer location distribution"""
    customers = Customer.objects.all()
    location_dist = {}
    
    for customer in customers:
        location_dist[customer.location] = location_dist.get(customer.location, 0) + 1
    
    return Response({
        'labels': list(location_dist.keys()),
        'data': list(location_dist.values())
    })
