# Croma Clone - Project Structure

## Essential Files

### Root Directory
- `manage.py` - Django management script
- `requirements.txt` - Python dependencies
- `db.sqlite3` - Database file
- `.gitignore` - Git ignore rules
- `README.md` - Project documentation
- `populate_data.py` - Script to populate sample products (already run)
- `upload_local_images.py` - Script to upload your local images
- `UPLOAD_IMAGES_GUIDE.md` - Guide for uploading images

### Django Apps
- `croma_clone/` - Main project settings
  - `settings.py` - Project configuration
  - `urls.py` - Main URL routing
  - `wsgi.py` - WSGI configuration
  - `asgi.py` - ASGI configuration

- `store/` - Product catalog app
  - `models.py` - Product and Category models
  - `views.py` - View functions
  - `urls.py` - Store URL patterns
  - `admin.py` - Admin configuration
  - `apps.py` - App configuration
  - `migrations/` - Database migrations

- `cart/` - Shopping cart app
  - `cart.py` - Cart logic
  - `views.py` - Cart views
  - `urls.py` - Cart URL patterns
  - `context_processors.py` - Cart context
  - `models.py` - Cart models (empty)
  - `admin.py` - Admin configuration
  - `apps.py` - App configuration

- `accounts/` - User authentication app
  - `views.py` - Auth views
  - `urls.py` - Auth URL patterns
  - `models.py` - User models (uses Django default)
  - `admin.py` - Admin configuration
  - `apps.py` - App configuration

### Templates
- `templates/base.html` - Base template with navbar and footer
- `templates/store/home.html` - Homepage
- `templates/store/product_list.html` - Product listing
- `templates/store/product_detail.html` - Product details
- `templates/cart/detail.html` - Shopping cart
- `templates/accounts/login.html` - Login page
- `templates/accounts/register.html` - Registration page

### Media Files
- `media/products/` - Product images folder

## How to Use

### Start the Server
```bash
python manage.py runserver
```

### Access the Site
- Homepage: http://127.0.0.1:8000/
- Admin Panel: http://127.0.0.1:8000/admin/
  - Username: admin
  - Password: admin123

### Upload Your Images
```bash
python upload_local_images.py
```

### Add More Products
Edit `populate_data.py` and run:
```bash
python populate_data.py
```

## Database Info
- 6 Categories
- 16 Products
- 1 Admin User

## Features
✅ Product catalog with categories
✅ Shopping cart
✅ User authentication
✅ Admin panel
✅ Responsive design
✅ Croma-inspired UI
