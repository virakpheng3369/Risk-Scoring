import json
import os
from django.core.management.base import BaseCommand
from django.contrib.auth.models import User
from apps.branches.models import Branch
from apps.customers.models import Customer, RiskScore
from apps.deposits.models import Deposit
from apps.loans.models import Loan
from apps.transactions.models import Transaction


class Command(BaseCommand):
    help = 'Load sample data from JSON files'

    def handle(self, *args, **options):
        # Get the path to the Frontend data directory
        base_dir = os.path.dirname(os.path.dirname(os.path.dirname(os.path.dirname(os.path.dirname(__file__)))))
        frontend_data_dir = os.path.join(base_dir, '..', 'Frontend', 'src', 'data')
        
        self.stdout.write(self.style.SUCCESS('Loading sample data...'))
        
        # Create a default admin user if it doesn't exist
        if not User.objects.filter(username='admin').exists():
            User.objects.create_superuser('admin', 'admin@example.com', 'admin123')
            self.stdout.write(self.style.SUCCESS('Created admin user (username: admin, password: admin123)'))
        
        # Load Branches
        self.stdout.write('Loading branches...')
        branches_file = os.path.join(frontend_data_dir, 'branches.json')
        if os.path.exists(branches_file):
            with open(branches_file, 'r', encoding='utf-8') as f:
                branches_data = json.load(f)
                for branch_data in branches_data:
                    Branch.objects.update_or_create(
                        id=branch_data['id'],
                        defaults={
                            'name': branch_data['name'],
                            'location': branch_data['location'],
                            'opened_date': branch_data['openedDate'],
                            'status': branch_data['status']
                        }
                    )
            self.stdout.write(self.style.SUCCESS(f'Loaded {len(branches_data)} branches'))
        
        # Load Customers
        self.stdout.write('Loading customers...')
        customers_file = os.path.join(frontend_data_dir, 'customers.json')
        if os.path.exists(customers_file):
            with open(customers_file, 'r', encoding='utf-8') as f:
                customers_data = json.load(f)
                for customer_data in customers_data:
                    branch = Branch.objects.get(id=customer_data['branch']) if Branch.objects.filter(id=customer_data['branch']).exists() else None
                    Customer.objects.update_or_create(
                        id=customer_data['id'],
                        defaults={
                            'name': customer_data['name'],
                            'age': customer_data['age'],
                            'income': customer_data['income'],
                            'location': customer_data['location'],
                            'branch': branch,
                            'account_type': customer_data['accountType'],
                            'join_date': customer_data['joinDate'],
                            'status': customer_data['status'],
                            'credit_history': customer_data['creditHistory'],
                            'late_payments': customer_data['latePayments'],
                            'employment_status': customer_data['employmentStatus']
                        }
                    )
            self.stdout.write(self.style.SUCCESS(f'Loaded {len(customers_data)} customers'))
        
        # Load Risk Scores
        self.stdout.write('Loading risk scores...')
        risk_scores_file = os.path.join(frontend_data_dir, 'riskScores.json')
        if os.path.exists(risk_scores_file):
            with open(risk_scores_file, 'r', encoding='utf-8') as f:
                risk_scores_data = json.load(f)
                for risk_data in risk_scores_data:
                    customer = Customer.objects.get(id=risk_data['customerId'])
                    RiskScore.objects.update_or_create(
                        customer=customer,
                        defaults={
                            'risk_score': risk_data['riskScore'],
                            'risk_level': risk_data['riskLevel'],
                            'factors': risk_data['factors']
                        }
                    )
            self.stdout.write(self.style.SUCCESS(f'Loaded {len(risk_scores_data)} risk scores'))
        
        # Load Deposits
        self.stdout.write('Loading deposits...')
        deposits_file = os.path.join(frontend_data_dir, 'deposits.json')
        if os.path.exists(deposits_file):
            with open(deposits_file, 'r', encoding='utf-8') as f:
                deposits_data = json.load(f)
                for deposit_data in deposits_data:
                    customer = Customer.objects.get(id=deposit_data['customerId'])
                    branch = Branch.objects.get(id=deposit_data['branch']) if Branch.objects.filter(id=deposit_data['branch']).exists() else None
                    Deposit.objects.update_or_create(
                        id=deposit_data['id'],
                        defaults={
                            'customer': customer,
                            'deposit_type': deposit_data['depositType'],
                            'balance': deposit_data['balance'],
                            'interest_earned': deposit_data['interestEarned'],
                            'open_date': deposit_data['openDate'],
                            'branch': branch
                        }
                    )
            self.stdout.write(self.style.SUCCESS(f'Loaded {len(deposits_data)} deposits'))
        
        # Load Loans
        self.stdout.write('Loading loans...')
        loans_file = os.path.join(frontend_data_dir, 'loans.json')
        if os.path.exists(loans_file):
            with open(loans_file, 'r', encoding='utf-8') as f:
                loans_data = json.load(f)
                for loan_data in loans_data:
                    customer = Customer.objects.get(id=loan_data['customerId'])
                    Loan.objects.update_or_create(
                        id=loan_data['id'],
                        defaults={
                            'customer': customer,
                            'loan_type': loan_data['loanType'],
                            'amount': loan_data['amount'],
                            'interest_rate': loan_data['interestRate'],
                            'status': loan_data['status'],
                            'approval_date': loan_data['approvalDate'],
                            'due_date': loan_data.get('dueDate'),
                            'paid_date': loan_data.get('paidDate'),
                            'defaulted': loan_data.get('defaulted', False),
                            'days_late': loan_data.get('daysLate')
                        }
                    )
            self.stdout.write(self.style.SUCCESS(f'Loaded {len(loans_data)} loans'))
        
        # Load Transactions
        self.stdout.write('Loading transactions...')
        transactions_file = os.path.join(frontend_data_dir, 'transactions.json')
        if os.path.exists(transactions_file):
            with open(transactions_file, 'r', encoding='utf-8') as f:
                transactions_data = json.load(f)
                for transaction_data in transactions_data:
                    customer = Customer.objects.get(id=transaction_data['customerId'])
                    branch = Branch.objects.get(id=transaction_data['branch']) if Branch.objects.filter(id=transaction_data['branch']).exists() else None
                    Transaction.objects.update_or_create(
                        id=transaction_data['id'],
                        defaults={
                            'customer': customer,
                            'type': transaction_data['type'],
                            'amount': transaction_data['amount'],
                            'date': transaction_data['date'],
                            'branch': branch,
                            'status': transaction_data['status']
                        }
                    )
            self.stdout.write(self.style.SUCCESS(f'Loaded {len(transactions_data)} transactions'))
        
        self.stdout.write(self.style.SUCCESS('\nSample data loaded successfully!'))

