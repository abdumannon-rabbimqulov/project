# Kwork Marketplace - Complete Setup Guide

This guide provides step-by-step instructions to set up and run the Kwork Marketplace application.

## Table of Contents
1. [System Requirements](#system-requirements)
2. [Installation](#installation)
3. [Configuration](#configuration)
4. [Running the Application](#running-the-application)
5. [Creating Test Data](#creating-test-data)
6. [Admin Panel Access](#admin-panel-access)
7. [Troubleshooting](#troubleshooting)

## System Requirements

- **Python**: 3.8 or higher
- **pip**: Python package manager
- **Virtual Environment**: Recommended (venv)
- **Database**: SQLite (included) or PostgreSQL (optional)
- **Disk Space**: At least 500MB
- **RAM**: At least 1GB

### Check Python Version
```bash
python --version
# or
python3 --version
```

## Installation

### Step 1: Clone or Extract Project

```bash
# If you have a zip file, extract it
unzip kwork_marketplace.zip
cd kwork_marketplace

# Or if you cloned from git
git clone <repository-url>
cd kwork_marketplace
```

### Step 2: Create Virtual Environment

**On Linux/Mac:**
```bash
python3 -m venv venv
source venv/bin/activate
```

**On Windows:**
```bash
python -m venv venv
venv\Scripts\activate
```

You should see `(venv)` prefix in your terminal.

### Step 3: Upgrade pip

```bash
pip install --upgrade pip
```

### Step 4: Install Dependencies

```bash
pip install -r requirements.txt
```

Or install individually:
```bash
pip install Django==5.2.12
pip install Pillow==10.1.0
pip install psycopg2-binary==2.9.11
```

### Step 5: Verify Installation

```bash
python manage.py --version
```

Should output: `5.2.12`

## Configuration

### Step 1: Database Setup (SQLite - Default)

SQLite is already configured. No additional setup needed.

### Step 2: Database Setup (PostgreSQL - Optional)

If you want to use PostgreSQL instead:

1. **Install PostgreSQL**
   - Download from: https://www.postgresql.org/download/

2. **Create Database**
   ```bash
   createdb kwork_db
   ```

3. **Update settings.py**
   ```python
   DATABASES = {
       'default': {
           'ENGINE': 'django.db.backends.postgresql',
           'NAME': 'kwork_db',
           'USER': 'postgres',
           'PASSWORD': 'your_password',
           'HOST': 'localhost',
           'PORT': '5432',
       }
   }
   ```

### Step 3: Run Migrations

```bash
python manage.py makemigrations
python manage.py migrate
```

You should see output like:
```
Operations to perform:
  Apply all migrations: admin, auth, contenttypes, messaging, orders, reviews, services, sessions, users
Running migrations:
  Applying contenttypes.0001_initial... OK
  ...
```

### Step 4: Create Superuser (Admin Account)

```bash
python manage.py createsuperuser
```

Follow the prompts:
```
Username: admin
Email address: admin@example.com
Password: 
Password (again): 
Superuser created successfully.
```

### Step 5: Load Initial Data

```bash
python manage.py shell
```

Then in the Python shell:
```python
from services.models import Category

categories = [
    {'name': 'Web Development', 'slug': 'web-development', 'icon': 'code'},
    {'name': 'Graphic Design', 'slug': 'graphic-design', 'icon': 'palette'},
    {'name': 'Writing', 'slug': 'writing', 'icon': 'pen'},
    {'name': 'Video Editing', 'slug': 'video-editing', 'icon': 'video'},
    {'name': 'Social Media', 'slug': 'social-media', 'icon': 'share-alt'},
    {'name': 'SEO', 'slug': 'seo', 'icon': 'search'},
]

for cat in categories:
    Category.objects.create(**cat)

print("Categories created successfully!")
exit()
```

## Running the Application

### Start Development Server

```bash
python manage.py runserver
```

Output:
```
Starting development server at http://127.0.0.1:8000/
Quit the server with CONTROL-C.
```

### Access the Application

Open your browser and visit:
- **Main Site**: http://localhost:8000
- **Admin Panel**: http://localhost:8000/admin

### Stop the Server

Press `Ctrl + C` in your terminal

## Creating Test Data

### Create Test Users

```bash
python manage.py shell
```

```python
from django.contrib.auth import get_user_model

User = get_user_model()

# Create a test freelancer
freelancer = User.objects.create_user(
    username='john_freelancer',
    email='john@example.com',
    password='password123',
    first_name='John',
    last_name='Doe',
    role='freelancer',
    bio='Professional web developer with 5 years experience',
    skills='Python, Django, JavaScript, React',
    country='USA',
    city='New York'
)

# Create a test client
client = User.objects.create_user(
    username='jane_client',
    email='jane@example.com',
    password='password123',
    first_name='Jane',
    last_name='Smith',
    role='client'
)

print("Test users created!")
print(f"Freelancer: {freelancer.username}")
print(f"Client: {client.username}")
exit()
```

### Create Test Service

```bash
python manage.py shell
```

```python
from django.contrib.auth import get_user_model
from services.models import Service, Category

User = get_user_model()

freelancer = User.objects.get(username='john_freelancer')
category = Category.objects.first()

service = Service.objects.create(
    freelancer=freelancer,
    title='Build a Professional Website',
    slug='build-professional-website',
    description='I will create a beautiful, responsive website for your business using Django and React.',
    category=category,
    price=500.00,
    delivery_time=14,
    revisions=3,
    status='active'
)

print(f"Service created: {service.title}")
exit()
```

## Admin Panel Access

### Login to Admin

1. Go to: http://localhost:8000/admin
2. Enter your superuser credentials:
   - Username: `admin` (or your created username)
   - Password: (your created password)

### Admin Features

From the admin panel, you can:

- **Users**: View and manage all users
- **Categories**: Create and manage service categories
- **Services**: View and manage all services
- **Orders**: Track all orders and their status
- **Reviews**: View and moderate reviews
- **Conversations**: Monitor user conversations
- **Messages**: View all messages

## Troubleshooting

### Issue: "Command not found: python3"

**Solution**: Use `python` instead of `python3`
```bash
python --version
python -m venv venv
```

### Issue: Port 8000 Already in Use

**Solution**: Use a different port
```bash
python manage.py runserver 8001
```

### Issue: "ModuleNotFoundError: No module named 'django'"

**Solution**: Activate virtual environment and reinstall
```bash
source venv/bin/activate  # On Windows: venv\Scripts\activate
pip install -r requirements.txt
```

### Issue: Database Migration Errors

**Solution**: Reset database (development only!)
```bash
rm db.sqlite3
python manage.py migrate
python manage.py createsuperuser
```

### Issue: Static Files Not Loading

**Solution**: Collect static files
```bash
python manage.py collectstatic --noinput
```

### Issue: "Permission denied" on manage.py

**Solution**: Make it executable
```bash
chmod +x manage.py
```

### Issue: Image Upload Not Working

**Solution**: Ensure media directory exists
```bash
mkdir -p media/avatars
mkdir -p media/service_images
```

### Issue: "CSRF verification failed"

**Solution**: Clear browser cookies or use incognito mode

### Issue: "No such table" error

**Solution**: Run migrations
```bash
python manage.py migrate
```

## Common Commands

```bash
# Run development server
python manage.py runserver

# Run migrations
python manage.py migrate

# Create migrations
python manage.py makemigrations

# Create superuser
python manage.py createsuperuser

# Access Python shell
python manage.py shell

# Collect static files (production)
python manage.py collectstatic

# Run tests
python manage.py test

# Create new app
python manage.py startapp appname

# Check for issues
python manage.py check
```

## File Structure

```
kwork_marketplace/
├── README.md                 # Main documentation
├── SETUP_GUIDE.md           # This file
├── requirements.txt         # Python dependencies
├── manage.py                # Django management script
├── db.sqlite3               # SQLite database
│
├── kwork/                   # Main project
│   ├── settings.py          # Project settings
│   ├── urls.py              # Main URL routing
│   ├── wsgi.py              # WSGI configuration
│   └── asgi.py              # ASGI configuration
│
├── users/                   # User management
│   ├── models.py            # User model
│   ├── views.py             # User views
│   ├── forms.py             # User forms
│   ├── urls.py              # User URLs
│   ├── admin.py             # Admin configuration
│   └── migrations/          # Database migrations
│
├── services/                # Services app
│   ├── models.py            # Service models
│   ├── views.py             # Service views
│   ├── forms.py             # Service forms
│   ├── urls.py              # Service URLs
│   ├── admin.py             # Admin configuration
│   └── migrations/          # Database migrations
│
├── orders/                  # Orders app
│   ├── models.py            # Order models
│   ├── views.py             # Order views
│   ├── forms.py             # Order forms
│   ├── urls.py              # Order URLs
│   ├── admin.py             # Admin configuration
│   └── migrations/          # Database migrations
│
├── reviews/                 # Reviews app
│   ├── models.py            # Review model
│   ├── views.py             # Review views
│   ├── forms.py             # Review forms
│   ├── urls.py              # Review URLs
│   ├── admin.py             # Admin configuration
│   └── migrations/          # Database migrations
│
├── messaging/               # Messaging app
│   ├── models.py            # Message models
│   ├── views.py             # Message views
│   ├── forms.py             # Message forms
│   ├── urls.py              # Message URLs
│   ├── admin.py             # Admin configuration
│   └── migrations/          # Database migrations
│
├── templates/               # HTML templates
│   ├── base.html            # Base template
│   ├── services/            # Service templates
│   ├── users/               # User templates
│   ├── orders/              # Order templates
│   ├── reviews/             # Review templates
│   └── messaging/           # Messaging templates
│
├── static/                  # Static files
│   ├── css/                 # CSS files
│   └── js/                  # JavaScript files
│
└── media/                   # User uploads
    ├── avatars/             # User avatars
    ├── service_images/      # Service images
    ├── order_attachments/   # Order files
    └── message_attachments/ # Message files
```

## Next Steps

1. **Explore the Admin Panel**: http://localhost:8000/admin
2. **Create Test Data**: Follow the "Creating Test Data" section
3. **Test the Application**: Register users, create services, place orders
4. **Customize**: Modify colors, add categories, customize templates
5. **Deploy**: Follow deployment guide for production setup

## Getting Help

- **Django Documentation**: https://docs.djangoproject.com/
- **Bootstrap Documentation**: https://getbootstrap.com/docs/5.0/
- **Python Documentation**: https://docs.python.org/3/
- **Check Code Comments**: Review comments in models.py and views.py

## Security Notes

- Change `SECRET_KEY` in settings.py for production
- Set `DEBUG = False` for production
- Use environment variables for sensitive data
- Enable HTTPS in production
- Use strong passwords
- Keep dependencies updated

## Performance Tips

- Use pagination (already implemented)
- Enable caching for frequently accessed data
- Optimize images before upload
- Use CDN for static files in production
- Monitor database queries
- Use database indexes (already configured)

## Backup and Maintenance

### Backup Database
```bash
cp db.sqlite3 db.sqlite3.backup
```

### Backup Media Files
```bash
tar -czf media_backup.tar.gz media/
```

### Clean Up Old Files
```bash
python manage.py shell
>>> from django.core.files.storage import default_storage
>>> # Delete old files manually
```

---

**You're all set! Start building with Kwork Marketplace.** 🚀

For detailed information, refer to README.md and code comments.
