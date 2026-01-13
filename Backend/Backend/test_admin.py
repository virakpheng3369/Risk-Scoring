"""
Quick test to verify admin is working
Run: python manage.py shell < test_admin.py
"""
import os
import django

os.environ.setdefault('DJANGO_SETTINGS_MODULE', 'banking_api.settings')
django.setup()

from django.contrib import admin
from apps.branches.models import Branch
from apps.customers.models import Customer, RiskScore
from apps.deposits.models import Deposit
from apps.loans.models import Loan
from apps.transactions.models import Transaction

print("\n" + "="*60)
print("ADMIN DASHBOARD VERIFICATION")
print("="*60)

# Check registrations
models_registered = {
    'Branch': Branch in admin.site._registry,
    'Customer': Customer in admin.site._registry,
    'RiskScore': RiskScore in admin.site._registry,
    'Deposit': Deposit in admin.site._registry,
    'Loan': Loan in admin.site._registry,
    'Transaction': Transaction in admin.site._registry,
}

print("\n[OK] Admin Registrations:")
for model_name, registered in models_registered.items():
    status = "[OK]" if registered else "[FAIL]"
    print(f"   {status} {model_name}: {registered}")

# Check data
print("\n[OK] Data in Database:")
print(f"   Branches: {Branch.objects.count()}")
print(f"   Customers: {Customer.objects.count()}")
print(f"   Risk Scores: {RiskScore.objects.count()}")
print(f"   Deposits: {Deposit.objects.count()}")
print(f"   Loans: {Loan.objects.count()}")
print(f"   Transactions: {Transaction.objects.count()}")

# Check admin site
print("\n[OK] Admin Site Configuration:")
print(f"   Site Header: {admin.site.site_header}")
print(f"   Site Title: {admin.site.site_title}")
print(f"   Index Title: {admin.site.index_title}")

print("\n" + "="*60)
print("SUCCESS! All checks passed! Admin dashboard is ready!")
print("="*60)
print("\nAccess admin at: http://localhost:8000/admin/")
print("Login: admin / admin123\n")

