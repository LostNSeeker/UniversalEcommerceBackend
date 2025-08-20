#!/usr/bin/env python3
"""
Simple API test script to verify the backend is working correctly.
"""

import requests
import json

BASE_URL = "http://localhost:8000/api/v1"

def test_health_check():
    """Test the health check endpoint."""
    print("🔍 Testing health check...")
    try:
        response = requests.get("http://localhost:8000/health")
        if response.status_code == 200:
            print("✅ Health check passed")
            return True
        else:
            print(f"❌ Health check failed: {response.status_code}")
            return False
    except requests.exceptions.ConnectionError:
        print("❌ Could not connect to server. Make sure the server is running.")
        return False

def test_products_endpoint():
    """Test the products endpoint."""
    print("\n🔍 Testing products endpoint...")
    try:
        response = requests.get(f"{BASE_URL}/products/")
        if response.status_code == 200:
            products = response.json()
            print(f"✅ Products endpoint working. Found {len(products)} products")
            return True
        else:
            print(f"❌ Products endpoint failed: {response.status_code}")
            return False
    except Exception as e:
        print(f"❌ Products endpoint error: {e}")
        return False

def test_categories_endpoint():
    """Test the categories endpoint."""
    print("\n🔍 Testing categories endpoint...")
    try:
        response = requests.get(f"{BASE_URL}/products/categories")
        if response.status_code == 200:
            categories = response.json()
            print(f"✅ Categories endpoint working. Found {len(categories)} categories")
            for category in categories:
                print(f"   - {category['name']}: {category['description']}")
            return True
        else:
            print(f"❌ Categories endpoint failed: {response.status_code}")
            return False
    except Exception as e:
        print(f"❌ Categories endpoint error: {e}")
        return False

def test_admin_login():
    """Test admin login."""
    print("\n🔍 Testing admin login...")
    try:
        login_data = {
            "username": "admin@cosmetics.com",
            "password": "admin123"
        }
        response = requests.post(f"{BASE_URL}/auth/login", data=login_data)
        if response.status_code == 200:
            token_data = response.json()
            print("✅ Admin login successful")
            print(f"   Token type: {token_data['token_type']}")
            return token_data['access_token']
        else:
            print(f"❌ Admin login failed: {response.status_code}")
            print(f"   Response: {response.text}")
            return None
    except Exception as e:
        print(f"❌ Admin login error: {e}")
        return None

def test_protected_endpoint(token):
    """Test a protected endpoint with the admin token."""
    if not token:
        print("❌ No token available for protected endpoint test")
        return False
    
    print("\n🔍 Testing protected endpoint (admin users)...")
    try:
        headers = {"Authorization": f"Bearer {token}"}
        response = requests.get(f"{BASE_URL}/users/", headers=headers)
        if response.status_code == 200:
            users = response.json()
            print(f"✅ Protected endpoint working. Found {len(users)} users")
            return True
        else:
            print(f"❌ Protected endpoint failed: {response.status_code}")
            return False
    except Exception as e:
        print(f"❌ Protected endpoint error: {e}")
        return False

def main():
    """Run all tests."""
    print("🧪 Starting API Tests...")
    print("=" * 50)
    
    # Test health check
    if not test_health_check():
        print("\n❌ Server is not running. Please start the server first.")
        return
    
    # Test public endpoints
    test_products_endpoint()
    test_categories_endpoint()
    
    # Test authentication
    token = test_admin_login()
    if token:
        test_protected_endpoint(token)
    
    print("\n" + "=" * 50)
    print("🎉 API testing completed!")
    print("\n📖 You can view the full API documentation at:")
    print("   http://localhost:8000/docs")
    print("\n🔗 API endpoints are available at:")
    print("   http://localhost:8000/api/v1/")

if __name__ == "__main__":
    main()
