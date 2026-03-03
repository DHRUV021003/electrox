# Croma Clone - Django E-commerce

A minimal e-commerce platform inspired by Croma electronics store.

## Features

- Product catalog with categories
- Shopping cart functionality
- User authentication (register/login)
- Admin panel for managing products
- Responsive Bootstrap UI

## Setup

1. Install dependencies:
```bash
pip install -r requirements.txt
```

2. Run migrations:
```bash
python manage.py makemigrations
python manage.py migrate
```

3. Create superuser:
```bash
python manage.py createsuperuser
```

4. Run development server:
```bash
python manage.py runserver
```

5. Access the site at http://127.0.0.1:8000/
6. Access admin panel at http://127.0.0.1:8000/admin/

## Project Structure

- `store/` - Product catalog and categories
- `cart/` - Shopping cart functionality
- `accounts/` - User authentication
- `templates/` - HTML templates
- `croma_clone/` - Project settings

## Add Products

Login to admin panel and add categories and products to see the store in action.
