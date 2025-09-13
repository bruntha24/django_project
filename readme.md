Employee Management System (Django + DRF)

This is a simple **Employee Management System** built with Django and Django REST Framework (DRF).  
It supports **Departments, Employees, Attendance, Performance Tracking**, and includes **Swagger API docs** + **JWT Authentication**.

---

## 🚀 Features
- Manage Departments & Employees
- Track Attendance (Present/Absent/Leave)
- Record Employee Performance
- REST API with Django REST Framework
- JWT Authentication (Login/Register)
- API Documentation with Swagger (drf-yasg)
- PostgreSQL Database

---

## 🛠️ Installation & Setup

### 1. Clone Repository
```bash
git clone https://github.com/yourusername/employee_project.git
cd employee_project
2. Create Virtual Environment
bash
Copy code
python -m venv venv
source venv/bin/activate    # Linux/Mac
venv\Scripts\activate       # Windows
3. Install Dependencies
bash
Copy code
pip install -r requirements.txt
4. Configure Database (PostgreSQL)
Make sure PostgreSQL is running.
Open psql and create database:

sql
Copy code
psql -U postgres
CREATE DATABASE empdb;
\l   -- to check databases
Update settings.py:

python
Copy code
DATABASES = {
    "default": {
        "ENGINE": "django.db.backends.postgresql",
        "NAME": "empdb",
        "USER": "postgres",
        "PASSWORD": "1234",
        "HOST": "localhost",
        "PORT": "5432",
    }
}
5. Run Migrations
bash
Copy code
python manage.py makemigrations
python manage.py migrate
6. Create Superuser
bash
Copy code
python manage.py createsuperuser
7. Run Server
bash
Copy code
python manage.py runserver
🔑 Authentication (JWT)
Install JWT
bash
Copy code
pip install djangorestframework-simplejwt
Add to settings.py
python
Copy code
INSTALLED_APPS = [
    ...
    "rest_framework",
    "rest_framework_simplejwt",
    "drf_yasg",
]

REST_FRAMEWORK = {
    "DEFAULT_AUTHENTICATION_CLASSES": (
        "rest_framework_simplejwt.authentication.JWTAuthentication",
    )
}
JWT Endpoints
POST /api/token/ → Get JWT (login)

POST /api/token/refresh/ → Refresh JWT

Example:

json
Copy code
{
  "username": "admin",
  "password": "admin123"
}
📖 API Documentation (Swagger)
After running the server, open:

Swagger UI → http://127.0.0.1:8000/swagger/

ReDoc → http://127.0.0.1:8000/redoc/

📡 API Endpoints
Departments
GET /api/departments/ → List Departments

POST /api/departments/ → Create Department

GET /api/departments/{id}/ → Retrieve Department

PUT /api/departments/{id}/ → Update Department

DELETE /api/departments/{id}/ → Delete Department

Employees
GET /api/employees/ → List Employees

POST /api/employees/ → Add Employee

GET /api/employees/{id}/ → Retrieve Employee

PUT /api/employees/{id}/ → Update Employee

DELETE /api/employees/{id}/ → Delete Employee

Attendance
GET /api/attendance/ → List Records

POST /api/attendance/ → Add Attendance Record

Performance
GET /api/performance/ → List Records

POST /api/performance/ → Add Performance Review

📦 Requirements (requirements.txt)
txt
Copy code
Django>=5.0,<6.0
djangorestframework
psycopg2-binary
drf-yasg
djangorestframework-simplejwt

How to run:
cd emp_details

Make migration:
python manage.py migrate

finally:
python manage.py runserver
Now visit:
you will visit -> http://127.0.0.1:8000/admin/
API Root → http://127.0.0.1:8000/api/

Swagger Docs → http://127.0.0.1:8000/swagger/

Admin Panel → http://127.0.0.1:8000/admin/

if u want to check the datas:
Open PostgreSQL Shell:
SELECT * FROM employees_department;
SELECT * FROM employees_employee;
SELECT * FROM employees_attendance;
SELECT * FROM employees_performance;
