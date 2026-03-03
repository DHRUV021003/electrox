import os
import django

os.environ.setdefault('DJANGO_SETTINGS_MODULE', 'croma_clone.settings')
django.setup()

from store.models import Category, Product

# Create Categories
categories_data = [
    {'name': 'Televisions', 'slug': 'televisions', 'description': 'Smart TVs, LED TVs, and more'},
    {'name': 'Laptops', 'slug': 'laptops', 'description': 'Gaming laptops, business laptops, ultrabooks'},
    {'name': 'Smartphones', 'slug': 'smartphones', 'description': 'Latest smartphones from top brands'},
    {'name': 'Headphones', 'slug': 'headphones', 'description': 'Wireless, wired, and gaming headphones'},
    {'name': 'Cameras', 'slug': 'cameras', 'description': 'DSLR, mirrorless, and action cameras'},
    {'name': 'Home Appliances', 'slug': 'home-appliances', 'description': 'Refrigerators, washing machines, ACs'},
]

print("Creating categories...")
for cat_data in categories_data:
    category, created = Category.objects.get_or_create(
        slug=cat_data['slug'],
        defaults={'name': cat_data['name'], 'description': cat_data['description']}
    )
    if created:
        print(f"✓ Created: {category.name}")
    else:
        print(f"- Already exists: {category.name}")

# Create Products
products_data = [
    # Televisions
    {'name': 'Samsung 55" 4K Smart TV', 'slug': 'samsung-55-4k-smart-tv', 'category': 'televisions', 
     'description': 'Crystal clear 4K display with smart features', 'price': 45999, 'stock': 15},
    {'name': 'LG 65" OLED TV', 'slug': 'lg-65-oled-tv', 'category': 'televisions',
     'description': 'Premium OLED display with stunning colors', 'price': 125999, 'stock': 8},
    {'name': 'Sony Bravia 43" Full HD', 'slug': 'sony-bravia-43-full-hd', 'category': 'televisions',
     'description': 'Full HD smart TV with Android OS', 'price': 32999, 'stock': 20},
    
    # Laptops
    {'name': 'Dell XPS 13', 'slug': 'dell-xps-13', 'category': 'laptops',
     'description': 'Ultra-portable laptop with Intel i7 processor', 'price': 89999, 'stock': 12},
    {'name': 'HP Pavilion Gaming', 'slug': 'hp-pavilion-gaming', 'category': 'laptops',
     'description': 'Gaming laptop with RTX 3050 graphics', 'price': 67999, 'stock': 10},
    {'name': 'MacBook Air M2', 'slug': 'macbook-air-m2', 'category': 'laptops',
     'description': 'Apple M2 chip with 8GB RAM', 'price': 114900, 'stock': 7},
    
    # Smartphones
    {'name': 'iPhone 15 Pro', 'slug': 'iphone-15-pro', 'category': 'smartphones',
     'description': 'Latest iPhone with A17 Pro chip', 'price': 134900, 'stock': 25},
    {'name': 'Samsung Galaxy S24', 'slug': 'samsung-galaxy-s24', 'category': 'smartphones',
     'description': 'Flagship Android phone with AI features', 'price': 79999, 'stock': 30},
    {'name': 'OnePlus 12', 'slug': 'oneplus-12', 'category': 'smartphones',
     'description': 'Fast charging flagship killer', 'price': 64999, 'stock': 18},
    
    # Headphones
    {'name': 'Sony WH-1000XM5', 'slug': 'sony-wh-1000xm5', 'category': 'headphones',
     'description': 'Premium noise cancelling headphones', 'price': 29990, 'stock': 22},
    {'name': 'Apple AirPods Pro', 'slug': 'apple-airpods-pro', 'category': 'headphones',
     'description': 'True wireless earbuds with ANC', 'price': 24900, 'stock': 35},
    {'name': 'JBL Tune 510BT', 'slug': 'jbl-tune-510bt', 'category': 'headphones',
     'description': 'Wireless on-ear headphones', 'price': 2999, 'stock': 50},
    
    # Cameras
    {'name': 'Canon EOS R6', 'slug': 'canon-eos-r6', 'category': 'cameras',
     'description': 'Full-frame mirrorless camera', 'price': 219999, 'stock': 5},
    {'name': 'GoPro Hero 12', 'slug': 'gopro-hero-12', 'category': 'cameras',
     'description': 'Action camera with 5.3K video', 'price': 44999, 'stock': 15},
    
    # Home Appliances
    {'name': 'Samsung 5-Star Refrigerator', 'slug': 'samsung-5-star-refrigerator', 'category': 'home-appliances',
     'description': '253L double door refrigerator', 'price': 28999, 'stock': 10},
    {'name': 'LG 1.5 Ton AC', 'slug': 'lg-1-5-ton-ac', 'category': 'home-appliances',
     'description': 'Split AC with inverter technology', 'price': 35999, 'stock': 12},
]

print("\nCreating products...")
for prod_data in products_data:
    category = Category.objects.get(slug=prod_data['category'])
    product, created = Product.objects.get_or_create(
        slug=prod_data['slug'],
        defaults={
            'name': prod_data['name'],
            'category': category,
            'description': prod_data['description'],
            'price': prod_data['price'],
            'stock': prod_data['stock'],
            'available': True
        }
    )
    if created:
        print(f"✓ Created: {product.name} - ₹{product.price}")
    else:
        print(f"- Already exists: {product.name}")

print("\n✅ Database populated successfully!")
print(f"Total Categories: {Category.objects.count()}")
print(f"Total Products: {Product.objects.count()}")
