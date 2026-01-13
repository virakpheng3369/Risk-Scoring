"""
Banking calculation utilities
All functions accept Django querysets or lists for easy API integration
"""
from decimal import Decimal
from datetime import datetime, timedelta
from collections import defaultdict


def calculate_total_deposits(deposits):
    """Calculate total deposits"""
    if not deposits:
        return Decimal('0.00')
    return sum(deposit.balance for deposit in deposits)


def calculate_total_loans(loans):
    """Calculate total loans"""
    if not loans:
        return Decimal('0.00')
    return sum(loan.amount for loan in loans)


def calculate_default_rate(loans):
    """Calculate default rate percentage"""
    if not loans or len(loans) == 0:
        return 0.0
    defaulted_loans = [loan for loan in loans if loan.defaulted or loan.status == 'Default']
    return (len(defaulted_loans) / len(loans)) * 100


def calculate_loan_to_deposit_ratio(loans, deposits):
    """Calculate loan-to-deposit ratio"""
    if not deposits or len(deposits) == 0:
        return 0.0
    total_loans = calculate_total_loans(loans)
    total_deposits = calculate_total_deposits(deposits)
    return float((total_loans / total_deposits) * 100) if total_deposits > 0 else 0.0


def calculate_risk_score(customer, loans, transactions):
    """Calculate risk score for a customer"""
    score = 50  # Base score
    
    # Age factor (younger = higher risk)
    if customer.age < 25:
        score += 15
    elif customer.age < 35:
        score += 5
    elif customer.age >= 50:
        score -= 10
    
    # Income factor (lower income = higher risk)
    if customer.income < 40000:
        score += 20
    elif customer.income < 60000:
        score += 10
    elif customer.income >= 100000:
        score -= 15
    
    # Credit history factor
    if customer.credit_history == 'Excellent':
        score -= 20
    elif customer.credit_history == 'Good':
        score -= 10
    elif customer.credit_history == 'Poor':
        score += 25
    
    # Late payments factor
    score += customer.late_payments * 5
    
    # Employment status factor
    if customer.employment_status == 'Unemployed':
        score += 20
    elif customer.employment_status == 'Self-Employed':
        score += 5
    elif customer.employment_status == 'Business Owner':
        score -= 10
    
    # Loan default history
    customer_loans = [loan for loan in loans if loan.customer_id == customer.id]
    has_defaulted = any(loan.defaulted for loan in customer_loans)
    if has_defaulted:
        score += 30
    
    # Clamp score between 0 and 100
    score = max(0, min(100, score))
    
    # Determine risk level
    if score >= 70:
        risk_level = 'High'
    elif score >= 40:
        risk_level = 'Medium'
    else:
        risk_level = 'Low'
    
    return {
        'score': round(score),
        'level': risk_level
    }


def get_risk_factors(customer, loans):
    """Get risk factors description"""
    factors = []
    
    if customer.credit_history == 'Excellent':
        factors.append('Excellent credit history')
    elif customer.credit_history == 'Poor':
        factors.append('Poor credit history')
    else:
        factors.append(f'{customer.credit_history} credit history')
    
    if customer.late_payments == 0:
        factors.append('No late payments')
    else:
        factors.append(f'{customer.late_payments} late payment{"s" if customer.late_payments > 1 else ""}')
    
    if customer.employment_status == 'Unemployed':
        factors.append('Unemployed')
    elif customer.employment_status == 'Business Owner':
        factors.append('Business owner')
    else:
        factors.append('Stable employment')
    
    customer_loans = [loan for loan in loans if loan.customer_id == customer.id]
    has_defaulted = any(loan.defaulted for loan in customer_loans)
    if has_defaulted:
        factors.append('Defaulted loan')
    
    return factors


def group_by_month(data, date_field='date'):
    """Group data by month"""
    grouped = defaultdict(list)
    
    for item in data:
        date_value = getattr(item, date_field, None)
        if date_value:
            if isinstance(date_value, str):
                date_value = datetime.strptime(date_value, '%Y-%m-%d').date()
            month_key = date_value.strftime('%b %Y')
            grouped[month_key].append(item)
    
    return dict(grouped)


def calculate_monthly_totals(data, date_field='date', amount_field='amount'):
    """Calculate monthly totals"""
    grouped = group_by_month(data, date_field)
    months = sorted(grouped.keys())
    
    result = []
    for month in months:
        total = sum(getattr(item, amount_field, 0) for item in grouped[month])
        result.append({
            'month': month,
            'total': float(total)
        })
    
    return result


def group_customers_by_account_type(customers):
    """Group customers by account type"""
    grouped = defaultdict(int)
    for customer in customers:
        grouped[customer.account_type] += 1
    return dict(grouped)


def group_customers_by_age(customers):
    """Group customers by age groups"""
    age_groups = {
        '18-25': 0,
        '26-35': 0,
        '36-45': 0,
        '46-55': 0,
        '56+': 0
    }
    
    for customer in customers:
        age = customer.age
        if age <= 25:
            age_groups['18-25'] += 1
        elif age <= 35:
            age_groups['26-35'] += 1
        elif age <= 45:
            age_groups['36-45'] += 1
        elif age <= 55:
            age_groups['46-55'] += 1
        else:
            age_groups['56+'] += 1
    
    return age_groups


def calculate_customer_growth(customers):
    """Calculate customer growth over time"""
    growth = defaultdict(int)
    
    for customer in customers:
        join_date = customer.join_date
        if isinstance(join_date, str):
            join_date = datetime.strptime(join_date, '%Y-%m-%d').date()
        month_key = join_date.strftime('%b %Y')
        growth[month_key] += 1
    
    # Sort by date and calculate cumulative
    sorted_months = sorted(growth.keys(), key=lambda x: datetime.strptime(x, '%b %Y'))
    cumulative = 0
    result = []
    
    for month in sorted_months:
        cumulative += growth[month]
        result.append({
            'date': month,
            'count': cumulative
        })
    
    return result

