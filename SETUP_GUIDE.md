# Complete Setup Guide - Banking Analytics Dashboard

## ✅ Backend & Frontend Integration Complete!

Both backend and frontend have been set up and connected. Follow these steps to run the application.

---

## 🚀 Quick Start

### Step 1: Start Backend Server

Open a terminal and run:

```bash
cd Backend/Backend
.\venv\Scripts\python.exe manage.py runserver
```

**Or use the batch file:**
```bash
Backend\Backend\start_server.bat
```

The backend will start on: **http://localhost:8000**

### Step 2: Start Frontend Server

Open a **new terminal** and run:

```bash
cd Frontend
npm run dev
```

The frontend will start on: **http://localhost:5173**

### Step 3: Login

1. Open your browser and go to: **http://localhost:5173**
2. You'll be redirected to the login page
3. Use these credentials:
   - **Username**: `admin`
   - **Password**: `admin123`

---

## 📋 What Was Set Up

### Backend (Django)
- ✅ Django REST Framework API
- ✅ JWT Authentication
- ✅ CORS enabled for frontend
- ✅ SQLite database
- ✅ All models created (Branch, Customer, Deposit, Loan, Transaction, RiskScore)
- ✅ All API endpoints configured
- ✅ Analytics & Dashboard endpoints
- ✅ Sample data loaded

### Frontend (Vue 3)
- ✅ API service created (`src/services/api.js`)
- ✅ Authentication integrated
- ✅ Data fetching from API
- ✅ Router guards for protected routes
- ✅ Dashboard connected to backend
- ✅ Login page connected to backend

---

## 🔧 Installation (If Starting Fresh)

### Backend Installation

```bash
cd Backend/Backend

# Create virtual environment (if not exists)
python -m venv venv

# Activate virtual environment
.\venv\Scripts\activate

# Install dependencies
pip install -r requirements.txt

# Run migrations
python manage.py migrate

# Load sample data
python manage.py load_sample_data

# Start server
python manage.py runserver
```

### Frontend Installation

```bash
cd Frontend

# Install dependencies (if not installed)
npm install

# Start development server
npm run dev
```

---

## 📡 API Endpoints

### Authentication
- `POST /api/auth/login/` - Login
- `POST /api/auth/logout/` - Logout
- `POST /api/auth/refresh/` - Refresh token
- `GET /api/auth/user/` - Get current user

### Data Endpoints
- `GET /api/branches/` - List branches
- `GET /api/customers/` - List customers
- `GET /api/deposits/` - List deposits
- `GET /api/loans/` - List loans
- `GET /api/transactions/` - List transactions
- `GET /api/customers/risk-scores/` - List risk scores

### Analytics
- `GET /api/analytics/dashboard/summary/` - Dashboard KPIs
- `GET /api/analytics/dashboard/charts/deposits-vs-loans/` - Chart data
- `GET /api/analytics/dashboard/charts/customer-types/` - Pie chart
- `GET /api/analytics/dashboard/charts/monthly-transactions/` - Transactions chart

---

## 🔐 Default Credentials

- **Username**: `admin`
- **Password**: `admin123`

To create a new user:
```bash
cd Backend/Backend
.\venv\Scripts\python.exe manage.py createsuperuser
```

---

## 🐛 Troubleshooting

### Backend Issues

**Port already in use:**
```bash
# Use a different port
python manage.py runserver 8001
```

**Database errors:**
```bash
# Reset database (WARNING: Deletes all data)
python manage.py flush
python manage.py migrate
python manage.py load_sample_data
```

**Module not found:**
```bash
# Reinstall dependencies
pip install -r requirements.txt
```

### Frontend Issues

**CORS errors:**
- Make sure backend is running on `http://localhost:8000`
- Check `banking_api/settings.py` has CORS configured

**Authentication errors:**
- Clear browser localStorage
- Try logging in again
- Check browser console for errors

**Data not loading:**
- Check if backend server is running
- Open browser DevTools → Network tab
- Look for failed API requests
- Check console for errors

---

## 📁 Project Structure

```
DataAnalyst/
├── Backend/
│   └── Backend/
│       ├── banking_api/          # Django project
│       ├── apps/                 # Django apps
│       │   ├── accounts/         # Authentication
│       │   ├── branches/         # Branch management
│       │   ├── customers/        # Customer management
│       │   ├── deposits/         # Deposit accounts
│       │   ├── loans/            # Loan management
│       │   ├── transactions/     # Transactions
│       │   └── analytics/        # Analytics & calculations
│       ├── manage.py
│       ├── requirements.txt
│       └── start_server.bat
│
└── Frontend/
    └── src/
        ├── services/
        │   └── api.js            # API service
        ├── composables/
        │   └── useBankingData.js # Data fetching
        ├── views/
        │   ├── LoginView.vue     # Login page
        │   └── DashboardView.vue # Dashboard
        └── router/
            └── index.js          # Router with auth guards
```

---

## 🎯 Next Steps

1. **Test all pages** - Navigate through the app and verify data loads
2. **Update other views** - Some views may still use local data
3. **Add error handling** - Improve error messages
4. **Add loading states** - Show spinners while data loads
5. **Optimize** - Add caching, pagination, etc.

---

## 📝 Notes

- Backend uses SQLite for development (easy to reset)
- All API endpoints require authentication (except login)
- Tokens are stored in localStorage
- CORS is configured for `localhost:5173` (Vite default)
- Sample data is automatically loaded from Frontend JSON files

---

## 🆘 Need Help?

1. Check browser console for errors
2. Check backend terminal for errors
3. Verify both servers are running
4. Check network tab in browser DevTools
5. Ensure sample data is loaded

---

**Happy Coding! 🚀**

