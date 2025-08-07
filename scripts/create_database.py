#!/usr/bin/env python
"""
Script to create and migrate the database
"""
import os
import sys
import django

# Add the project directory to the Python path
sys.path.append(os.path.dirname(os.path.dirname(os.path.abspath(__file__))))

# Set up Django
os.environ.setdefault('DJANGO_SETTINGS_MODULE', 'store_api.settings')
django.setup()

from django.core.management import execute_from_command_line

def create_database():
    """Create database tables"""
    print("Creating database migrations...")
    execute_from_command_line(['manage.py', 'makemigrations'])
    
    print("Applying migrations...")
    execute_from_command_line(['manage.py', 'migrate'])
    
    print("Database created successfully!")

if __name__ == '__main__':
    create_database()
