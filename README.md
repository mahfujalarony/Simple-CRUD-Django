# Inventory Management (Django)

This is a simple inventory management web app built with Django.
Users can add, edit, list, and delete products with categories, price, and stock.

## Features

- Product list view
- Add new product
- Edit existing product
- Delete product
- Category-based product organization

## Tech Stack

- Python
- Django
- PostgreSQL (optional via environment variables)
- SQLite (default local fallback)
- Bootstrap 5

## Project Structure

```text
inventory_project/   # Django project settings and URLs
inventory/           # Main app (models, views, templates, tests)
manage.py
```

## Run Locally

1. Clone the repository
2. Create and activate a virtual environment
3. Install dependencies
4. Apply migrations
5. Run the server

```bash
pip install -r requirements.txt
python manage.py migrate
python manage.py runserver
```

## Environment Variables (Optional)

Create a `.env` file or export variables in your shell.

```env
SECRET_KEY=your-secret-key
DEBUG=True
ALLOWED_HOSTS=127.0.0.1,localhost

DB_ENGINE=django.db.backends.postgresql
DB_NAME=inventory_management
DB_USER=postgres
DB_PASSWORD=your_password
DB_HOST=localhost
DB_PORT=5432
```

If DB variables are not set, the app uses SQLite by default.

## Tests

```bash
python manage.py test
```

