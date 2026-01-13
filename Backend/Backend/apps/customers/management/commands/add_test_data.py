import random
from datetime import datetime, timedelta
from django.core.management.base import BaseCommand
from django.contrib.auth.models import User
from apps.branches.models import Branch
from apps.customers.models import Customer, RiskScore
from apps.deposits.models import Deposit
from apps.loans.models import Loan
from apps.transactions.models import Transaction


class Command(BaseCommand):
    help = 'Add 5 test rows for each model'

    def handle(self, *args, **options):
        self.stdout.write(self.style.SUCCESS('Adding 5 test rows for each model...'))
        
        # Get existing branches
        existing_branches = list(Branch.objects.all())
        
        # 1. Add 5 Branches (if they don't exist)
        self.stdout.write('Adding 5 branches...')
        branch_ids = ['BR001', 'BR002', 'BR003', 'BR004', 'BR005']
        branch_names = [
            'Test Branch 1',
            'Test Branch 2',
            'Test Branch 3',
            'Test Branch 4',
            'Test Branch 5'
        ]
        branch_locations = [
            'Test City 1',
            'Test City 2',
            'Test City 3',
            'Test City 4',
            'Test City 5'
        ]
        
        new_branches = []
        for i in range(5):
            # Check if branch with this ID already exists
            if not Branch.objects.filter(id=branch_ids[i]).exists():
                branch = Branch.objects.create(
                    id=branch_ids[i],
                    name=branch_names[i],
                    location=branch_locations[i],
                    opened_date=datetime.now().date() - timedelta(days=random.randint(100, 1000)),
                    status='Active'
                )
                new_branches.append(branch)
                self.stdout.write(f'  Created branch: {branch.name}')
            else:
                branch = Branch.objects.get(id=branch_ids[i])
                new_branches.append(branch)
                self.stdout.write(f'  Using existing branch: {branch.name}')
        
        # Use existing branches if we need more
        all_branches = existing_branches + new_branches
        branches_to_use = all_branches[:5] if len(all_branches) >= 5 else all_branches
        
        # 2. Add 5 Customers
        self.stdout.write('Adding 5 customers...')
        customer_ids = ['C100', 'C101', 'C102', 'C103', 'C104']
        customer_names = [
            'Test Customer 1',
            'Test Customer 2',
            'Test Customer 3',
            'Test Customer 4',
            'Test Customer 5'
        ]
        account_types = ['Savings', 'Checking', 'Business']
        credit_histories = ['Excellent', 'Good', 'Fair', 'Poor']
        employment_statuses = ['Employed', 'Self-Employed', 'Business Owner', 'Unemployed']
        
        new_customers = []
        for i in range(5):
            # Check if customer with this ID already exists
            if not Customer.objects.filter(id=customer_ids[i]).exists():
                customer = Customer.objects.create(
                    id=customer_ids[i],
                    name=customer_names[i],
                    age=random.randint(25, 60),
                    income=random.randint(30000, 150000),
                    location=branch_locations[i % len(branch_locations)],
                    branch=branches_to_use[i % len(branches_to_use)],
                    account_type=random.choice(account_types),
                    join_date=datetime.now().date() - timedelta(days=random.randint(30, 500)),
                    status='Active',
                    credit_history=random.choice(credit_histories),
                    late_payments=random.randint(0, 5),
                    employment_status=random.choice(employment_statuses)
                )
                new_customers.append(customer)
                self.stdout.write(f'  Created customer: {customer.name}')
            else:
                customer = Customer.objects.get(id=customer_ids[i])
                new_customers.append(customer)
                self.stdout.write(f'  Using existing customer: {customer.name}')
        
        customers_to_use = new_customers
        
        # 3. Add 5 Risk Scores
        self.stdout.write('Adding 5 risk scores...')
        risk_levels = ['Low', 'Medium', 'High']
        
        for i, customer in enumerate(customers_to_use[:5]):
            if not RiskScore.objects.filter(customer=customer).exists():
                risk_score_value = random.randint(10, 90)
                if risk_score_value < 40:
                    risk_level = 'Low'
                elif risk_score_value < 70:
                    risk_level = 'Medium'
                else:
                    risk_level = 'High'
                
                factors = [
                    f"{customer.credit_history} credit history",
                    f"{customer.late_payments} late payment(s)",
                    customer.employment_status
                ]
                
                RiskScore.objects.create(
                    customer=customer,
                    risk_score=risk_score_value,
                    risk_level=risk_level,
                    factors=factors
                )
                self.stdout.write(f'  Created risk score for: {customer.name}')
            else:
                self.stdout.write(f'  Risk score already exists for: {customer.name}')
        
        # 4. Add 5 Deposits
        self.stdout.write('Adding 5 deposits...')
        deposit_ids = ['D100', 'D101', 'D102', 'D103', 'D104']
        deposit_types = ['Savings', 'Checking', 'Fixed']
        
        for i, customer in enumerate(customers_to_use[:5]):
            if not Deposit.objects.filter(id=deposit_ids[i]).exists():
                deposit = Deposit.objects.create(
                    id=deposit_ids[i],
                    customer=customer,
                    deposit_type=random.choice(deposit_types),
                    balance=random.randint(1000, 100000),
                    interest_earned=random.randint(50, 5000),
                    open_date=datetime.now().date() - timedelta(days=random.randint(30, 365)),
                    branch=customer.branch
                )
                self.stdout.write(f'  Created deposit: {deposit.id} for {customer.name}')
            else:
                self.stdout.write(f'  Deposit {deposit_ids[i]} already exists')
        
        # 5. Add 5 Loans
        self.stdout.write('Adding 5 loans...')
        loan_ids = ['L100', 'L101', 'L102', 'L103', 'L104']
        loan_types = ['Personal', 'Business']
        loan_statuses = ['Paid', 'Active', 'Late']
        
        for i, customer in enumerate(customers_to_use[:5]):
            if not Loan.objects.filter(id=loan_ids[i]).exists():
                approval_date = datetime.now().date() - timedelta(days=random.randint(30, 365))
                due_date = approval_date + timedelta(days=365)
                
                loan = Loan.objects.create(
                    id=loan_ids[i],
                    customer=customer,
                    loan_type=random.choice(loan_types),
                    amount=random.randint(5000, 50000),
                    interest_rate=round(random.uniform(5.0, 12.0), 2),
                    status=random.choice(loan_statuses),
                    approval_date=approval_date,
                    due_date=due_date,
                    defaulted=False,
                    days_late=None if random.choice([True, False]) else random.randint(1, 30)
                )
                self.stdout.write(f'  Created loan: {loan.id} for {customer.name}')
            else:
                self.stdout.write(f'  Loan {loan_ids[i]} already exists')
        
        # 6. Add 5 Transactions
        self.stdout.write('Adding 5 transactions...')
        transaction_ids = ['T100', 'T101', 'T102', 'T103', 'T104']
        transaction_types = ['Deposit', 'Withdrawal', 'Transfer', 'Loan Payment']
        
        for i, customer in enumerate(customers_to_use[:5]):
            if not Transaction.objects.filter(id=transaction_ids[i]).exists():
                transaction = Transaction.objects.create(
                    id=transaction_ids[i],
                    customer=customer,
                    type=random.choice(transaction_types),
                    amount=random.randint(100, 10000),
                    date=datetime.now().date() - timedelta(days=random.randint(1, 30)),
                    branch=customer.branch,
                    status='Completed'
                )
                self.stdout.write(f'  Created transaction: {transaction.id} for {customer.name}')
            else:
                self.stdout.write(f'  Transaction {transaction_ids[i]} already exists')
        
        self.stdout.write(self.style.SUCCESS('\nSuccessfully added 5 test rows for each model!'))
        
        # Summary
        self.stdout.write('\nCurrent Data Counts:')
        self.stdout.write(f'   Branches: {Branch.objects.count()}')
        self.stdout.write(f'   Customers: {Customer.objects.count()}')
        self.stdout.write(f'   Risk Scores: {RiskScore.objects.count()}')
        self.stdout.write(f'   Deposits: {Deposit.objects.count()}')
        self.stdout.write(f'   Loans: {Loan.objects.count()}')
        self.stdout.write(f'   Transactions: {Transaction.objects.count()}')

