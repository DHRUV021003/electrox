import os
import django
import shutil

os.environ.setdefault('DJANGO_SETTINGS_MODULE', 'croma_clone.settings')
django.setup()

from store.models import Product
from django.core.files import File

print("=" * 60)
print("AUTO-UPLOADING PRODUCT IMAGES")
print("=" * 60)

# Use the product_images_upload folder
folder_path = 'product_images_upload'

if not os.path.exists(folder_path):
    print(f"\n❌ Error: Folder not found: {folder_path}")
    exit()

print(f"\n✓ Using folder: {folder_path}")
print("\nUploading images...\n")

# Create media/products directory
os.makedirs('media/products', exist_ok=True)

# Supported image formats
image_extensions = ['.jpg', '.jpeg', '.png', '.webp', '.gif']

uploaded_count = 0
not_found = []

products = Product.objects.all()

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
                
                print(f"✓ {product.name}")
                uploaded_count += 1
                found = True
                break
            except Exception as e:
                print(f"✗ Error: {product.name} - {str(e)}")
    
    if not found:
        not_found.append(product.slug)

print("\n" + "=" * 60)
print(f"✅ Upload Complete!")
print(f"   Successfully uploaded: {uploaded_count}/{products.count()} images")

if not_found:
    print(f"\n⚠ Images not found for {len(not_found)} products:")
    for slug in not_found:
        print(f"   - {slug}")

print("=" * 60)
print("\n🎉 All images are now on your website!")
print("   Refresh your browser to see them!")
print("=" * 60)
