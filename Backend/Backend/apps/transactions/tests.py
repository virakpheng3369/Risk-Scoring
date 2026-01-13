from django.test import TestCase
from apps.branches.models import Branch
from apps.customers.models import Customer
from .models import Transaction


class TransactionModelTest(TestCase):
    def setUp(self):
        self.branch = Branch.objects.create(
            id='TEST001',
            name='Test Branch',
            location='Test Location',
            opened_date='2020-01-01',
            status='Active'
        )
        self.customer = Customer.objects.create(
            id='C999',
            name='Test Customer',
            age=30,
            income=50000,
            location='Test Location',
            branch=self.branch,
            account_type='Savings',
            join_date='2020-01-01',
            status='Active',
            credit_history='Good',
            late_payments=0,
            employment_status='Employed'
        )

    def test_transaction_creation(self):
        transaction = Transaction.objects.create(
            id='T999',
            customer=self.customer,
            type='Deposit',
            amount=1000,
            date='2020-01-01',
            branch=self.branch,
            status='Completed'
        )
        self.assertEqual(str(transaction), 'Transaction T999 - Deposit - Test Customer')
        self.assertEqual(transaction.amount, 1000)
