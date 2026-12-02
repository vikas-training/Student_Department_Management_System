# Student & Department Management System

A two-project Django application: `backend/` owns all domain data and MySQL; `client/` serves pages and consumes the backend only through Fetch API.

## Project-specific setup
- [Backend setup and API instructions](./backend/README.md)
- [Client setup and run instructions](./client/README.md)

## Architecture
- **Backend** (`127.0.0.1:8000`): Django 6.x, Django REST Framework, `departments` and `students` apps, MySQL.
- **Client** (`127.0.0.1:8001`): independent Django project, templates, CSS and vanilla JavaScript Fetch API. No domain models and no MySQL configuration.
- **Principles:** thin views, serializers as API validation boundary, model-level constraints, explicit service-free straightforward CRUD, configuration via environment variables, single source of truth.

## Requirements
Python 3.12+ recommended; MySQL 8+; install each project's requirements separately.

## 1. MySQL setup
```sql
CREATE DATABASE student_management_db CHARACTER SET utf8mb4 COLLATE utf8mb4_unicode_ci;
CREATE USER 'student_app'@'localhost' IDENTIFIED BY 'change-this-password';
GRANT ALL PRIVILEGES ON student_management_db.* TO 'student_app'@'localhost';
FLUSH PRIVILEGES;
```

## 2. Start backend
```bash
cd backend
python -m venv .venv
# activate the environment
pip install -r requirements.txt
```
Set environment variables (do not commit secrets):
```bash
# Linux/macOS
export DB_NAME=student_management_db DB_USER=student_app DB_PASSWORD='change-this-password'
export DB_HOST=127.0.0.1 DB_PORT=3306 DJANGO_SECRET_KEY='replace-with-a-long-random-secret'
# Windows PowerShell: use $env:NAME='value'
```
Then:
```bash
python manage.py makemigrations
python manage.py migrate
python manage.py createsuperuser
python manage.py runserver 127.0.0.1:8000
```
The supplied migrations are committed; `makemigrations --check` should report no changes. The app uses MySQL only; SQLite is deliberately not configured.

## 3. Start client (second terminal)
```bash
cd client
python -m venv .venv
pip install -r requirements.txt
export DJANGO_SECRET_KEY='a-different-client-secret'
export API_BASE_URL='http://127.0.0.1:8000/api'
python manage.py runserver 127.0.0.1:8001
```
The client enables debug by default in local development so Django serves its CSS and JavaScript files. Set `DJANGO_DEBUG=false` in production.
Open http://127.0.0.1:8001/ . Client Django uses a signed-cookie session configuration and does not connect to MySQL or define domain models.

## API endpoints
| Method | Endpoint | Purpose |
|---|---|---|
| GET/POST | `/api/departments/` | List/create; `?search=`, `?is_active=true|false` |
| GET/PUT/PATCH/DELETE | `/api/departments/{id}/` | Department detail and CRUD |
| GET | `/api/departments/{id}/students/` | Students belonging to department |
| GET/POST | `/api/students/` | List/create; `?search=`, `?department=`, `?status=` |
| GET/PUT/PATCH/DELETE | `/api/students/{id}/` | Student detail and CRUD |
| GET | `/api/dashboard/summary/` | Live KPI and department count summary |

DRF pagination is enabled (100 records/page). API errors use field-specific serializer messages and standard HTTP status codes.

## Business rules and design decisions
- Department name, code, email; student roll number and email are unique.
- Django's default `BigAutoField` primary key is used for both models.
- Phone numbers are strings and must contain exactly 10 digits.
- Student status must be provided as `Active`, `Inactive` or `Graduated`.
- Dates cannot be in the future; student age must be at least 16; percentage is 0–100.
- New students and department transfers require an **active** department.
- Deactivating a department does not move or delete existing students. Existing associations remain visible; that department is unavailable for new admissions/transfers.
- Department deletion is blocked while any student is associated (`PROTECT`) and returns HTTP 400 with a clear message.
- Graduated students are counted separately and are not included in active or inactive KPI totals.
- Database constraints backstop uniqueness, percentage range and the foreign key. Serializer validation provides readable errors.

## Testing
Backend tests are in `backend/departments/tests.py` and `backend/students/tests.py`. Run with a configured MySQL test database:
```bash
cd backend && python manage.py test
```
Import `postman/Student-Department-Management.postman_collection.json` into Postman. Set collection variable `baseUrl` to `http://127.0.0.1:8000`. Create a department first; use its returned ID when creating a student. The collection includes CRUD, filtering, dashboard, invalid percentage, inactive-department and protected-delete examples.

## Git submission checklist
The assignment also requires a repository URL and final commit ID. Those are account/repository-specific and cannot be fabricated by this ZIP generator. Initialize a Git repository, follow your instructor's required branch names/merge process, push it, then submit the actual URL and final main-branch commit ID in Lumen LMS.

## Screenshots
Capture real running-app screenshots for the dashboard, department list/form, student list/profile and validation feedback after starting both projects. The `screenshots/` folder contains a capture checklist; no fabricated screenshots are included.
