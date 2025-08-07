import os
import sys
import django
from decimal import Decimal

sys.path.append(os.path.dirname(os.path.dirname(os.path.abspath(__file__))))

# Set up Django
os.environ.setdefault('DJANGO_SETTINGS_MODULE', 'store_api.settings')
django.setup()

from django.contrib.auth import get_user_model
from products.models import Category, Tag, Product
from cart.models import Cart, CartItem

User = get_user_model()


def seed_data():
    if not User.objects.filter(email='customer@example.com').exists():
        customer = User.objects.create_user(
            email='customer@example.com',
            username='customer',
            first_name='John',
            last_name='Doe',
            password='customer123',
            phone='+1234567890'
        )
        print(f"Customer created: {customer.email}")

    # Create categories
    categories_data = [
        {'name': 'Electronics', 'description': 'Electronic devices and gadgets'},
        {'name': 'Clothing', 'description': 'Fashion and apparel'},
        {'name': 'Books', 'description': 'Books and literature'},
        {'name': 'Home & Garden', 'description': 'Home improvement and gardening'},
        {'name': 'Sports', 'description': 'Sports equipment and accessories'},
    ]

    for cat_data in categories_data:
        category, created = Category.objects.get_or_create(
            name=cat_data['name'],
            defaults={'description': cat_data['description']}
        )
        if created:
            print(f"Category created: {category.name}")

    # Create tags
    tags_data = [
        {'name': 'New', 'color': '#28a745'},
        {'name': 'Sale', 'color': '#dc3545'},
        {'name': 'Popular', 'color': '#ffc107'},
        {'name': 'Limited', 'color': '#6f42c1'},
        {'name': 'Premium', 'color': '#fd7e14'},
    ]

    for tag_data in tags_data:
        tag, created = Tag.objects.get_or_create(
            name=tag_data['name'],
            defaults={'color': tag_data['color']}
        )
        if created:
            print(f"Tag created: {tag.name}")

    # Create products
    electronics = Category.objects.get(name='Electronics')
    clothing = Category.objects.get(name='Clothing')
    books = Category.objects.get(name='Books')

    new_tag = Tag.objects.get(name='New')
    sale_tag = Tag.objects.get(name='Sale')
    popular_tag = Tag.objects.get(name='Popular')

    products_data = [
        {
            'name': 'Smartphone Pro Max',
            'description': 'Latest smartphone with advanced features',
            'price': Decimal('999.99'),
            'category': electronics,
            'stock_quantity': 50,
            'tags': [new_tag, popular_tag]
        },
        {
            'name': 'Wireless Headphones',
            'description': 'High-quality wireless headphones with noise cancellation',
            'price': Decimal('199.99'),
            'category': electronics,
            'stock_quantity': 100,
            'tags': [popular_tag]
        },
        {
            'name': 'Cotton T-Shirt',
            'description': 'Comfortable cotton t-shirt in various colors',
            'price': Decimal('29.99'),
            'category': clothing,
            'stock_quantity': 200,
            'tags': [sale_tag]
        },
        {
            'name': 'Programming Book',
            'description': 'Learn programming with this comprehensive guide',
            'price': Decimal('49.99'),
            'category': books,
            'stock_quantity': 75,
            'tags': [new_tag]
        },
        {
            'name': 'Laptop Stand',
            'description': 'Ergonomic laptop stand for better posture',
            'price': Decimal('79.99'),
            'category': electronics,
            'stock_quantity': 30,
            'tags': [popular_tag]
        },
    ]

    for product_data in products_data:
        tags = product_data.pop('tags', [])
        product, created = Product.objects.get_or_create(
            name=product_data['name'],
            defaults=product_data
        )
        if created:
            product.tags.set(tags)
            print(f"Product created: {product.name}")

    print("Sample data seeded successfully!")


if __name__ == '__main__':
    seed_data()
