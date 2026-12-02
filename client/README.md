# Client

This is the standalone Django web client. It serves the dashboard and
department/student pages and calls the backend only through its HTTP REST API.
It has its own settings, URLs, `manage.py`, and dependencies. It does not import
backend models, define domain models, configure a database, or share the
backend database.

## Requirements

- Python 3.12 or newer
- The backend API running at `http://127.0.0.1:8000/api`

## Install

From the repository root:

```bash
cd client
python3.12 -m venv .venv
source .venv/bin/activate
python -m pip install -r requirements.txt
```

## Run for local development

Start the backend separately first. Then, in a second terminal:

```bash
cd client
source .venv/bin/activate
export DJANGO_SECRET_KEY='replace-with-a-different-local-secret'
export API_BASE_URL='http://127.0.0.1:8000/api'
python manage.py check
python manage.py runserver 127.0.0.1:8001
```

Open `http://127.0.0.1:8001/`. Debug is on by default for this local development
project so Django's development server serves the client CSS and JavaScript.
Set `DJANGO_DEBUG=false` in production and serve static assets with a production
web server or static-file service.

The client reads its configuration from environment variables and does not
automatically load a `.env` file. `API_BASE_URL` can point to another backend
URL. The backend currently allows CORS requests from all origins for
development; restrict allowed origins before deploying publicly.

## Pages

| URL | Page |
|---|---|
| `/` | Dashboard summary |
| `/departments/` | Department list |
| `/departments/add/` | Add a department |
| `/departments/{id}/` | View or edit a department |
| `/students/` | Student list |
| `/students/add/` | Register a student |
| `/students/{id}/` | View or edit a student |

The client has no database migrations. Data is read and changed through the
backend API.
