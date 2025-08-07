import os
import sys
import django

sys.path.append(os.path.dirname(os.path.dirname(os.path.abspath(__file__))))

os.environ.setdefault('DJANGO_SETTINGS_MODULE', 'store_api.settings')
django.setup()

from django.contrib.auth import get_user_model

User = get_user_model()


def create_superuser():
    if not User.objects.filter(email='admin@store.com').exists():
        user = User.objects.create_user(
            email='admin@store.com',
            username='admin',
            first_name='Admin',
            last_name='User',
            password='admin123',
            is_admin=True,
            is_staff=True,
            is_superuser=True
        )
        print(f"Superuser created: {user.email}")
    else:
        print("Superuser already exists")


if __name__ == '__main__':
    create_superuser()
