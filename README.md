# Restaurant Menu & Billing System

A Django and SQLite web app for managing a restaurant menu, calculating itemized bills with coupon discounts and GST, saving order history, and printing receipts — deployed live on PythonAnywhere.

**Live Demo:** https://mohammed8977.pythonanywhere.com/

*(You can test the billing flow directly on the live site. Use coupon code `SAVE10` for 10% off before GST.)*

## Features
- Dynamic menu loaded from SQLite and managed via Django Admin (`MenuItem`)
- Server-side billing using Python `Decimal` precision
- Optional coupon validation (`SAVE10` for 10% off) applied before 5% GST
- Saved order history with unique Order IDs and timestamps (`Order`, `OrderItem`)
- Recent Orders loaded efficiently with `prefetch_related`
- Input validation for empty orders and invalid coupon codes
- Print-ready receipt layout using CSS `@media print`

## Tech Stack
- **Backend:** Python, Django
- **Database:** SQLite
- **Frontend:** HTML, CSS
- **Deployment & Hosting:** PythonAnywhere (WSGI, static files mapping, HTTPS)

## Deployment Summary
- Hosted on PythonAnywhere using manual WSGI configuration and a dedicated virtual environment
- Configured production settings (`DEBUG = False`, `ALLOWED_HOSTS`, `CSRF_TRUSTED_ORIGINS`, `STATIC_ROOT`)
- Served Django Admin static assets via `collectstatic` and PythonAnywhere static file mapping (`/static/`)
- Enabled HTTPS enforcement (`Force HTTPS`)

## How to Run Locally
1. Create a virtual environment: `py -m venv venv`
2. Install packages: `venv\Scripts\python.exe -m pip install -r requirements.txt`
3. Run migrations: `venv\Scripts\python.exe manage.py migrate`
4. Create admin user: `venv\Scripts\python.exe manage.py createsuperuser`
5. Start server: `venv\Scripts\python.exe manage.py runserver`
6. Open `http://127.0.0.1:8000/admin/` to add dishes, then open `http://127.0.0.1:8000/` to calculate bills.
