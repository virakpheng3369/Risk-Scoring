from rest_framework import viewsets, filters
from rest_framework.decorators import action
from rest_framework.response import Response
from django_filters.rest_framework import DjangoFilterBackend
from .models import Customer, RiskScore
from .serializers import CustomerSerializer, CustomerListSerializer, RiskScoreSerializer
from apps.loans.models import Loan
from apps.deposits.models import Deposit
from apps.transactions.models import Transaction


class CustomerViewSet(viewsets.ModelViewSet):
    """ViewSet for Customer model"""
    queryset = Customer.objects.all()
    filter_backends = [DjangoFilterBackend, filters.SearchFilter, filters.OrderingFilter]
    filterset_fields = ['status', 'account_type', 'branch', 'location', 'credit_history', 'employment_status']
    search_fields = ['name', 'id', 'location']
    ordering_fields = ['name', 'join_date', 'age', 'income']
    ordering = ['name']

    def get_serializer_class(self):
        if self.action == 'list':
            return CustomerListSerializer
        return CustomerSerializer

    @action(detail=True, methods=['get'])
    def stats(self, request, pk=None):
        """Get detailed statistics for a customer"""
        customer = self.get_object()
        loans = Loan.objects.filter(customer=customer)
        deposits = Deposit.objects.filter(customer=customer)
        transactions = Transaction.objects.filter(customer=customer)
        
        # Calculate statistics
        total_loans = loans.count()
        total_loan_amount = sum(loan.amount for loan in loans)
        active_loans = loans.filter(status='Active').count()
        defaulted_loans = loans.filter(defaulted=True).count()
        
        total_deposits = deposits.count()
        total_deposit_balance = sum(deposit.balance for deposit in deposits)
        total_interest_earned = sum(deposit.interest_earned for deposit in deposits)
        
        total_transactions = transactions.count()
        total_transaction_amount = sum(t.amount for t in transactions)
        
        # Get risk score if exists
        risk_score = None
        try:
            risk_score_obj = customer.risk_score
            risk_score = {
                'score': risk_score_obj.risk_score,
                'level': risk_score_obj.risk_level,
                'factors': risk_score_obj.factors
            }
        except:
            pass
        
        return Response({
            'customer': {
                'id': customer.id,
                'name': customer.name,
                'status': customer.status
            },
            'loans': {
                'total': total_loans,
                'active': active_loans,
                'defaulted': defaulted_loans,
                'total_amount': float(total_loan_amount)
            },
            'deposits': {
                'total': total_deposits,
                'total_balance': float(total_deposit_balance),
                'total_interest_earned': float(total_interest_earned)
            },
            'transactions': {
                'total': total_transactions,
                'total_amount': float(total_transaction_amount)
            },
            'risk_score': risk_score
        })


class RiskScoreViewSet(viewsets.ModelViewSet):
    """ViewSet for RiskScore model"""
    queryset = RiskScore.objects.all()
    serializer_class = RiskScoreSerializer
    filter_backends = [DjangoFilterBackend, filters.SearchFilter, filters.OrderingFilter]
    filterset_fields = ['risk_level']
    search_fields = ['customer__name', 'customer__id']
    ordering_fields = ['risk_score', 'last_updated']
    ordering = ['-risk_score']
