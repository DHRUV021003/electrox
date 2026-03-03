# How to Upload Your Local Images

## Method 1: Using Python Script (Recommended)

### Step 1: Prepare Your Images
Create a folder on your PC and add your product images with these exact names:

**TVs:**
- `samsung-55-4k-smart-tv.jpg`
- `lg-65-oled-tv.jpg`
- `sony-bravia-43-full-hd.jpg`

**Laptops:**
- `dell-xps-13.jpg`
- `hp-pavilion-gaming.jpg`
- `macbook-air-m2.jpg`

**Smartphones:**
- `iphone-15-pro.jpg`
- `samsung-galaxy-s24.jpg`
- `oneplus-12.jpg`

**Headphones:**
- `sony-wh-1000xm5.jpg`
- `apple-airpods-pro.jpg`
- `jbl-tune-510bt.jpg`

**Cameras:**
- `canon-eos-r6.jpg`
- `gopro-hero-12.jpg`

**Home Appliances:**
- `samsung-5-star-refrigerator.jpg`
- `lg-1-5-ton-ac.jpg`

### Step 2: Run the Upload Script
```bash
python upload_local_images.py
```

### Step 3: Enter Your Folder Path
When prompted, enter the full path to your images folder.

Example:
```
C:\Users\YourName\Desktop\product_images
```

The script will automatically:
- Find all matching images
- Copy them to the media folder
- Update the database
- Show you which images were uploaded successfully

---

## Method 2: Manual Upload via Admin Panel

1. Go to http://127.0.0.1:8000/admin/
2. Login with username: `admin`, password: `admin123`
3. Click on "Products"
4. Click on each product to edit
5. Click "Choose File" next to the Image field
6. Select your image
7. Click "Save"

Repeat for all 16 products.

---

## Method 3: Direct File Copy

1. Copy your images to: `media/products/`
2. Name them with the slugs listed above
3. Run this command:

```bash
python manage.py shell
```

Then paste:
```python
from store.models import Product
for p in Product.objects.all():
    p.image = f'products/{p.slug}.jpg'
    p.image_url = None
    p.save()
    print(f"Updated: {p.name}")
```

---

## Supported Image Formats
- .jpg / .jpeg
- .png
- .webp
- .gif

## Image Recommendations
- Size: 800x600 pixels or larger
- Format: JPG (best for photos)
- File size: Under 500KB for faster loading
- Quality: High resolution for product details

---

## Need Help?
Run the upload script and it will show you exactly which images are missing!
