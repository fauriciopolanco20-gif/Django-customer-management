@echo off
REM Customer Management System Setup Script for Windows
REM This script sets up the Django project for development

echo ===================================
echo Django CRM System Setup
echo ===================================

REM Create virtual environment
echo Creating virtual environment...
python -m venv venv
call venv\Scripts\activate.bat

REM Install dependencies
echo Installing dependencies...
pip install -r requirements.txt

REM Create .env file if not exists
if not exist .env (
    echo Creating .env file...
    copy .env.example .env
)

REM Run migrations
echo Running migrations...
python manage.py makemigrations
python manage.py migrate

REM Create superuser
echo Creating superuser...
python manage.py createsuperuser

REM Collect static files
echo Collecting static files...
python manage.py collectstatic --noinput

echo ===================================
echo Setup Complete!
echo ===================================
echo To start the development server, run:
echo venv\Scripts\activate.bat
echo python manage.py runserver
echo ===================================
pause
