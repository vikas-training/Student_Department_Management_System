# Backend

This is the standalone Django REST API project. It owns the department and
student models and stores their data in MySQL. The backend has its own settings,
URLs, `manage.py`, dependencies, and migrations.

## Requirements

- Python 3.12 or newer
- MySQL 8 or newer

## Set up MySQL

Create a database and an application account. Use a strong local password in
place of the example value:

```sql
CREATE DATABASE student_management_db
  CHARACTER SET utf8mb4 COLLATE utf8mb4_unicode_ci;
CREATE USER 'student_app'@'localhost' IDENTIFIED BY 'replace-with-a-local-password';
GRANT ALL PRIVILEGES ON student_management_db.* TO 'student_app'@'localhost';
FLUSH PRIVILEGES;
```

Do not use the MySQL administrator account for the Django application.
On Windows, start the MySQL service from an elevated PowerShell window (the
service name may differ):

```powershell
Start-Service MYSQL80
```

In an elevated Command Prompt, the equivalent is `net start MYSQL80`.

## Install and configure

From the repository root:

```bash
cd backend
python3.12 -m venv .venv
source .venv/bin/activate
python -m pip install -r requirements.txt
```

On Windows, use PowerShell from the repository root:

```powershell
cd backend
py -3 -m venv .venv
.\.venv\Scripts\Activate.ps1
python -m pip install -r requirements.txt
```

Set the database and Django settings in the same shell before running commands.
These example values are for local development; replace the password and secret:

```bash
export DB_NAME=student_management_db
export DB_USER=student_app
export DB_PASSWORD='replace-with-a-local-password'
export DB_HOST=127.0.0.1
export DB_PORT=3306
export DJANGO_SECRET_KEY='replace-with-a-long-random-secret'
export DJANGO_DEBUG=true
```

The backend reads environment variables; it does not automatically load a
`.env` file. Keep any local configuration file out of version control. If using
`backend/.env`, load it in each new terminal before running Django commands:

```bash
set -a
. ./.env
set +a
```

In Windows PowerShell, from the `backend` directory, load the filled-in `.env`
file into the current terminal before running Django commands:

```powershell
Get-Content .env | Where-Object { $_ -match '^\s*[^#]' } | ForEach-Object {
    $name, $value = $_ -split '=', 2
    Set-Item "Env:$name" $value
}
```

Keep `.env` values unquoted. This project does not load `.env` automatically;
repeat the loading command in each new terminal.

Debug is enabled for local development so the browsable API can serve its
static assets; set `DJANGO_DEBUG=false` in production.
The backend allows CORS requests from all origins for development. Restrict
allowed origins before deploying publicly.

## Migrate and run

The committed migrations create the department and student tables, their
constraints, and the protected student-to-department foreign key.

```bash
python manage.py check
python manage.py migrate
python manage.py showmigrations departments students
python manage.py runserver 127.0.0.1:8000
```

To create an administrator for Django admin, run `python manage.py
createsuperuser` after migrating. The admin site is at
`http://127.0.0.1:8000/admin/`.

## API

The API base URL is `http://127.0.0.1:8000/api/`.

| Method | Endpoint | Purpose |
|---|---|---|
| GET, POST | `/departments/` | List or create departments; supports `search` and `is_active` |
| GET, PUT, PATCH, DELETE | `/departments/{id}/` | Retrieve or change a department; deletion is blocked while students are linked |
| GET | `/departments/{id}/students/` | List students in a department |
| GET, POST | `/students/` | List or create students; supports `search`, `department`, and `status` |
| GET, PUT, PATCH, DELETE | `/students/{id}/` | Retrieve or change a student |
| GET | `/dashboard/summary/` | Summary counts and department student counts |

List responses are paginated. Department deletion protection, student validation,
and active-department admission/transfer rules are handled by the API.

## Tests

With the MySQL settings exported and a MySQL account that can create a test
database:

```bash
python manage.py test departments students
```
