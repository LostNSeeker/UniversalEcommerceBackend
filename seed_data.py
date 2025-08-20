#!/usr/bin/env python3
"""
Database seeding script for cosmetics ecommerce store.
This script creates initial categories and sample products.
"""

import asyncio
from sqlalchemy.orm import Session
from app.database import SessionLocal, engine
from app.models import Base, Category, Product, User, UserRole
from app.auth import get_password_hash

def create_tables():
    """Create all database tables."""
    Base.metadata.create_all(bind=engine)

def seed_categories(db: Session):
    """Seed categories for cosmetics."""
    categories_data = [
        {
            "name": "Lipstick",
            "description": "Long-lasting, vibrant lip colors for every occasion"
        },
        {
            "name": "Lip Balm",
            "description": "Moisturizing and protective lip care products"
        }
    ]
    
    for category_data in categories_data:
        existing = db.query(Category).filter(Category.name == category_data["name"]).first()
        if not existing:
            category = Category(**category_data)
            db.add(category)
            print(f"Created category: {category_data['name']}")
    
    db.commit()

def seed_products(db: Session):
    """Seed sample products."""
    # Get category IDs
    lipstick_category = db.query(Category).filter(Category.name == "Lipstick").first()
    lipbalm_category = db.query(Category).filter(Category.name == "Lip Balm").first()
    
    if not lipstick_category or not lipbalm_category:
        print("Categories not found. Please run seed_categories first.")
        return
    
    products_data = [
        # Lipsticks
        {
            "name": "Classic Red Matte Lipstick",
            "description": "A timeless red matte lipstick that provides long-lasting color and a sophisticated finish. Perfect for special occasions and everyday glamour.",
            "price": 24.99,
            "stock_quantity": 50,
            "image_url": "https://images.unsplash.com/photo-1586495777744-4413f21062fa?w=400",
            "category_id": lipstick_category.id
        },
        {
            "name": "Nude Rose Lipstick",
            "description": "A beautiful nude rose shade that complements all skin tones. Creamy formula for comfortable wear throughout the day.",
            "price": 22.99,
            "stock_quantity": 45,
            "image_url": "https://images.unsplash.com/photo-1586495777744-4413f21062fa?w=400",
            "category_id": lipstick_category.id
        },
        {
            "name": "Bold Berry Lipstick",
            "description": "Rich berry shade with a satin finish. Provides intense color payoff and stays put for hours without drying your lips.",
            "price": 26.99,
            "stock_quantity": 35,
            "image_url": "https://images.unsplash.com/photo-1586495777744-4413f21062fa?w=400",
            "category_id": lipstick_category.id
        },
        {
            "name": "Coral Sunset Lipstick",
            "description": "Vibrant coral shade perfect for summer days. Lightweight formula with a subtle shimmer for a fresh, youthful look.",
            "price": 23.99,
            "stock_quantity": 40,
            "image_url": "https://images.unsplash.com/photo-1586495777744-4413f21062fa?w=400",
            "category_id": lipstick_category.id
        },
        {
            "name": "Deep Plum Lipstick",
            "description": "Sophisticated deep plum shade for evening events. Matte finish with excellent staying power and rich pigmentation.",
            "price": 27.99,
            "stock_quantity": 30,
            "image_url": "https://images.unsplash.com/photo-1586495777744-4413f21062fa?w=400",
            "category_id": lipstick_category.id
        },
        
        # Lip Balms
        {
            "name": "Hydrating Coconut Lip Balm",
            "description": "Ultra-moisturizing lip balm with natural coconut oil. Provides long-lasting hydration and a subtle coconut scent.",
            "price": 8.99,
            "stock_quantity": 100,
            "image_url": "https://images.unsplash.com/photo-1556228720-195a672e8a03?w=400",
            "category_id": lipbalm_category.id
        },
        {
            "name": "SPF 15 Sun Protection Lip Balm",
            "description": "Protective lip balm with SPF 15 to shield your lips from harmful UV rays. Perfect for outdoor activities and daily use.",
            "price": 12.99,
            "stock_quantity": 75,
            "image_url": "https://images.unsplash.com/photo-1556228720-195a672e8a03?w=400",
            "category_id": lipbalm_category.id
        },
        {
            "name": "Vanilla Mint Lip Balm",
            "description": "Refreshing vanilla mint lip balm that soothes and moisturizes. Provides a cooling sensation and pleasant taste.",
            "price": 9.99,
            "stock_quantity": 80,
            "image_url": "https://images.unsplash.com/photo-1556228720-195a672e8a03?w=400",
            "category_id": lipbalm_category.id
        },
        {
            "name": "Overnight Repair Lip Balm",
            "description": "Intensive overnight lip treatment that repairs and rejuvenates dry, chapped lips while you sleep.",
            "price": 14.99,
            "stock_quantity": 60,
            "image_url": "https://images.unsplash.com/photo-1556228720-195a672e8a03?w=400",
            "category_id": lipbalm_category.id
        },
        {
            "name": "Tinted Rose Lip Balm",
            "description": "Lightly tinted lip balm with a natural rose color. Provides both hydration and a subtle hint of color.",
            "price": 11.99,
            "stock_quantity": 70,
            "image_url": "https://images.unsplash.com/photo-1556228720-195a672e8a03?w=400",
            "category_id": lipbalm_category.id
        }
    ]
    
    for product_data in products_data:
        existing = db.query(Product).filter(Product.name == product_data["name"]).first()
        if not existing:
            product = Product(**product_data)
            db.add(product)
            print(f"Created product: {product_data['name']}")
    
    db.commit()

def seed_admin_user(db: Session):
    """Create an admin user for testing."""
    admin_data = {
        "email": "admin@cosmetics.com",
        "username": "admin",
        "hashed_password": get_password_hash("admin123"),
        "first_name": "Admin",
        "last_name": "User",
        "role": UserRole.ADMIN,
        "is_verified": True
    }
    
    existing_admin = db.query(User).filter(User.email == admin_data["email"]).first()
    if not existing_admin:
        admin_user = User(**admin_data)
        db.add(admin_user)
        db.commit()
        print("Created admin user: admin@cosmetics.com / admin123")
    else:
        print("Admin user already exists")

def seed_customer_user(db: Session):
    """Create a customer user for testing."""
    customer_data = {
        "email": "customer@example.com",
        "username": "customer",
        "hashed_password": get_password_hash("customer123"),
        "first_name": "John",
        "last_name": "Doe",
        "role": UserRole.CUSTOMER,
        "is_verified": True
    }
    
    existing_customer = db.query(User).filter(User.email == customer_data["email"]).first()
    if not existing_customer:
        customer_user = User(**customer_data)
        db.add(customer_user)
        db.commit()
        print("Created customer user: customer@example.com / customer123")
    else:
        print("Customer user already exists")

def main():
    """Main seeding function."""
    print("Starting database seeding...")
    
    # Create tables
    create_tables()
    print("Database tables created.")
    
    # Get database session
    db = SessionLocal()
    
    try:
        # Seed categories
        print("\nSeeding categories...")
        seed_categories(db)
        
        # Seed products
        print("\nSeeding products...")
        seed_products(db)
        
        # Seed admin user
        print("\nSeeding admin user...")
        seed_admin_user(db)
        
        # Seed customer user
        print("\nSeeding customer user...")
        seed_customer_user(db)
        
        print("\nDatabase seeding completed successfully!")
        print("\nAdmin credentials:")
        print("Email: admin@cosmetics.com")
        print("Password: admin123")
        print("\nCustomer credentials:")
        print("Email: customer@example.com")
        print("Password: customer123")
        
    except Exception as e:
        print(f"Error during seeding: {e}")
        db.rollback()
    finally:
        db.close()

if __name__ == "__main__":
    main()
