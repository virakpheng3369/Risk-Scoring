from rest_framework import serializers
from .models import Loan


class LoanSerializer(serializers.ModelSerializer):
    """Serializer for Loan model"""
    customer_name = serializers.CharField(source='customer.name', read_only=True)

    class Meta:
        model = Loan
        fields = '__all__'
        read_only_fields = ('created_at', 'updated_at')

