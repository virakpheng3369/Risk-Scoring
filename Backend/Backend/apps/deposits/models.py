from django.db import models
from apps.customers.models import Customer
from apps.branches.models import Branch


class Deposit(models.Model):
    """Deposit account model"""
    DEPOSIT_TYPE_CHOICES = [
        ('Savings', 'Savings'),
        ('Checking', 'Checking'),
        ('Fixed', 'Fixed'),
    ]

    id = models.CharField(max_length=10, primary_key=True)
    customer = models.ForeignKey(Customer, on_delete=models.CASCADE, related_name='deposits')
    deposit_type = models.CharField(max_length=20, choices=DEPOSIT_TYPE_CHOICES)
    balance = models.DecimalField(max_digits=15, decimal_places=2)
    interest_earned = models.DecimalField(max_digits=15, decimal_places=2, default=0)
    open_date = models.DateField()
    branch = models.ForeignKey(Branch, on_delete=models.SET_NULL, null=True, related_name='deposits')
    created_at = models.DateTimeField(auto_now_add=True)
    updated_at = models.DateTimeField(auto_now=True)

    class Meta:
        ordering = ['-open_date']

    def __str__(self):
        return f"Deposit {self.id} - {self.customer.name}"
