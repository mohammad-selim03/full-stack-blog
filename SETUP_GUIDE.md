# Django Blog - Complete Setup Guide

This guide will walk you through setting up the Django Blog application from scratch.

## Table of Contents
1. [Prerequisites](#prerequisites)
2. [Installation](#installation)
3. [Database Setup](#database-setup)
4. [Running the Application](#running-the-application)
5. [Creating Sample Data](#creating-sample-data)
6. [Docker Setup](#docker-setup)
7. [Troubleshooting](#troubleshooting)

## Prerequisites

Before you begin, ensure you have the following installed:
- Python 3.8 or higher
- pip (Python package manager)
- Git (optional, for version control)
- PostgreSQL (optional, for production database)
- Docker & Docker Compose (optional, for containerized setup)

## Installation

### Step 1: Navigate to Project Directory
```bash
cd "H:\Py Learning\blog-backend"
```

### Step 2: Create Virtual Environment
```bash
# Create virtual environment
python -m venv venv

# Activate virtual environment
# On Windows:
venv\Scripts\activate

# On macOS/Linux:
source venv/bin/activate
```

### Step 3: Install Dependencies
```bash
pip install -r requirements.txt
```

### Step 4: Environment Configuration
```bash
# Copy the example environment file
copy .env.example .env

# Edit .env file with your settings
# On Windows, you can use:
notepad .env
```

Update the `.env` file with your configuration:
```env
SECRET_KEY=your-secret-key-here
DEBUG=True
ALLOWED_HOSTS=localhost,127.0.0.1
```

## Database Setup

### Using SQLite (Default - Development)

SQLite is configured by default and requires no additional setup.

```bash
# Run migrations
python manage.py makemigrations
python manage.py migrate
```

### Using PostgreSQL (Production)

1. **Install PostgreSQL** on your system

2. **Create Database**:
```sql
CREATE DATABASE blog_db;
CREATE USER blog_user WITH PASSWORD 'your_password';
ALTER ROLE blog_user SET client_encoding TO 'utf8';
ALTER ROLE blog_user SET default_transaction_isolation TO 'read committed';
ALTER ROLE blog_user SET timezone TO 'UTC';
GRANT ALL PRIVILEGES ON DATABASE blog_db TO blog_user;
```

3. **Update settings.py**:
```python
DATABASES = {
    'default': {
        'ENGINE': 'django.db.backends.postgresql',
        'NAME': 'blog_db',
        'USER': 'blog_user',
        'PASSWORD': 'your_password',
        'HOST': 'localhost',
        'PORT': '5432',
    }
}
```

4. **Run migrations**:
```bash
python manage.py migrate
```

## Running the Application

### Step 1: Create Superuser
```bash
python manage.py createsuperuser
```

Follow the prompts to create an admin account.

### Step 2: Collect Static Files
```bash
python manage.py collectstatic --noinput
```

### Step 3: Run Development Server
```bash
python manage.py runserver
```

The application will be available at:
- **Frontend**: http://127.0.0.1:8000/
- **Admin Panel**: http://127.0.0.1:8000/admin/
- **API**: http://127.0.0.1:8000/api/

## Creating Sample Data

To populate the database with sample data:

```bash
python manage.py seed_data
```

This will create:
- Sample categories (Technology, Programming, etc.)
- Sample blog posts
- An admin user (username: admin, password: admin123)

## Docker Setup

### Using Docker Compose

1. **Build and start containers**:
```bash
docker-compose up --build
```

2. **Run migrations** (in a new terminal):
```bash
docker-compose exec web python manage.py migrate
```

3. **Create superuser**:
```bash
docker-compose exec web python manage.py createsuperuser
```

4. **Seed data** (optional):
```bash
docker-compose exec web python manage.py seed_data
```

The application will be available at http://localhost:8000/

### Stop containers:
```bash
docker-compose down
```

### Remove volumes:
```bash
docker-compose down -v
```

## Accessing the Application

### Admin Panel
1. Navigate to http://127.0.0.1:8000/admin/
2. Login with your superuser credentials
3. You can manage:
   - Blog posts
   - Categories
   - Comments
   - Users

### API Endpoints
- **Posts**: http://127.0.0.1:8000/api/blog/posts/
- **Categories**: http://127.0.0.1:8000/api/blog/categories/
- **Comments**: http://127.0.0.1:8000/api/blog/comments/
- **Users**: http://127.0.0.1:8000/api/users/

### Frontend Pages
- **Home**: http://127.0.0.1:8000/
- **About**: http://127.0.0.1:8000/about/
- **Contact**: http://127.0.0.1:8000/contact/

## Troubleshooting

### Issue: Module not found
**Solution**: Make sure your virtual environment is activated and all dependencies are installed:
```bash
pip install -r requirements.txt
```

### Issue: Database errors
**Solution**: Run migrations:
```bash
python manage.py makemigrations
python manage.py migrate
```

### Issue: Static files not loading
**Solution**: Collect static files:
```bash
python manage.py collectstatic --noinput
```

### Issue: Permission denied on manage.py
**Solution**: On Unix-based systems, make it executable:
```bash
chmod +x manage.py
```

### Issue: Port already in use
**Solution**: Use a different port:
```bash
python manage.py runserver 8080
```

## Development Tips

### Running Tests
```bash
pytest
```

### Code Formatting
```bash
black .
```

### Linting
```bash
flake8 .
```

### Django Shell
```bash
python manage.py shell
```

### Create New App
```bash
python manage.py startapp app_name
```

### Make Migrations
```bash
python manage.py makemigrations
python manage.py migrate
```

## Next Steps

1. **Customize the design** - Edit templates in `templates/` directory
2. **Add more features** - Extend models and views
3. **Configure email** - Set up email backend for notifications
4. **Deploy** - Follow deployment guide for production setup
5. **Add frontend framework** - Integrate React, Vue, or Angular

## Support

If you encounter any issues:
1. Check the [README.md](README.md) file
2. Review the [CONTRIBUTING.md](CONTRIBUTING.md) guide
3. Open an issue on the repository

Happy coding! 🚀
