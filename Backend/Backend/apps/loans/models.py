from django.db import models
from apps.customers.models import Customer


class Loan(models.Model):
    """Loan model"""
    LOAN_TYPE_CHOICES = [
        ('Personal', 'Personal'),
        ('Business', 'Business'),
    ]
    
    STATUS_CHOICES = [
        ('Paid', 'Paid'),
        ('Late', 'Late'),
        ('Default', 'Default'),
        ('Active', 'Active'),
    ]

    id = models.CharField(max_length=10, primary_key=True)
    customer = models.ForeignKey(Customer, on_delete=models.CASCADE, related_name='loans')
    loan_type = models.CharField(max_length=20, choices=LOAN_TYPE_CHOICES)
    amount = models.DecimalField(max_digits=15, decimal_places=2)
    interest_rate = models.DecimalField(max_digits=5, decimal_places=2)
    status = models.CharField(max_length=20, choices=STATUS_CHOICES, default='Active')
    approval_date = models.DateField()
    due_date = models.DateField(null=True, blank=True)
    paid_date = models.DateField(null=True, blank=True)
    defaulted = models.BooleanField(default=False)
    days_late = models.IntegerField(null=True, blank=True)
    created_at = models.DateTimeField(auto_now_add=True)
    updated_at = models.DateTimeField(auto_now=True)

    class Meta:
        ordering = ['-approval_date']

    def __str__(self):
        return f"Loan {self.id} - {self.customer.name}"
