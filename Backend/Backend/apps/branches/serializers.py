from rest_framework import serializers
from .models import Branch


class BranchSerializer(serializers.ModelSerializer):
    """Serializer for Branch model"""
    total_customers = serializers.SerializerMethodField()
    total_loans = serializers.SerializerMethodField()
    total_deposits = serializers.SerializerMethodField()
    revenue = serializers.SerializerMethodField()

    class Meta:
        model = Branch
        fields = '__all__'
        read_only_fields = ('created_at', 'updated_at')

    def get_total_customers(self, obj):
        return obj.customers.count()

    def get_total_loans(self, obj):
        # Count loans from customers in this branch
        from apps.customers.models import Customer
        customers = Customer.objects.filter(branch=obj)
        from apps.loans.models import Loan
        return Loan.objects.filter(customer__in=customers).count()

    def get_total_deposits(self, obj):
        return sum(deposit.balance for deposit in obj.deposits.all())

    def get_revenue(self, obj):
        # Calculate revenue from loans and transactions
        from apps.customers.models import Customer
        customers = Customer.objects.filter(branch=obj)
        from apps.loans.models import Loan
        loans = Loan.objects.filter(customer__in=customers)
        # Simple revenue calculation: sum of loan amounts * interest rate
        revenue = sum(loan.amount * (loan.interest_rate / 100) for loan in loans)
        return float(revenue)

