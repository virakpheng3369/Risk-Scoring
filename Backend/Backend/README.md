# Banking API - Django Backend

A Django REST API backend for the Banking Analytics Dashboard frontend.

## Features

- **RESTful API** with Django REST Framework
- **JWT Authentication** for secure access
- **CORS enabled** for frontend communication
- **SQLite database** for development
- **Complete CRUD operations** for all banking entities
- **Analytics endpoints** for dashboard data
- **Filtering, searching, and pagination** support

## Setup

### 1. Create and activate virtual environment

```bash
python -m venv venv
# On Windows:
venv\Scripts\activate
# On Linux/Mac:
source venv/bin/activate
```

### 2. Install dependencies

```bash
pip install -r requirements.txt
```

### 3. Run migrations

```bash
python manage.py migrate
```

### 4. Load sample data

```bash
python manage.py load_sample_data
```

This will:
- Create an admin user (username: `admin`, password: `admin123`)
- Load all sample data from Frontend JSON files

### 5. Create a superuser (optional)

```bash
python manage.py createsuperuser
```

### 6. Run the development server

```bash
python manage.py runserver
```

The API will be available at `http://localhost:8000`

## API Endpoints

### Authentication
- `POST /api/auth/login/` - Login (returns JWT tokens)
- `POST /api/auth/logout/` - Logout
- `POST /api/auth/refresh/` - Refresh access token
- `GET /api/auth/user/` - Get current user

### Branches
- `GET /api/branches/` - List all branches
- `GET /api/branches/{id}/` - Get branch details
- `POST /api/branches/` - Create branch
- `PUT /api/branches/{id}/` - Update branch
- `DELETE /api/branches/{id}/` - Delete branch

### Customers
- `GET /api/customers/` - List all customers (with filtering)
- `GET /api/customers/{id}/` - Get customer details
- `POST /api/customers/` - Create customer
- `PUT /api/customers/{id}/` - Update customer
- `DELETE /api/customers/{id}/` - Delete customer
- `GET /api/customers/risk-scores/` - List risk scores

### Deposits
- `GET /api/deposits/` - List all deposits
- `GET /api/deposits/{id}/` - Get deposit details
- `POST /api/deposits/` - Create deposit
- `PUT /api/deposits/{id}/` - Update deposit
- `DELETE /api/deposits/{id}/` - Delete deposit

### Loans
- `GET /api/loans/` - List all loans
- `GET /api/loans/{id}/` - Get loan details
- `POST /api/loans/` - Create loan
- `PUT /api/loans/{id}/` - Update loan
- `DELETE /api/loans/{id}/` - Delete loan

### Transactions
- `GET /api/transactions/` - List all transactions
- `GET /api/transactions/{id}/` - Get transaction details
- `POST /api/transactions/` - Create transaction
- `PUT /api/transactions/{id}/` - Update transaction
- `DELETE /api/transactions/{id}/` - Delete transaction

### Analytics & Dashboard
- `GET /api/analytics/dashboard/summary/` - Dashboard KPIs
- `GET /api/analytics/dashboard/charts/deposits-vs-loans/` - Deposits vs Loans chart data
- `GET /api/analytics/dashboard/charts/customer-types/` - Customer types pie chart data
- `GET /api/analytics/dashboard/charts/monthly-transactions/` - Monthly transactions chart data
- `GET /api/analytics/customer-growth/` - Customer growth over time
- `GET /api/analytics/age-distribution/` - Age distribution
- `GET /api/analytics/location-distribution/` - Location distribution

## Filtering and Search

Most endpoints support filtering and searching:

- **Filtering**: Use query parameters like `?status=Active&account_type=Savings`
- **Search**: Use `?search=john` to search in relevant fields
- **Ordering**: Use `?ordering=-created_at` to sort results

## Authentication

All endpoints (except login) require JWT authentication. Include the token in the Authorization header:

```
Authorization: Bearer <access_token>
```

## Project Structure

```
Backend/
├── banking_api/          # Main project settings
│   ├── settings.py       # Django settings
│   └── urls.py           # Root URL configuration
├── apps/
│   ├── accounts/         # Authentication
│   ├── branches/         # Branch management
│   ├── customers/        # Customer management
│   ├── deposits/         # Deposit accounts
│   ├── loans/            # Loan management
│   ├── transactions/     # Transaction records
│   └── analytics/        # Analytics & calculations
├── manage.py
└── requirements.txt
```

## Development

- Database: SQLite (development)
- API Documentation: Available at `/api/` (DRF browsable API)
- Admin Panel: Available at `/admin/`

## Notes

- The `load_sample_data` command reads JSON files from the `Frontend/src/data/` directory
- Default admin credentials: `admin` / `admin123`
- CORS is configured to allow requests from `http://localhost:5173` (Vite default)

