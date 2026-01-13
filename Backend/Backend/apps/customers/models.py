from django.db import models
from apps.branches.models import Branch


class Customer(models.Model):
    """Customer model"""
    ACCOUNT_TYPE_CHOICES = [
        ('Savings', 'Savings'),
        ('Checking', 'Checking'),
        ('Business', 'Business'),
    ]
    
    STATUS_CHOICES = [
        ('Active', 'Active'),
        ('Inactive', 'Inactive'),
    ]
    
    CREDIT_HISTORY_CHOICES = [
        ('Excellent', 'Excellent'),
        ('Good', 'Good'),
        ('Fair', 'Fair'),
        ('Poor', 'Poor'),
    ]
    
    EMPLOYMENT_STATUS_CHOICES = [
        ('Employed', 'Employed'),
        ('Self-Employed', 'Self-Employed'),
        ('Business Owner', 'Business Owner'),
        ('Unemployed', 'Unemployed'),
    ]

    id = models.CharField(max_length=10, primary_key=True)
    name = models.CharField(max_length=200)
    age = models.IntegerField()
    income = models.DecimalField(max_digits=12, decimal_places=2)
    location = models.CharField(max_length=200)
    branch = models.ForeignKey(Branch, on_delete=models.SET_NULL, null=True, related_name='customers')
    account_type = models.CharField(max_length=20, choices=ACCOUNT_TYPE_CHOICES)
    join_date = models.DateField()
    status = models.CharField(max_length=20, choices=STATUS_CHOICES, default='Active')
    credit_history = models.CharField(max_length=20, choices=CREDIT_HISTORY_CHOICES)
    late_payments = models.IntegerField(default=0)
    employment_status = models.CharField(max_length=20, choices=EMPLOYMENT_STATUS_CHOICES)
    created_at = models.DateTimeField(auto_now_add=True)
    updated_at = models.DateTimeField(auto_now=True)

    class Meta:
        ordering = ['name']

    def __str__(self):
        return f"{self.name} ({self.id})"


class RiskScore(models.Model):
    """Risk score model for customers"""
    RISK_LEVEL_CHOICES = [
        ('Low', 'Low'),
        ('Medium', 'Medium'),
        ('High', 'High'),
    ]

    customer = models.OneToOneField(Customer, on_delete=models.CASCADE, related_name='risk_score', primary_key=True)
    risk_score = models.IntegerField(default=0)  # 0-100
    risk_level = models.CharField(max_length=20, choices=RISK_LEVEL_CHOICES)
    factors = models.JSONField(default=list)  # List of risk factors
    last_updated = models.DateTimeField(auto_now=True)
    created_at = models.DateTimeField(auto_now_add=True)

    class Meta:
        ordering = ['-risk_score']

    def __str__(self):
        return f"Risk Score: {self.risk_score} ({self.risk_level}) for {self.customer.name}"
