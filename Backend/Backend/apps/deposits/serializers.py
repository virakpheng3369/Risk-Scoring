from rest_framework import serializers
from .models import Deposit


class DepositSerializer(serializers.ModelSerializer):
    """Serializer for Deposit model"""
    customer_name = serializers.CharField(source='customer.name', read_only=True)
    branch_name = serializers.CharField(source='branch.name', read_only=True)

    class Meta:
        model = Deposit
        fields = '__all__'
        read_only_fields = ('created_at', 'updated_at')

