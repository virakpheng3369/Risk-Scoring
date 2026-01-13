# Quick Start Guide - Backend

## ✅ Everything is Ready!

### 1. Verify Setup

```bash
cd Backend\Backend
.\venv\Scripts\python.exe manage.py check
```

### 2. Run Migrations (if needed)

```bash
.\venv\Scripts\python.exe manage.py makemigrations
.\venv\Scripts\python.exe manage.py migrate
```

### 3. Load Sample Data

```bash
.\venv\Scripts\python.exe manage.py load_sample_data
```

This creates:
- Admin user (username: `admin`, password: `admin123`)
- Sample branches, customers, deposits, loans, transactions
- Risk scores for all customers

### 4. Start Server

```bash
.\venv\Scripts\python.exe manage.py runserver
```

### 5. Access Admin Dashboard

1. Open browser: `http://localhost:8000/admin/`
2. Login with:
   - **Username**: `admin`
   - **Password**: `admin123`

### 6. View Tables in Admin

You'll see these sections in the admin sidebar:

#### **BRANCHES**
- **Branches** - View all bank branches
  - Color-coded status badges
  - Customer counts
  - Total deposits display

#### **CUSTOMERS**
- **Customers** - View all customers
  - Formatted income
  - Account type badges
  - Credit history badges
  - Risk level display
  - Inline risk score editing
  
- **Risk Scores** - View risk assessments
  - Risk level badges
  - Formatted factors list

#### **DEPOSITS**
- **Deposits** - View all deposit accounts
  - Formatted balances
  - Interest earned display
  - Deposit type badges

#### **LOANS**
- **Loans** - View all loans
  - Formatted amounts
  - Status badges
  - Days remaining (color-coded)
  - Default status badges

#### **TRANSACTIONS**
- **Transactions** - View all transactions
  - Transaction type badges
  - Color-coded amounts
  - Status badges

---

## 🎨 Admin Features

### List View Features:
- ✅ Color-coded badges for status, types, levels
- ✅ Formatted currency displays
- ✅ Clickable links to related records
- ✅ Advanced filtering
- ✅ Search functionality
- ✅ Date hierarchy
- ✅ Pagination (25-50 items per page)

### Detail View Features:
- ✅ Organized fieldsets
- ✅ Collapsible sections
- ✅ Inline editing (Risk scores with customers)
- ✅ Computed fields
- ✅ Read-only timestamps

---

## 📊 Verify Data

Run this to check your data:

```bash
.\venv\Scripts\python.exe manage.py shell
```

Then paste:
```python
from apps.branches.models import Branch
from apps.customers.models import Customer
from apps.deposits.models import Deposit
from apps.loans.models import Loan
from apps.transactions.models import Transaction

print(f"Branches: {Branch.objects.count()}")
print(f"Customers: {Customer.objects.count()}")
print(f"Deposits: {Deposit.objects.count()}")
print(f"Loans: {Loan.objects.count()}")
print(f"Transactions: {Transaction.objects.count()}")
```

---

## 🔧 Troubleshooting

### No tables showing in admin?
1. Make sure migrations are applied: `python manage.py migrate`
2. Make sure data is loaded: `python manage.py load_sample_data`
3. Check admin registrations are correct

### Can't login?
- Default credentials: `admin` / `admin123`
- Or create new user: `python manage.py createsuperuser`

### Tables empty?
- Run: `python manage.py load_sample_data`
- This loads data from `Frontend/src/data/*.json` files

---

## ✅ All Set!

Your Django admin dashboard is ready with:
- ✅ All models registered
- ✅ Beautiful UI with badges and formatting
- ✅ Sample data loaded
- ✅ All tables visible and functional

**Start the server and explore the admin dashboard!** 🚀

