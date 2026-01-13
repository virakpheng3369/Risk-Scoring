from django.test import TestCase
from apps.branches.models import Branch
from apps.customers.models import Customer
from .models import Deposit


class DepositModelTest(TestCase):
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

    def test_deposit_creation(self):
        deposit = Deposit.objects.create(
            id='D999',
            customer=self.customer,
            deposit_type='Savings',
            balance=10000,
            interest_earned=100,
            open_date='2020-01-01',
            branch=self.branch
        )
        self.assertEqual(str(deposit), 'Deposit D999 - Test Customer')
        self.assertEqual(deposit.balance, 10000)
