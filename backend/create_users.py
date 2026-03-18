"""
create_users.py - Create default users for testing
Usage: python create_users.py
"""
from pymongo import MongoClient
import hashlib

def hash_password(password):
    return hashlib.sha256(password.encode()).hexdigest()

client = MongoClient("mongodb://127.0.0.1:27017/")
db = client["smart_pmpml"]
users = db["users"]

# Clear existing users
users.delete_many({})

# Create default users
default_users = [
    {
        "username": "customer1",
        "password": hash_password("customer123"),
        "name": "Rahul Sharma",
        "email": "rahul@example.com",
        "phone": "9876543210",
        "role": "customer",
        "created_at": "2024-01-01T00:00:00"
    },
    {
        "username": "admin",
        "password": hash_password("admin123"),
        "name": "Admin User",
        "email": "admin@pmpml.com",
        "phone": "9876543211",
        "role": "admin",
        "created_at": "2024-01-01T00:00:00"
    },
    {
        "username": "conductor1",
        "password": hash_password("conductor123"),
        "name": "Suresh Patil",
        "email": "suresh@pmpml.com",
        "phone": "9876543212",
        "role": "conductor",
        "bus_number": "4",
        "created_at": "2024-01-01T00:00:00"
    },
    {
        "username": "conductor2",
        "password": hash_password("conductor123"),
        "name": "Vijay Deshmukh",
        "email": "vijay@pmpml.com",
        "phone": "9876543213",
        "role": "conductor",
        "bus_number": "105",
        "created_at": "2024-01-01T00:00:00"
    }
]

users.insert_many(default_users)

print("✅ Created default users:")
print("\n📱 CUSTOMER LOGIN:")
print("   Username: customer1")
print("   Password: customer123")
print("\n👨‍💼 ADMIN LOGIN:")
print("   Username: admin")
print("   Password: admin123")
print("\n🎫 CONDUCTOR LOGIN:")
print("   Username: conductor1 (Bus 4)")
print("   Password: conductor123")
print("\n   Username: conductor2 (Bus 105)")
print("   Password: conductor123")
print("\n✅ Users created successfully!")