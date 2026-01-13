from django.test import TestCase
from apps.branches.models import Branch
from apps.customers.models import Customer
from .models import Loan


class LoanModelTest(TestCase):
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

    def test_loan_creation(self):
        loan = Loan.objects.create(
            id='L999',
            customer=self.customer,
            loan_type='Personal',
            amount=5000,
            interest_rate=8.5,
            status='Active',
            approval_date='2020-01-01',
            defaulted=False
        )
        self.assertEqual(str(loan), 'Loan L999 - Test Customer')
        self.assertEqual(loan.amount, 5000)
