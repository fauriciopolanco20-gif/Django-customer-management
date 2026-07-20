#!/bin/bash

# Customer Management System Setup Script
# This script sets up the Django project for development

echo "==================================="
echo "Django CRM System Setup"
echo "==================================="

# Create virtual environment
echo "Creating virtual environment..."
python -m venv venv
source venv/bin/activate

# Install dependencies
echo "Installing dependencies..."
pip install -r requirements.txt

# Create .env file if not exists
if [ ! -f .env ]; then
    echo "Creating .env file..."
    cp .env.example .env
fi

# Run migrations
echo "Running migrations..."
python manage.py makemigrations
python manage.py migrate

# Create superuser
echo "Creating superuser..."
python manage.py createsuperuser

# Collect static files
echo "Collecting static files..."
python manage.py collectstatic --noinput

echo "==================================="
echo "Setup Complete!"
echo "==================================="
echo "To start the development server, run:"
echo "source venv/bin/activate"
echo "python manage.py runserver"
echo "==================================="
