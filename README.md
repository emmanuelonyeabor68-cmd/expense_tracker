# 💸 Expense Tracker API (Django + DRF)

A clean and scalable backend API for tracking income and expenses, built with Django and Django REST Framework.

---

## 🚀 Overview

This project is a RESTful API that allows users to:

* Track income and expenses
* Filter transactions (by type, category, date)
* View financial summaries (total income, total expenses, balance)
* Authenticate securely using JWT
* Paginate large datasets efficiently

Built as part of a backend engineering journey focused on real-world API design and best practices.

---

## ⚙️ Tech Stack

* Python
* Django
* Django REST Framework (DRF)
* Simple JWT (Authentication)
* SQLite (development)

---

## 🔐 Authentication

Uses JWT (JSON Web Tokens):

* Register user
* Login → returns access & refresh tokens
* Logout → blacklists refresh token
* Protected routes require:

```
Authorization: Bearer <access_token>
```

---

## 📌 Core Features

### ✅ Transactions

* Create income/expense
* Update & delete transactions
* Each user sees only their own data

### ✅ Filtering

Supports filtering by:

* `type` → income / expense
* `category`
* `date range`

Example:

```
/api/transactions/?type=income&category=salary
```

---

### ✅ Date Filtering

```
/api/transactions/?start_date=2026-01-01&end_date=2026-12-31
```

---

### ✅ Pagination

Enabled globally via DRF settings:

```
/api/transactions/?page=2
```

---

### ✅ Dashboard Summary

Returns:

* Total Income
* Total Expenses
* Balance

```
GET /api/dashboard/
```

---

### ✅ Rate Limiting

Prevents abuse on sensitive endpoints like login.

---

## 🧠 Business Logic

Balance is calculated as:

```
Balance = Total Income - Total Expenses
```

Transactions are separated by type:

* `income`
* `expense`

---

## 🧪 Testing (Postman)

### 1. Register

```
POST /api/register/
```

### 2. Login

```
POST /api/login/
```

Response:

```
{
  "access": "...",
  "refresh": "..."
}
```

### 3. Access Protected Routes

```
Authorization: Bearer <access_token>
```

### 4. Logout

```
POST /api/logout/
{
  "refresh": "<refresh_token>"
}
```

---

## ⚠️ Important Notes

* Access tokens expire → re-login or refresh required
* Logout only invalidates refresh tokens
* SQLite is used for development only

---

## 📦 Installation

```bash
# Clone repo
git clone <your-repo-url>

# Navigate
cd expense_tracker

# Create virtual environment
python -m venv .venv

# Activate
source .venv/bin/activate  # Linux/Mac
.venv\Scripts\activate     # Windows

# Install dependencies
pip install -r requirements.txt

# Run migrations
python manage.py migrate

# Start server
python manage.py runserver
```

---

## 🔥 Future Improvements

* Frontend integration (React)
* Data visualization (charts)
* Budget limits & alerts
* Recurring transactions
* Export (CSV / PDF)
* Deployment (Render / Docker)

---

## 🧠 What This Project Demonstrates

* Clean API design
* Proper use of Django & DRF
* JWT authentication flow
* Query filtering & pagination
* Real-world backend logic

---

## 📌 Final Note

This isn’t just a CRUD app — it’s a foundation for building scalable financial systems.

---
