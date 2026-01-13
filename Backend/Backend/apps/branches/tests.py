from django.test import TestCase
from .models import Branch


class BranchModelTest(TestCase):
    def setUp(self):
        self.branch = Branch.objects.create(
            id='TEST001',
            name='Test Branch',
            location='Test Location',
            opened_date='2020-01-01',
            status='Active'
        )

    def test_branch_creation(self):
        self.assertEqual(str(self.branch), 'Test Branch (TEST001)')
        self.assertEqual(self.branch.status, 'Active')

    def test_branch_str(self):
        self.assertEqual(str(self.branch), 'Test Branch (TEST001)')
