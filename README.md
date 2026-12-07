# Django Practice Applications



## Stack
- Python and Django 5.2
- Function-Based Views (FBVs)
- Django Models and ORM
- SQLite
- Django Templates and Admin

## Applications
1. **Railway Reservation System** — `railwayapp`
2. **Supermarket Billing System** — `supermarketapp`
3. **Employee Attendance and Salary Calculator** — `employee_salary_app`
4. **Online Food Delivery System** — `fooddeliveryapp`
5. **Mobile Recharge Application** — `rechargeapp`
6. **Library Fine Management System** — `libraryapp`
7. **Movie Ticket Booking System** — `moviebookingapp`
8. **Student Examination Result System** — `examapp`
9. **ATM Cash Management System** — `atmapp`
10. **E-Commerce Inventory Management** — `inventoryapp`
11. **Parking Fee Calculation System** — `parkingapp`
12. **Bank Customer Transaction Analysis** — `bankanalysisapp`
13. **Cab Booking and Fare Calculation** — `cabapp`
14. **Hotel Room Reservation System** — `hotelapp`
15. **Shopping Customer Loyalty Points** — `loyaltyapp`
16. **Courier Delivery Charge Calculator** — `courierapp`
17. **Employee Performance Ranking System** — `performanceapp`
18. **Digital Wallet Application** — `walletapp`


## Setup

```bash

# 1. Install dependencies
pip install -r requirements.txt

# 2. Create database tables
python manage.py makemigrations
python manage.py migrate

# 4. Create admin login
python manage.py createsuperuser

# 5. Start the server
python manage.py runserver
```

## Project structure

```text
django-practice-applications/
├── config/                 # Django project settings and root URLs
├── scenario_core/          # Shared scenario calculation and form engine
├── templates/              # Shared base, home and scenario templates
├── billapp/                
├── hospitalapp/            
├── railwayapp/
├── supermarketapp/
├── employee_salary_app/
├── fooddeliveryapp/
├── rechargeapp/
├── libraryapp/
├── moviebookingapp/
├── examapp/
├── atmapp/
├── inventoryapp/
├── parkingapp/
├── bankanalysisapp/
├── cabapp/
├── hotelapp/
├── loyaltyapp/
├── courierapp/
├── performanceapp/
├── walletapp/
├── manage.py
├── requirements.txt
└── README.md
```

## Notes
- Each scenario has its own Django app, model, FBV, URL configuration, admin registration and history page.
- Scenario records are stored in SQLite using Django ORM.
- Scenario forms validate inputs and display calculation summaries.
- This is a learning project, not a production payment, banking, ticketing or wallet service. Inventory, reservation and wallet examples are simplified practice workflows; multi-user concurrency, authentication/authorization, payment gateways and transactional stock locking would be needed for production.
- The PDF does not define specific rates for Mini/Sedan/SUV, courier delivery tiers, hotel room categories or movie seat categories; the project uses sample rates for these.
