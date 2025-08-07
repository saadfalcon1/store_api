# Django REST API for Online Store Order Management System

A comprehensive REST API for managing orders in an online store built with Django REST Framework.

## Features

### Customer Features
- User registration and JWT authentication
- Browse product catalog with filtering and search
- Shopping cart management
- Order placement and tracking
- Order history

### Admin Features
- Product management (CRUD operations)
- Category and tag management
- Order management and status updates
- User management
- Complete admin dashboard

## Technology Stack

- **Backend**: Django 4.x, Django REST Framework
- **Authentication**: JWT (Simple JWT)
- **Database**: SQLite3 (development), PostgreSQL (production)
- **Documentation**: drf-yasg (Swagger/OpenAPI)
- **Image Handling**: Pillow

## Installation

1. Clone the repository:
\`\`\`bash
git clone <repository-url>
cd django-store-api
\`\`\`

2. Create a virtual environment:
\`\`\`bash
python -m venv venv
source venv/bin/activate  # On Windows: venv\Scripts\activate
\`\`\`

3. Install dependencies:
\`\`\`bash
pip install -r requirements.txt
\`\`\`

4. Set up environment variables:
\`\`\`bash
cp .env.example .env
# Edit .env with your settings
\`\`\`

5. Run database setup script:
\`\`\`bash
python scripts/create_database.py
\`\`\`

6. Create a superuser:
\`\`\`bash
python scripts/create_superuser.py
\`\`\`

7. Seed sample data (optional):
\`\`\`bash
python scripts/seed_data.py
\`\`\`

8. Run the development server:
\`\`\`bash
python manage.py runserver
\`\`\`

## API Documentation

Once the server is running, you can access:

- **Swagger UI**: http://localhost:8000/api/docs/
- **ReDoc**: http://localhost:8000/api/redoc/
- **Admin Panel**: http://localhost:8000/admin/

## API Endpoints

### Authentication
- `POST /api/auth/register/` - User registration
- `POST /api/auth/login/` - User login
- `POST /api/auth/token/refresh/` - Refresh JWT token
- `GET/PUT /api/auth/profile/` - User profile
- `POST /api/auth/change-password/` - Change password

### Products
- `GET /api/products/` - List products (with filtering)
- `GET /api/products/{id}/` - Product details
- `POST /api/products/create/` - Create product (Admin)
- `PUT /api/products/{id}/update/` - Update product (Admin)
- `DELETE /api/products/{id}/delete/` - Delete product (Admin)

### Categories
- `GET /api/categories/` - List categories
- `POST /api/categories/` - Create category (Admin)
- `GET/PUT/DELETE /api/categories/{id}/` - Category details (Admin)

### Shopping Cart
- `GET /api/cart/` - Get cart
- `POST /api/cart/add/` - Add item to cart
- `PUT /api/cart/items/{id}/update/` - Update cart item
- `DELETE /api/cart/items/{id}/delete/` - Remove cart item
- `DELETE /api/cart/clear/` - Clear cart

### Orders
- `GET /api/orders/` - List user orders
- `POST /api/orders/create/` - Create order
- `GET /api/orders/{id}/` - Order details
- `GET /api/orders/admin/` - List all orders (Admin)
- `PUT /api/orders/admin/{id}/status/` - Update order status (Admin)

## Authentication

The API uses JWT (JSON Web Tokens) for authentication. Include the token in the Authorization header:

\`\`\`
Authorization: Bearer <your-jwt-token>
\`\`\`

## Filtering and Search

### Products
- Filter by category: `?category=1`
- Filter by tags: `?tags=1,2`
- Filter by price range: `?price_min=10&price_max=100`
- Search: `?search=smartphone`
- Sort: `?ordering=price` or `?ordering=-price`

### Orders
- Filter by status: `?status=processing`
- Search: `?search=john@example.com`

## Permissions

- **Anonymous users**: Can view products and categories
- **Authenticated users**: Can manage cart, place orders, view own orders
- **Admin users**: Full access to all endpoints

## Default Credentials

After running the setup scripts:

- **Admin**: admin@store.com / admin123
- **Customer**: customer@example.com / customer123

## Project Structure

\`\`\`
django-store-api/
├── store_api/          # Main project settings
├── users/              # User management app
├── products/           # Product catalog app
├── cart/               # Shopping cart app
├── orders/             # Order management app
├── scripts/            # Database setup scripts
├── media/              # Uploaded files
├── requirements.txt    # Python dependencies
└── README.md          # This file
\`\`\`
