import os
import django

os.environ.setdefault('DJANGO_SETTINGS_MODULE', 'e_commers_store.settings')
django.setup()

from django.contrib.auth.models import User
from store.models import Product

# Create superuser if it doesn't exist
if not User.objects.filter(username='admin').exists():
    User.objects.create_superuser('admin', 'admin@example.com', 'admin')
    print("Superuser 'admin' created with password 'admin'")

# Create products
products = [
    {
        'name': 'Hover Boots V2',
        'description': 'Anti-gravity boots that let you float 5 inches off the ground. Perfect for space station commutes.',
        'price': '499.99',
        'stock': 15
    },
    {
        'name': 'Quantum Jacket',
        'description': 'A self-heating jacket that adapts to cosmic radiation and zero-kelvin temperatures.',
        'price': '899.00',
        'stock': 8
    },
    {
        'name': 'Neon Plasma Saber',
        'description': 'An elegant tool for a more civilized age. Cuts through asteroid rock like butter.',
        'price': '1250.00',
        'stock': 3
    },
    {
        'name': 'Zero-G Coffee Mug',
        'description': 'Keeps your liquids contained in zero gravity using magnetic surface tension fields.',
        'price': '45.00',
        'stock': 100
    },
    {
        'name': 'Holographic Navigator',
        'description': 'Projects a 3D star map directly into your visual cortex. Do not use while piloting.',
        'price': '299.99',
        'stock': 20
    },
    {
        'name': 'Dark Matter Drive Core',
        'description': 'Replacement drive core for class-C civilian spacecraft. Installation not included.',
        'price': '5500.00',
        'stock': 2
    }
]

for p_data in products:
    if not Product.objects.filter(name=p_data['name']).exists():
        Product.objects.create(**p_data)
        print(f"Created product: {p_data['name']}")

print("Database populated successfully.")
