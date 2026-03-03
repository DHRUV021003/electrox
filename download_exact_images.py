import os
import django
import requests
from PIL import Image, ImageDraw, ImageFont
from io import BytesIO

os.environ.setdefault('DJANGO_SETTINGS_MODULE', 'croma_clone.settings')
django.setup()

from store.models import Product

# Create upload folder
os.makedirs('product_images_upload', exist_ok=True)

# Product-specific images from Unsplash with better matching
product_images = {
    # TVs - actual TV images
    'samsung-55-4k-smart-tv': 'https://images.unsplash.com/photo-1593784991095-a205069470b6?w=800&h=600&fit=crop&q=80',
    'lg-65-oled-tv': 'https://images.unsplash.com/photo-1593359677879-a4bb92f829d1?w=800&h=600&fit=crop&q=80',
    'sony-bravia-43-full-hd': 'https://images.unsplash.com/photo-1593359677879-a4bb92f829d1?w=800&h=600&fit=crop&q=80',
    
    # Laptops - actual laptop images
    'dell-xps-13': 'https://images.unsplash.com/photo-1496181133206-80ce9b88a853?w=800&h=600&fit=crop&q=80',
    'hp-pavilion-gaming': 'https://images.unsplash.com/photo-1603302576837-37561b2e2302?w=800&h=600&fit=crop&q=80',
    'macbook-air-m2': 'https://images.unsplash.com/photo-1517336714731-489689fd1ca8?w=800&h=600&fit=crop&q=80',
    
    # Smartphones - actual phone images
    'iphone-15-pro': 'https://images.unsplash.com/photo-1592286927505-2fd0d113e4e7?w=800&h=600&fit=crop&q=80',
    'samsung-galaxy-s24': 'https://images.unsplash.com/photo-1610945415295-d9bbf067e59c?w=800&h=600&fit=crop&q=80',
    'oneplus-12': 'https://images.unsplash.com/photo-1511707171634-5f897ff02aa9?w=800&h=600&fit=crop&q=80',
    
    # Headphones - actual headphone images
    'sony-wh-1000xm5': 'https://images.unsplash.com/photo-1505740420928-5e560c06d30e?w=800&h=600&fit=crop&q=80',
    'apple-airpods-pro': 'https://images.unsplash.com/photo-1606841837239-c5a1a4a07af7?w=800&h=600&fit=crop&q=80',
    'jbl-tune-510bt': 'https://images.unsplash.com/photo-1484704849700-f032a568e944?w=800&h=600&fit=crop&q=80',
    
    # Cameras - actual camera images
    'canon-eos-r6': 'https://images.unsplash.com/photo-1516035069371-29a1b244cc32?w=800&h=600&fit=crop&q=80',
    'gopro-hero-12': 'https://images.unsplash.com/photo-1519638399535-1b036603ac77?w=800&h=600&fit=crop&q=80',
    
    # Home Appliances - actual appliance images
    'samsung-5-star-refrigerator': 'https://images.unsplash.com/photo-1571175443880-49e1d25b2bc5?w=800&h=600&fit=crop&q=80',
    'lg-1-5-ton-ac': 'https://images.unsplash.com/photo-1585771724684-38269d6639fd?w=800&h=600&fit=crop&q=80',
}

print("=" * 70)
print("DOWNLOADING EXACT PRODUCT IMAGES")
print("=" * 70)
print("\nDownloading high-quality product images from Unsplash...")
print("This may take a minute...\n")

headers = {
    'User-Agent': 'Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36'
}

success_count = 0
failed = []

for slug, url in product_images.items():
    try:
        product = Product.objects.get(slug=slug)
        print(f"Downloading: {product.name}...", end=" ")
        
        response = requests.get(url, headers=headers, timeout=30)
        
        if response.status_code == 200:
            # Save to upload folder
            image_path = f'product_images_upload/{slug}.jpg'
            
            # Open and save image
            img = Image.open(BytesIO(response.content))
            img = img.convert('RGB')
            img.save(image_path, 'JPEG', quality=85)
            
            success_count += 1
            print("✓")
        else:
            print(f"✗ (HTTP {response.status_code})")
            failed.append(slug)
            
    except Exception as e:
        print(f"✗ Error: {str(e)}")
        failed.append(slug)

print("\n" + "=" * 70)
print(f"✅ Download Complete!")
print(f"   Successfully downloaded: {success_count}/{len(product_images)} images")
print(f"   Images saved to: product_images_upload/")

if failed:
    print(f"\n⚠ Failed to download {len(failed)} images:")
    for slug in failed:
        print(f"   - {slug}")

print("\n" + "=" * 70)
print("NEXT STEP: Run the upload script to add images to your website")
print("Command: python upload_local_images.py")
print("=" * 70)
