from rest_framework import viewsets, filters
from django_filters.rest_framework import DjangoFilterBackend
from .models import Loan
from .serializers import LoanSerializer


class LoanViewSet(viewsets.ModelViewSet):
    """ViewSet for Loan model"""
    queryset = Loan.objects.all()
    serializer_class = LoanSerializer
    filter_backends = [DjangoFilterBackend, filters.SearchFilter, filters.OrderingFilter]
    filterset_fields = ['loan_type', 'status', 'customer', 'defaulted']
    search_fields = ['customer__name', 'id']
    ordering_fields = ['approval_date', 'amount', 'due_date']
    ordering = ['-approval_date']
