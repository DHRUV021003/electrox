import os
import django
import shutil

os.environ.setdefault('DJANGO_SETTINGS_MODULE', 'croma_clone.settings')
django.setup()

from store.models import Product
from django.core.files import File

print("=" * 60)
print("UPLOAD LOCAL IMAGES TO PRODUCTS")
print("=" * 60)

# Create media/products directory if it doesn't exist
os.makedirs('media/products', exist_ok=True)

print("\nInstructions:")
print("1. Place your product images in a folder on your PC")
print("2. Name them according to product slugs (see list below)")
print("3. Enter the folder path when prompted")
print("\nProduct slug names (use these as image filenames):")
print("-" * 60)

products = Product.objects.all().order_by('category__name', 'name')
for product in products:
    print(f"  {product.slug}.jpg  ->  {product.name}")

print("-" * 60)
print("\nExample: If you have an image for 'iPhone 15 Pro',")
print("         name it: iphone-15-pro.jpg")
print("\n" + "=" * 60)

# Get folder path from user
folder_path = input("\nEnter the full path to your images folder: ").strip().strip('"')

if not os.path.exists(folder_path):
    print(f"\n❌ Error: Folder not found: {folder_path}")
    exit()

print(f"\n✓ Folder found: {folder_path}")
print("\nSearching for images...\n")

# Supported image formats
image_extensions = ['.jpg', '.jpeg', '.png', '.webp', '.gif']

uploaded_count = 0
not_found = []

for product in products:
    found = False
    
    # Try different extensions
    for ext in image_extensions:
        image_filename = f"{product.slug}{ext}"
        image_path = os.path.join(folder_path, image_filename)
        
        if os.path.exists(image_path):
            try:
                # Copy to media/products
                dest_path = f'media/products/{product.slug}{ext}'
                shutil.copy2(image_path, dest_path)
                
                # Update product
                with open(dest_path, 'rb') as f:
                    product.image.save(f'{product.slug}{ext}', File(f), save=True)
                
                # Clear external URL
                product.image_url = None
                product.save()
                
                print(f"✓ Uploaded: {product.name} ({image_filename})")
                uploaded_count += 1
                found = True
                break
            except Exception as e:
                print(f"✗ Error uploading {product.name}: {str(e)}")
    
    if not found:
        not_found.append(product.slug)

print("\n" + "=" * 60)
print(f"✅ Upload Complete!")
print(f"   Successfully uploaded: {uploaded_count}/{products.count()} images")

if not_found:
    print(f"\n⚠ Images not found for {len(not_found)} products:")
    for slug in not_found:
        print(f"   - {slug}.jpg (or .png, .jpeg, etc.)")
    print("\n   Tip: Make sure image filenames match the slugs exactly!")

print("=" * 60)
