# Kwork Marketplace - Django Freelance Marketplace

A full-stack freelance marketplace web application built with Django, Django Templates, Bootstrap 5, and SQLite. Similar to Kwork.ru, this platform connects clients with freelancers for various services.

## ✨ Features

### Core Features
- **User Roles**: Client, Freelancer, or Both
- **Authentication**: Django built-in auth system with custom User model
- **Services**: Freelancers can create, edit, and delete services
- **Orders**: Clients can place orders, track status, and communicate with freelancers
- **Reviews**: Clients can leave detailed reviews with ratings
- **Messaging**: Real-time messaging system between clients and freelancers
- **Dashboard**: Separate dashboards for clients and freelancers
- **Search & Filter**: Advanced search with category, price, and rating filters
- **Pagination**: Efficient pagination for service listings

## 🚀 Quick Start

### Prerequisites
- Python 3.8+
- pip

### Installation

1. **Navigate to project**
```bash
cd kwork_marketplace
```

2. **Create virtual environment**
```bash
python3 -m venv venv
source venv/bin/activate  # On Windows: venv\Scripts\activate
```

3. **Install dependencies**
```bash
pip install Django==5.2.12 Pillow==10.1.0 psycopg2-binary==2.9.11
```

4. **Run migrations**
```bash
python manage.py migrate
```

5. **Create superuser**
```bash
python manage.py createsuperuser
```

6. **Run development server**
```bash
python manage.py runserver
```

7. **Access the application**
- Website: http://localhost:8000
- Admin: http://localhost:8000/admin

## 📁 Project Structure

```
kwork_marketplace/
├── kwork/              # Main project settings
├── users/              # User management app
├── services/           # Services listing app
├── orders/             # Order management app
├── reviews/            # Review system app
├── messaging/          # Messaging system app
├── templates/          # HTML templates (Bootstrap 5)
├── static/             # CSS, JS files
├── media/              # User uploads (avatars, images)
├── manage.py           # Django CLI
└── db.sqlite3          # SQLite database
```

## 👤 User Management

### Register
- Choose role: Client, Freelancer, or Both
- Provide username, email, password
- Complete profile with avatar, bio, skills

### Profile
- View and edit profile information
- Upload avatar image
- Add skills and hourly rate
- View user ratings and reviews

### Dashboard
- **For Freelancers**: Manage services, view orders, track earnings
- **For Clients**: View orders, track payments, manage purchases

## 💼 Services

### Create Service
- Title and detailed description
- Category selection
- Pricing and delivery time
- Number of revisions included
- Upload multiple images

### Browse Services
- Search by keyword
- Filter by category
- Price range filtering
- Rating filtering
- Sort by newest, price, rating, popularity

### Service Details
- View all images in carousel
- See freelancer profile
- Check reviews and ratings
- Place order directly

## 📦 Orders

### Place Order
- Select service from detail page
- Provide order requirements
- Confirm price and delivery time
- Automatic order creation

### Manage Orders
- View order status (pending, accepted, in progress, completed, cancelled)
- Add updates and attachments
- Communicate with other party
- Track delivery dates

### Order Status Flow
1. **Pending** - Awaiting freelancer acceptance
2. **Accepted** - Freelancer accepted the order
3. **In Progress** - Work is being done
4. **Completed** - Order finished, ready for review
5. **Cancelled** - Order cancelled by client

## ⭐ Reviews & Ratings

### Leave Review
- Only available for completed orders
- 5-star rating system
- Detailed comment field
- Aspect-based ratings:
  - Communication responsiveness
  - Quality of work
  - Timeliness of delivery

### View Reviews
- See all reviews on service page
- View reviewer information
- Check ratings breakdown
- Automatic rating calculation

## 💬 Messaging

### Start Conversation
- Message any freelancer from their profile
- Message client from order page
- View conversation history

### Features
- Real-time message display
- Message read status
- File attachment support
- Conversation list with latest messages

## 🎨 UI/UX

### Bootstrap 5 Design
- Responsive layout
- Mobile-friendly
- Clean card-based design
- Green primary color (#1DBF73)
- Professional styling

### Key Pages
- **Home**: Featured and latest services
- **Services**: Browse with filters
- **Service Detail**: Full service information
- **Profile**: User information and services
- **Dashboard**: User statistics and management
- **Orders**: Order tracking and communication
- **Messages**: Conversation management

## 🔧 Admin Panel

Access at `/admin/` with superuser credentials to:
- Manage users and roles
- Create service categories
- Monitor all services
- View and manage orders
- Review user feedback
- Manage conversations

### Default Admin
- Username: `admin`
- Password: `admin123`

## 🔐 Security Features

- CSRF protection on all forms
- SQL injection prevention (Django ORM)
- XSS protection (template auto-escaping)
- Password hashing and validation
- Login required decorators
- Role-based access control
- User permission checks

## 📊 Database Schema

### Users
- Custom User model extending Django User
- Fields: avatar, bio, phone, country, city, skills, hourly_rate
- Ratings: average_rating, total_reviews

### Services
- Fields: title, description, price, delivery_time, revisions
- Relations: freelancer (ForeignKey), category (ForeignKey)
- Images: One-to-many relationship

### Orders
- Fields: title, description, price, status, requirements
- Relations: service, client, freelancer (ForeignKey)
- Timestamps: created_at, accepted_at, completed_at

### Reviews
- Fields: rating, comment, communication_rating, quality_rating, timeliness_rating
- Relations: order (OneToOne), reviewer, freelancer, service

### Conversations & Messages
- Conversation: Two participants, optional order reference
- Message: Content, attachment, read status

## 🎯 Key URLs

| URL | Purpose |
|-----|---------|
| `/` | Home page |
| `/users/register/` | User registration |
| `/users/login/` | User login |
| `/users/logout/` | User logout |
| `/users/profile/<username>/` | View user profile |
| `/users/edit-profile/` | Edit own profile |
| `/users/dashboard/` | User dashboard |
| `/services/` | Browse all services |
| `/service/<slug>/` | View service details |
| `/create-service/` | Create new service |
| `/edit-service/<slug>/` | Edit service |
| `/delete-service/<slug>/` | Delete service |
| `/orders/create/<slug>/` | Create order |
| `/orders/<id>/` | View order details |
| `/orders/my-orders/` | View all user orders |
| `/reviews/create/<order_id>/` | Create review |
| `/messages/conversations/` | View conversations |
| `/messages/conversation/<id>/` | View conversation |
| `/admin/` | Django admin panel |

## 🎨 Customization

### Change Primary Color
Edit `templates/base.html`:
```css
:root {
    --primary-color: #1DBF73;      /* Change this */
    --secondary-color: #222325;
    --light-bg: #f5f5f5;
}
```

### Add Service Categories
```bash
python manage.py shell
>>> from services.models import Category
>>> Category.objects.create(
...     name='Your Category',
...     slug='your-category',
...     description='Description',
...     icon='icon-name'
... )
```

### Configure Email
Update `settings.py`:
```python
EMAIL_BACKEND = 'django.core.mail.backends.smtp.EmailBackend'
EMAIL_HOST = 'smtp.gmail.com'
EMAIL_PORT = 587
EMAIL_USE_TLS = True
EMAIL_HOST_USER = 'your-email@gmail.com'
EMAIL_HOST_PASSWORD = 'your-password'
```

## 🚀 Deployment

### For Production
1. Set `DEBUG = False` in settings.py
2. Update `ALLOWED_HOSTS` with your domain
3. Generate new `SECRET_KEY`
4. Use PostgreSQL instead of SQLite
5. Configure static file serving
6. Set up HTTPS/SSL
7. Use production WSGI server

### Using Gunicorn
```bash
pip install gunicorn
gunicorn kwork.wsgi:application --bind 0.0.0.0:8000
```

### Using PostgreSQL
1. Install PostgreSQL
2. Create database: `createdb kwork_db`
3. Update settings.py:
```python
DATABASES = {
    'default': {
        'ENGINE': 'django.db.backends.postgresql',
        'NAME': 'kwork_db',
        'USER': 'postgres',
        'PASSWORD': 'password',
        'HOST': 'localhost',
        'PORT': '5432',
    }
}
```
4. Run migrations: `python manage.py migrate`

## 🐛 Troubleshooting

### Port Already in Use
```bash
python manage.py runserver 8001
```

### Database Errors
```bash
python manage.py migrate --run-syncdb
```

### Static Files Not Loading
```bash
python manage.py collectstatic
```

### Import Errors
Ensure all apps are in `INSTALLED_APPS` in settings.py

### Permission Denied
```bash
chmod +x manage.py
```

## 📈 Performance Tips

1. Use database indexes (already configured)
2. Enable caching for frequently accessed data
3. Optimize images before upload
4. Use CDN for static files in production
5. Implement pagination (already done - 12 items/page)
6. Use select_related() and prefetch_related()

## 🧪 Testing

Create test file and run:
```bash
python manage.py test
```

## 📚 Technology Stack

- **Backend**: Django 5.2
- **Frontend**: Django Templates + Bootstrap 5
- **Database**: SQLite (default) / PostgreSQL
- **Images**: Pillow
- **Authentication**: Django built-in
- **Icons**: Font Awesome 6

## 🔄 Workflow

### Client Workflow
1. Register as Client
2. Browse services
3. Find desired service
4. Place order with requirements
5. Communicate with freelancer
6. Receive completed work
7. Leave review and rating

### Freelancer Workflow
1. Register as Freelancer
2. Create service with details
3. Upload service images
4. Receive orders
5. Accept and work on orders
6. Deliver completed work
7. Build reputation through reviews

## 🎓 Learning Resources

- Django Documentation: https://docs.djangoproject.com/
- Bootstrap 5: https://getbootstrap.com/docs/5.0/
- Django Models: https://docs.djangoproject.com/en/stable/topics/db/models/
- Django Views: https://docs.djangoproject.com/en/stable/topics/http/views/
- Django Templates: https://docs.djangoproject.com/en/stable/topics/templates/

## 🤝 Contributing

To contribute improvements:
1. Create a feature branch
2. Make your changes
3. Test thoroughly
4. Submit a pull request

## 📝 Code Comments

The codebase includes comprehensive comments:
- Model docstrings explaining each field
- View docstrings explaining functionality
- Form field descriptions
- Template comments for complex sections

## 🔮 Future Enhancements

- Payment gateway integration (Stripe, PayPal)
- Real-time notifications (WebSockets)
- Advanced search (Elasticsearch)
- Mobile app (React Native)
- Video call integration
- Portfolio showcase
- Dispute resolution system
- Advanced analytics dashboard
- Email notifications
- SMS notifications
- API for third-party integrations

## 📞 Support

For issues and questions:
- Check the documentation in this README
- Review code comments in views.py and models.py
- Check Django documentation
- Use Django admin panel for data management
- Review migration files for database structure

## 📄 License

MIT License - Open source project

## 🙏 Acknowledgments

- Built with Django framework
- Styled with Bootstrap 5
- Icons from Font Awesome
- Inspired by Kwork.ru

---

**Happy freelancing! Build amazing things together.** 🚀

For questions or issues, refer to the code comments and Django documentation.
