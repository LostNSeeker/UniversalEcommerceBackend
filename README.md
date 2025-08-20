# Cosmetics Ecommerce Backend API

A FastAPI backend for a cosmetics ecommerce store specializing in lipstick and lipbalm products.

## Features

- **User Authentication**: JWT-based authentication with email verification
- **User Management**: Customer and admin roles with profile management
- **Product Management**: CRUD operations for cosmetics products
- **Shopping Cart**: Add, update, and remove items from cart
- **Order Management**: Create orders, track status, and payment processing
- **Email Notifications**: Order confirmations and password reset emails
- **Admin Panel**: Admin-only endpoints for managing users, products, and orders

## Tech Stack

- **Framework**: FastAPI
- **Database**: PostgreSQL
- **ORM**: SQLAlchemy
- **Authentication**: JWT with Passlib
- **Email**: SMTP with Python emails
- **Migrations**: Alembic
- **Documentation**: Auto-generated with FastAPI

## Project Structure

```
backend/
├── app/
│   ├── __init__.py
│   ├── main.py              # FastAPI application
│   ├── config.py            # Configuration settings
│   ├── database.py          # Database connection
│   ├── models.py            # SQLAlchemy models
│   ├── schemas.py           # Pydantic schemas
│   ├── auth.py              # Authentication utilities
│   ├── email_service.py     # Email functionality
│   └── routers/
│       ├── __init__.py
│       ├── auth.py          # Authentication endpoints
│       ├── users.py         # User management
│       ├── products.py      # Product management
│       ├── cart.py          # Shopping cart
│       └── orders.py        # Order management
├── alembic.ini              # Alembic configuration
├── requirements.txt         # Python dependencies
├── env.example              # Environment variables template
├── run.py                   # Server startup script
└── README.md               # This file
```

## Setup Instructions

### 1. Prerequisites

- Python 3.8+
- PostgreSQL database
- pip (Python package manager)

### 2. Clone and Setup

```bash
# Navigate to backend directory
cd backend

# Create virtual environment
python -m venv venv

# Activate virtual environment
# On Windows:
venv\Scripts\activate
# On macOS/Linux:
source venv/bin/activate

# Install dependencies
pip install -r requirements.txt
```

### 3. Database Setup

1. Create a PostgreSQL database:
```sql
CREATE DATABASE cosmetics_ecommerce;
```

2. Update the database URL in `env.example` and rename to `.env`:
```bash
cp env.example .env
```

3. Edit `.env` with your database credentials:
```env
DATABASE_URL=postgresql://username:password@localhost:5432/cosmetics_ecommerce
```

### 4. Environment Configuration

Create a `.env` file with the following variables:

```env
# Database Configuration
DATABASE_URL=postgresql://username:password@localhost:5432/cosmetics_ecommerce

# JWT Configuration
SECRET_KEY=your-secret-key-here-make-it-long-and-secure
ALGORITHM=HS256
ACCESS_TOKEN_EXPIRE_MINUTES=30

# Email Configuration
SMTP_SERVER=smtp.gmail.com
SMTP_PORT=587
SMTP_USERNAME=your-email@gmail.com
SMTP_PASSWORD=your-app-password
FROM_EMAIL=your-email@gmail.com

# Application Configuration
DEBUG=True
ALLOWED_HOSTS=localhost,127.0.0.1
CORS_ORIGINS=http://localhost:3000,http://localhost:5173
```

### 5. Run the Application

```bash
# Start the server
python run.py

# Or using uvicorn directly
uvicorn app.main:app --reload --host 0.0.0.0 --port 8000
```

The API will be available at:
- **API**: http://localhost:8000
- **Documentation**: http://localhost:8000/docs
- **ReDoc**: http://localhost:8000/redoc

## API Endpoints

### Authentication
- `POST /api/v1/auth/register` - Register new user
- `POST /api/v1/auth/login` - Login user
- `GET /api/v1/auth/verify-email` - Verify email address
- `POST /api/v1/auth/forgot-password` - Request password reset
- `POST /api/v1/auth/reset-password` - Reset password

### Users
- `GET /api/v1/users/me` - Get current user profile
- `PUT /api/v1/users/me` - Update current user profile
- `GET /api/v1/users/` - Get all users (admin only)
- `GET /api/v1/users/{user_id}` - Get user by ID (admin only)
- `PUT /api/v1/users/{user_id}/role` - Update user role (admin only)
- `DELETE /api/v1/users/{user_id}` - Delete user (admin only)

### Products
- `GET /api/v1/products/` - Get all products
- `GET /api/v1/products/{product_id}` - Get product by ID
- `POST /api/v1/products/` - Create product (admin only)
- `PUT /api/v1/products/{product_id}` - Update product (admin only)
- `DELETE /api/v1/products/{product_id}` - Delete product (admin only)
- `GET /api/v1/products/categories` - Get all categories
- `POST /api/v1/products/categories` - Create category (admin only)

### Cart
- `GET /api/v1/cart/` - Get cart items
- `POST /api/v1/cart/` - Add item to cart
- `PUT /api/v1/cart/{cart_item_id}` - Update cart item
- `DELETE /api/v1/cart/{cart_item_id}` - Remove item from cart
- `DELETE /api/v1/cart/` - Clear cart
- `GET /api/v1/cart/total` - Get cart total

### Orders
- `POST /api/v1/orders/` - Create order
- `GET /api/v1/orders/` - Get user orders
- `GET /api/v1/orders/{order_id}` - Get order by ID
- `GET /api/v1/orders/admin/all` - Get all orders (admin only)
- `PUT /api/v1/orders/admin/{order_id}` - Update order status (admin only)
- `GET /api/v1/orders/admin/{order_id}` - Get any order (admin only)

## Database Models

### Users
- Customer and admin roles
- Email verification
- Profile information

### Products
- Name, description, price
- Stock quantity
- Category association
- Active/inactive status

### Categories
- Name and description
- Associated products

### Cart Items
- User association
- Product and quantity
- Timestamps

### Orders
- User association
- Total amount
- Shipping address
- Payment method
- Order status

### Order Items
- Order association
- Product and quantity
- Price at time of purchase

## Authentication

The API uses JWT tokens for authentication. Include the token in the Authorization header:

```
Authorization: Bearer <your-jwt-token>
```

## Email Features

- Email verification for new registrations
- Password reset emails
- Order confirmation emails

## Admin Features

Admin users have access to:
- Manage all users
- Create, update, and delete products
- View and update all orders
- Manage product categories

## Development

### Running Tests
```bash
# Install test dependencies
pip install pytest pytest-asyncio httpx

# Run tests
pytest
```

### Database Migrations
```bash
# Initialize Alembic (first time only)
alembic init alembic

# Create a new migration
alembic revision --autogenerate -m "Description"

# Apply migrations
alembic upgrade head
```

### Code Formatting
```bash
# Install formatting tools
pip install black isort

# Format code
black .
isort .
```

## Deployment

1. Set up a production PostgreSQL database
2. Configure environment variables for production
3. Use a production ASGI server like Gunicorn with Uvicorn workers
4. Set up reverse proxy (nginx) for SSL termination
5. Configure proper CORS origins for production domains

## Contributing

1. Fork the repository
2. Create a feature branch
3. Make your changes
4. Add tests if applicable
5. Submit a pull request

## License

This project is licensed under the MIT License.
