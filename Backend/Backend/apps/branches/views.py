from rest_framework import viewsets, filters
from rest_framework.decorators import action
from rest_framework.response import Response
from django_filters.rest_framework import DjangoFilterBackend
from .models import Branch
from .serializers import BranchSerializer
from apps.customers.models import Customer
from apps.loans.models import Loan
from apps.deposits.models import Deposit
from apps.transactions.models import Transaction


class BranchViewSet(viewsets.ModelViewSet):
    """ViewSet for Branch model"""
    queryset = Branch.objects.all()
    serializer_class = BranchSerializer
    filter_backends = [DjangoFilterBackend, filters.SearchFilter, filters.OrderingFilter]
    filterset_fields = ['status', 'location']
    search_fields = ['name', 'location', 'id']
    ordering_fields = ['name', 'opened_date', 'created_at']
    ordering = ['name']

    @action(detail=True, methods=['get'])
    def stats(self, request, pk=None):
        """Get detailed statistics for a branch"""
        branch = self.get_object()
        customers = Customer.objects.filter(branch=branch)
        loans = Loan.objects.filter(customer__in=customers)
        deposits = Deposit.objects.filter(branch=branch)
        transactions = Transaction.objects.filter(branch=branch)
        
        # Calculate statistics
        total_customers = customers.count()
        active_customers = customers.filter(status='Active').count()
        total_loans = loans.count()
        total_loan_amount = sum(loan.amount for loan in loans)
        total_deposits = sum(deposit.balance for deposit in deposits)
        total_transactions = transactions.count()
        total_transaction_amount = sum(t.amount for t in transactions)
        
        # Calculate revenue (simplified)
        revenue = sum(loan.amount * (loan.interest_rate / 100) for loan in loans)
        
        return Response({
            'branch': {
                'id': branch.id,
                'name': branch.name,
                'location': branch.location
            },
            'customers': {
                'total': total_customers,
                'active': active_customers,
                'inactive': total_customers - active_customers
            },
            'loans': {
                'total': total_loans,
                'total_amount': float(total_loan_amount),
                'defaulted': loans.filter(defaulted=True).count()
            },
            'deposits': {
                'total': deposits.count(),
                'total_amount': float(total_deposits)
            },
            'transactions': {
                'total': total_transactions,
                'total_amount': float(total_transaction_amount)
            },
            'revenue': float(revenue)
        })
