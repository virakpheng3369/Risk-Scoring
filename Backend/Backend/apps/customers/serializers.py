from rest_framework import serializers
from .models import Customer, RiskScore


class RiskScoreSerializer(serializers.ModelSerializer):
    """Serializer for RiskScore model"""
    customer_name = serializers.CharField(source='customer.name', read_only=True)

    class Meta:
        model = RiskScore
        fields = '__all__'
        read_only_fields = ('created_at', 'last_updated')


class CustomerSerializer(serializers.ModelSerializer):
    """Serializer for Customer model"""
    branch_name = serializers.CharField(source='branch.name', read_only=True)
    risk_score = RiskScoreSerializer(source='risk_score', read_only=True)

    class Meta:
        model = Customer
        fields = '__all__'
        read_only_fields = ('created_at', 'updated_at')


class CustomerListSerializer(serializers.ModelSerializer):
    """Lightweight serializer for customer lists"""
    branch_name = serializers.CharField(source='branch.name', read_only=True)
    risk_level = serializers.CharField(source='risk_score.risk_level', read_only=True)

    class Meta:
        model = Customer
        fields = ['id', 'name', 'age', 'income', 'location', 'branch', 'branch_name',
                  'account_type', 'join_date', 'status', 'credit_history', 
                  'late_payments', 'employment_status', 'risk_level']

