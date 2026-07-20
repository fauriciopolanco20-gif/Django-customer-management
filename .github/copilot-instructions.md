# Customer Management System - Copilot Instructions

This is a production-ready Django Customer Relationship Management (CRM) system for managing customers and employee assignments.

## Project Overview

- **Type**: Django Web Application
- **Purpose**: Small business CRM system
- **Framework**: Django 4.2+
- **Database**: SQLite (default) / PostgreSQL (production)
- **Frontend**: Bootstrap 5 + Django Templates
- **Authentication**: Django built-in auth system

## Key Features

1. **Customer Management**: Full CRUD with search and filtering
2. **Employee Management**: Track staff and customer assignments
3. **Authentication**: Login, logout, registration
4. **Admin Interface**: Comprehensive admin with filters and search
5. **Dashboard**: System statistics and quick overview
6. **Responsive UI**: Mobile-friendly Bootstrap interface

## Project Structure

```
management_system/
├── customers/          # Customer CRUD app
├── employees/          # Employee CRUD app
├── accounts/          # Authentication app
├── core/              # Home and dashboard
├── config/            # Django configuration
├── static/            # CSS, JavaScript files
├── templates/         # HTML templates
└── media/             # User uploads
```

## Database Models

### Customer
- name, email, phone, employee (FK), created_at, updated_at

### Employee
- name, role (MANAGER/SALES/SUPPORT/ADMIN), created_at, updated_at

## URLs Structure

```
/                              # Home page
/accounts/login/               # User login
/accounts/logout/              # User logout
/accounts/signup/              # User registration
/dashboard/                    # System dashboard (authenticated)
/customers/                    # Customer list
/customers/create/             # Create customer
/customers/<id>/update/        # Update customer
/customers/<id>/delete/        # Delete customer
/customers/<id>/detail/        # View customer
/employees/                    # Employee list
/employees/create/             # Create employee
/employees/<id>/update/        # Update employee
/employees/<id>/delete/        # Delete employee
/admin/                        # Django admin panel
```

## Development Workflow

1. **Setup**: Run `setup.bat` (Windows) or `setup.sh` (Linux/Mac)
2. **Development**: `python manage.py runserver`
3. **Migrations**: `python manage.py makemigrations && migrate`
4. **Admin**: Create superuser and access `/admin/`
5. **Testing**: `python manage.py test`
6. **Deployment**: Use Docker or Gunicorn

## Environment Configuration

Copy `.env.example` to `.env` and configure:
- SECRET_KEY (generate new for production)
- DEBUG (False in production)
- DATABASE settings (PostgreSQL for production)
- ALLOWED_HOSTS

## Deployment Options

1. **Docker**: Use provided `Dockerfile` and `docker-compose.yml`
2. **Gunicorn**: `gunicorn config.wsgi:application`
3. **Traditional**: `python manage.py runserver`

## Important Notes

- All code is in English as per requirements
- Uses Django best practices and industry standards
- Ready for PostgreSQL migration
- Includes security configurations for production
- Comprehensive admin interface with filters and search
- Authentication required for customer/employee management

## Git Workflow

- Use feature branches: `git checkout -b feature/description`
- Commit messages: `git commit -m "Clear description"`
- Push and create pull requests for code review

## Common Commands

```bash
# Install dependencies
pip install -r requirements.txt

# Create migrations
python manage.py makemigrations

# Apply migrations
python manage.py migrate

# Run development server
python manage.py runserver

# Create admin user
python manage.py createsuperuser

# Collect static files
python manage.py collectstatic

# Run tests
python manage.py test

# Shell access
python manage.py shell

# Docker build and run
docker-compose up --build
```

## Support & Maintenance

- Regular dependency updates
- Security patches applied immediately
- Database backups recommended for production
- Monitor logs for errors and performance
- Keep Python and dependencies current
