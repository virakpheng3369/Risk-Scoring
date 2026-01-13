from django.test import TestCase
from apps.branches.models import Branch
from .models import Customer, RiskScore


class CustomerModelTest(TestCase):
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

    def test_customer_creation(self):
        self.assertEqual(str(self.customer), 'Test Customer (C999)')
        self.assertEqual(self.customer.branch, self.branch)

    def test_risk_score_creation(self):
        risk_score = RiskScore.objects.create(
            customer=self.customer,
            risk_score=25,
            risk_level='Low',
            factors=['Good credit history']
        )
        self.assertEqual(risk_score.risk_score, 25)
        self.assertEqual(risk_score.risk_level, 'Low')
