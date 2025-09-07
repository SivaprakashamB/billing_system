# Billing System – Django Mini Task

## 📖 Project Overview
This is a Django application implementing a **Billing System** as per the given requirements:
- Products stored in DB with price & tax.
- Billing page to create a bill:
  - Customer email
  - Add multiple products (with Add New button)
  - Denominations section (500, 50, 20, 10, 5, 2, 1)
  - Cash paid by customer
- Invoice page (totals, tax, balance, denominations).
- Async email invoice sending.
- Previous purchases view per customer.

Focus: **Models + Views correctness** (templates are basic HTML).

---

## ⚙️ Setup Instructions

### 1. Clone & Environment

git clone <your-repo-url>

mkdir billing_system
cd billing_system

pip install virtualenv
virtualenv billing_system_env

billing_system_env\Scripts\activate    # Windows
# or
source billing_system_env/bin/activate # Linux(Ubuntu)



## 2. Install Dependencies
pip install -r requirements.txt

## 3.Database Setup (PostgreSQL v16)

Create a database:

CREATE DATABASE DBNAME;

Update credentials in billing_system/settings.py:


## 4. Run Migrations

python manage.py makemigrations

python manage.py migrate

## 5. Seed Products
python manage.py seed_products

This will insert 5 default products:

P001 Apple

P002 Banana

P003 Milk Packet

P004 Shampoo

P005 Rice Bag


## 6.Create Superuser (optional - view the seed values)
python manage.py createsuperuser


## 7. Run Server
python manage.py runserver

Visit:

Billing Page → http://127.0.0.1:8000/billing/

Admin Panel → http://127.0.0.1:8000/admin/


## 8. Email Setup

Configure email in settings.py:

EMAIL_BACKEND = "django.core.mail.backends.smtp.EmailBackend"
EMAIL_HOST = "smtp.gmail.com"
EMAIL_PORT = 587
EMAIL_USE_TLS = True
EMAIL_HOST_USER = "yourgmail@gmail.com"
EMAIL_HOST_PASSWORD = "your-app-password"

## Testing Flow
Example Test

Go to /billing/

Enter:

Customer Email: test@example.com

Product ID: P001, Quantity: 2

Click Add New, then P003, Quantity: 2

Enter denominations:

500 = 1, 50 = 3, 20 = 5 (others 0)

Cash Paid: 500

Click Generate Bill

## Expected Output

Invoice Page:

Items table (Apple ×2, Milk Packet ×2)

Totals: Without Tax = 290, Tax = 12, Net = 302, Balance = 198

Denominations breakup (e.g., 50×3, 20×2, 5×1, 2×1, 1×1)

Email: Invoice is sent asynchronously to the entered customer email

Previous Purchases: Visit /purchases/test@example.com/ to see history