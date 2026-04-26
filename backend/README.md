# Backend

Django REST API with JWT authentication and PostgreSQL.

## Tech Stack

- Python 3.13 / Django 6
- Django REST Framework
- PostgreSQL 17 (Docker)
- djangorestframework-simplejwt

## Setup

**1. Create and activate virtual environment:**

```bash
cd backend
python3 -m venv venv
source venv/bin/activate
```

**2. Install dependencies:**

```bash
pip install -r requirements.txt
```

**3. Set up environment variables:**

Create a `.env` file in the root `todo-app/` directory:

```
SECRET_KEY=your-secret-key
POSTGRES_DB=your-db-name
POSTGRES_USER=your-db-user
POSTGRES_PASSWORD=your-db-password
POSTGRES_HOST=localhost
POSTGRES_PORT=5432
```

**4. Start PostgreSQL:**

```bash
cd ..
docker-compose up -d
cd backend
```

**5. Run migrations:**

```bash
python manage.py migrate
```

**6. Start the server:**

```bash
python manage.py runserver
```

API runs at `http://127.0.0.1:8000`

## API Documentation

🔗 [View Postman Docs](#) — add your Postman public URL here
