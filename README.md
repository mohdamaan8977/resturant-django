# Restaurant Menu & Billing System

A Django and SQLite web app for managing a restaurant menu, calculating itemized bills with coupon discounts and GST, saving order history, and printing receipts.

## Features
- Dynamic menu loaded from SQLite database and managed via Django Admin (`MenuItem`)
- Server-side billing using Python `Decimal` precision
- Optional coupon validation (`SAVE10` for 10% off) before applying 5% GST
- Saved order history with unique Order IDs and timestamps (`Order`, `OrderItem`)
- Recent Orders loaded with `prefetch_related`
- Input validation for empty orders and invalid coupon codes
- Print-ready receipt layout using CSS `@media print`

## Tech Stack
- Python
- Django
- SQLite
- HTML, CSS

## How to Run Locally
1. Create a virtual environment: `py -m venv venv`
2. Install packages: `venv\Scripts\python.exe -m pip install -r requirements.txt`
3. Run migrations: `venv\Scripts\python.exe manage.py migrate`
4. Create admin user: `venv\Scripts\python.exe manage.py createsuperuser`
5. Start server: `venv\Scripts\python.exe manage.py runserver`
6. Open `http://127.0.0.1:8000/admin/` to add dishes, then open `http://127.0.0.1:8000/` to calculate bills.
