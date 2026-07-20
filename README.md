# Django Customer Management System

A production-ready Customer Relationship Management (CRM) system built with Django, designed for small businesses to manage customers and employee assignments efficiently.

## Features

- **Customer Management**: Full CRUD operations for managing customers
- **Employee Management**: Track employees and their assigned customers
- **Authentication System**: Secure login/logout and user registration
- **Admin Interface**: Comprehensive Django admin with filters and search functionality
- **Dashboard**: System statistics and quick overview
- **Bootstrap UI**: Clean, responsive user interface
- **Database Support**: SQLite (default) with easy migration to PostgreSQL
- **Deployment Ready**: Configuration for production deployment

## Requirements

- Python 3.8+
- Django 4.2+
- PostgreSQL (optional, SQLite by default)

## Installation

### 1. Clone the Repository

```bash
git clone <repository-url>
cd management_system
```

### 2. Create Virtual Environment

```bash
python -m venv venv
source venv/bin/activate  # On Windows: venv\Scripts\activate
```

### 3. Install Dependencies

```bash
pip install -r requirements.txt
```

### 4. Configure Environment Variables

```bash
cp .env.example .env
```

Edit `.env` file with your configuration:
- Set `SECRET_KEY` to a secure random key
- Set `DEBUG=False` for production
- Configure database settings if using PostgreSQL

### 5. Run Migrations

```bash
python manage.py makemigrations
python manage.py migrate
```

### 6. Create Superuser

```bash
python manage.py createsuperuser
```

### 7. Run Development Server

```bash
python manage.py runserver
```

Visit `http://localhost:8000` in your browser.

## Project Structure

```
management_system/
├── customers/           # Customer management app
│   ├── models.py       # Customer model
│   ├── views.py        # CRUD views
│   ├── forms.py        # Customer forms
│   ├── urls.py         # Customer URLs
│   ├── admin.py        # Admin configuration
│   └── templates/      # Customer templates
├── employees/          # Employee management app
│   ├── models.py       # Employee model
│   ├── views.py        # CRUD views
│   ├── forms.py        # Employee forms
│   ├── urls.py         # Employee URLs
│   ├── admin.py        # Admin configuration
│   └── templates/      # Employee templates
├── accounts/           # Authentication app
│   ├── views.py        # Login/Logout/SignUp views
│   ├── forms.py        # Authentication forms
│   ├── urls.py         # Auth URLs
│   └── templates/      # Auth templates
├── core/              # Core app (home, dashboard)
│   ├── views.py       # Home and dashboard views
│   ├── urls.py        # Core URLs
│   └── templates/     # Base and core templates
├── config/            # Project configuration
│   ├── settings.py    # Django settings
│   ├── urls.py        # Main URL router
│   ├── wsgi.py        # WSGI configuration
│   └── asgi.py        # ASGI configuration
├── static/            # Static files (CSS, JS)
├── media/             # User uploaded files
├── manage.py          # Django management script
├── requirements.txt   # Python dependencies
└── .env.example       # Environment variables example
```

## Usage

### Access the Application

- **Home**: `http://localhost:8000/`
- **Dashboard**: `http://localhost:8000/dashboard/`
- **Customers**: `http://localhost:8000/customers/`
- **Employees**: `http://localhost:8000/employees/`
- **Admin Panel**: `http://localhost:8000/admin/`

### User Operations

1. **Create Account**: Sign up at `/accounts/signup/`
2. **Login**: Login at `/accounts/login/`
3. **Manage Customers**: Create, read, update, delete customers
4. **Manage Employees**: Create, read, update, delete employees
5. **Admin Access**: Login with superuser account at `/admin/`

## Models

### Customer Model
- **name**: Customer name (required)
- **email**: Email address (unique)
- **phone**: Phone number
- **employee**: ForeignKey to Employee (optional)
- **created_at**: Creation timestamp
- **updated_at**: Last update timestamp

### Employee Model
- **name**: Employee name (required)
- **role**: Job role (MANAGER, SALES, SUPPORT, ADMIN)
- **created_at**: Creation timestamp
- **updated_at**: Last update timestamp

## Database Migration to PostgreSQL

To switch from SQLite to PostgreSQL:

1. Install PostgreSQL driver:
```bash
pip install psycopg2-binary
```

2. Update `.env`:
```
DB_ENGINE=django.db.backends.postgresql
DB_NAME=customer_management
DB_USER=postgres
DB_PASSWORD=your_password
DB_HOST=localhost
DB_PORT=5432
```

3. Run migrations:
```bash
python manage.py migrate
```

## Deployment

### Using Gunicorn

```bash
pip install gunicorn
gunicorn config.wsgi:application --bind 0.0.0.0:8000
```

### Using Docker

A `Dockerfile` is included for containerized deployment:

```bash
docker build -t crm-system .
docker run -p 8000:8000 crm-system
```

### Production Checklist

- [ ] Set `DEBUG=False` in `.env`
- [ ] Generate a strong `SECRET_KEY`
- [ ] Configure `ALLOWED_HOSTS`
- [ ] Set up HTTPS/SSL
- [ ] Use PostgreSQL instead of SQLite
- [ ] Configure static file serving
- [ ] Set up email backend for notifications
- [ ] Enable CSRF protection
- [ ] Configure CORS if needed
- [ ] Set up monitoring and logging
- [ ] Regular database backups

## Admin Features

### Customer Admin
- List display: Name, Email, Phone, Employee, Created Date
- Search by: Name, Email, Phone
- Filter by: Creation Date, Employee, Update Date
- Readonly fields: Creation and update timestamps

### Employee Admin
- List display: Name, Role, Customer Count, Created Date
- Search by: Name, Role
- Filter by: Role, Creation Date
- Statistics: Customer count display

## Git Workflow

```bash
# Create feature branch
git checkout -b feature/customer-management

# Make changes and commit
git add .
git commit -m "Add customer management features"

# Push to remote
git push origin feature/customer-management

# Create pull request
# After review and merge, delete feature branch
```

## Testing

Run tests:
```bash
python manage.py test
```

## Troubleshooting

### Database Errors
- Ensure database credentials in `.env` are correct
- Run `python manage.py migrate` if migrations are pending

### Static Files Not Loading
- Run `python manage.py collectstatic`
- Check `STATIC_ROOT` and `STATICFILES_DIRS` in `settings.py`

### Permission Denied Errors
- Ensure user is logged in for protected views
- Check user permissions in admin panel

## Security Notes

- Never commit `.env` file to version control
- Regenerate `SECRET_KEY` before deploying
- Use strong passwords for superuser accounts
- Enable HTTPS in production
- Keep dependencies updated: `pip list --outdated`

## License

This project is provided as-is for educational and commercial use.

## Support

For issues or questions, please contact the development team or open an issue in the repository.

## Version

**Version 1.0.0** - Initial Release (2024)
