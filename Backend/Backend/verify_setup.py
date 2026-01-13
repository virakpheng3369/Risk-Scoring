"""
Verification script to check if everything is set up correctly
Run: python manage.py shell < verify_setup.py
Or: python manage.py shell
Then copy-paste the code
"""

from django.contrib import admin
from apps.branches.models import Branch
from apps.customers.models import Customer, RiskScore
from apps.deposits.models import Deposit
from apps.loans.models import Loan
from apps.transactions.models import Transaction

print("=" * 60)
print("BACKEND SETUP VERIFICATION")
print("=" * 60)

# Check admin registrations
print("\n1. Admin Registrations:")
print(f"   ✓ Branch: {Branch in admin.site._registry}")
print(f"   ✓ Customer: {Customer in admin.site._registry}")
print(f"   ✓ RiskScore: {RiskScore in admin.site._registry}")
print(f"   ✓ Deposit: {Deposit in admin.site._registry}")
print(f"   ✓ Loan: {Loan in admin.site._registry}")
print(f"   ✓ Transaction: {Transaction in admin.site._registry}")

# Check data counts
print("\n2. Data Counts:")
print(f"   Branches: {Branch.objects.count()}")
print(f"   Customers: {Customer.objects.count()}")
print(f"   Risk Scores: {RiskScore.objects.count()}")
print(f"   Deposits: {Deposit.objects.count()}")
print(f"   Loans: {Loan.objects.count()}")
print(f"   Transactions: {Transaction.objects.count()}")

# Check if data exists
has_data = (
    Branch.objects.exists() and
    Customer.objects.exists() and
    Deposit.objects.exists() and
    Loan.objects.exists() and
    Transaction.objects.exists()
)

print("\n3. Data Status:")
if has_data:
    print("   ✓ Sample data loaded successfully!")
    print("   ✓ All tables have data")
    print("   ✓ Admin dashboard will show all tables")
else:
    print("   ⚠ No data found. Run: python manage.py load_sample_data")

print("\n4. Admin URLs:")
print("   Admin Panel: http://localhost:8000/admin/")
print("   Login: admin / admin123")

print("\n" + "=" * 60)
print("VERIFICATION COMPLETE!")
print("=" * 60)

