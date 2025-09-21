# UG Gadgets Backend

Django REST API backend for the UG Gadgets e-commerce platform.

## Features

- Django 5.2 LTS
- Django REST Framework with JWT authentication
- PostgreSQL database support
- S3-compatible storage for static/media files
- OpenAPI documentation with drf-spectacular
- CORS support for frontend integration
- Docker support for deployment

## Development Setup

### Prerequisites

- Python 3.11+
- pip (Python package installer)
- PostgreSQL (optional, using SQLite for development)

### Installation

1. Create and activate virtual environment:
```bash
python -m venv env
# On Windows:
env\Scripts\activate.bat
# On macOS/Linux:
source env/bin/activate
```

2. Install dependencies:
```bash
pip install -r requirements.txt
```

3. Create environment file:
```bash
cp .env.example .env
# Edit .env with your configuration (or use the existing .env file)
```

4. Run migrations:
```bash
python manage.py migrate
```

5. Create superuser:
```bash
python manage.py createsuperuser
```

6. Start development server:
```bash
python manage.py runserver
```

### Environment Variables

The `.env` file is already created with development defaults:

```env
DEBUG=True
SECRET_KEY=django-insecure-development-key-change-in-production
ALLOWED_HOSTS=localhost,127.0.0.1

# Database (using SQLite for development)
# Uncomment below for PostgreSQL
# DB_NAME=ug_gadgets
# DB_USER=postgres
# DB_PASSWORD=postgres
# DB_HOST=localhost
# DB_PORT=5432

# S3 Storage (optional)
USE_S3=False
# AWS_ACCESS_KEY_ID=your-access-key
# AWS_SECRET_ACCESS_KEY=your-secret-key
# AWS_STORAGE_BUCKET_NAME=your-bucket-name
# AWS_S3_REGION_NAME=us-east-1

# CORS
CORS_ALLOWED_ORIGINS=http://localhost:3000,http://127.0.0.1:3000
```

### Common Commands

```bash
# Install dependencies
pip install -r requirements.txt

# Run migrations
python manage.py migrate

# Create migrations
python manage.py makemigrations

# Start development server
python manage.py runserver

# Create superuser
python manage.py createsuperuser

# Collect static files
python manage.py collectstatic

# Run tests
python -m pytest

# Code formatting
black .
isort .
```

### API Documentation

Once the server is running, visit:

- Swagger UI: http://localhost:8000/api/docs/
- ReDoc: http://localhost:8000/api/redoc/
- OpenAPI Schema: http://localhost:8000/api/schema/

### Docker

Build and run with Docker:

```bash
# Build the Docker image (run from the root directory)
docker build -t ug-gadgets-backend .

# Run the container
docker run -p 8000:8000 ug-gadgets-backend

# Run in the background
docker run -d -p 8000:8000 ug-gadgets-backend
```

The Django application will be available at: http://localhost:8000/

Note: If you're running the development server locally, use a different port for Docker:
```bash
docker run -p 8001:8000 ug-gadgets-backend
```
Then access at: http://localhost:8001/

## Project Structure

```
backend/
├── apps/
│   ├── accounts/     # User management and authentication
│   ├── catalog/      # Product catalog
│   └── orders/       # Order management
├── ug_gadgets/       # Main project settings
├── manage.py
├── Dockerfile
├── requirements.txt
└── README.md
```