from rest_framework import viewsets, filters
from django_filters.rest_framework import DjangoFilterBackend
from .models import Deposit
from .serializers import DepositSerializer


class DepositViewSet(viewsets.ModelViewSet):
    """ViewSet for Deposit model"""
    queryset = Deposit.objects.all()
    serializer_class = DepositSerializer
    filter_backends = [DjangoFilterBackend, filters.SearchFilter, filters.OrderingFilter]
    filterset_fields = ['deposit_type', 'customer', 'branch']
    search_fields = ['customer__name', 'id']
    ordering_fields = ['open_date', 'balance']
    ordering = ['-open_date']
