# Django Blog Full-Stack Application

A comprehensive full-stack blog application built with Django, featuring a REST API, admin interface, and frontend templates.

## Features

### Backend Features
- **Custom User Model** with extended profile fields
- **Blog Posts** with rich text editor (CKEditor)
- **Categories & Tags** for organizing content
- **Comments System** with nested replies
- **REST API** for frontend integration
- **Admin Dashboard** for content management
- **Image Upload** for posts and user avatars
- **View Counter** for tracking post popularity

### Frontend Features
- **Responsive Design** using Bootstrap 5
- **Home Page** with featured and latest posts
- **About & Contact Pages**
- **Pagination** for post listings
- **Modern UI/UX** with smooth animations

## Project Structure

```
blog-backend/
├── apps/
│   ├── blog/           # Blog app (posts, categories, comments)
│   ├── users/          # Custom user model and authentication
│   └── core/           # Core functionality and frontend views
├── config/             # Project configuration
│   ├── settings.py
│   ├── urls.py
│   ├── wsgi.py
│   └── asgi.py
├── templates/          # HTML templates
│   ├── base.html
│   └── core/
├── static/             # Static files (CSS, JS, images)
│   ├── css/
│   └── js/
├── media/              # User uploaded files
├── manage.py
├── requirements.txt
└── README.md
```

## Installation

### Prerequisites
- Python 3.8 or higher
- pip (Python package manager)
- Virtual environment (recommended)

### Setup Instructions

1. **Clone or navigate to the project directory**
   ```bash
   cd "H:\Py Learning\blog-backend"
   ```

2. **Create a virtual environment**
   ```bash
   python -m venv venv
   ```

3. **Activate the virtual environment**
   - Windows:
     ```bash
     venv\Scripts\activate
     ```
   - macOS/Linux:
     ```bash
     source venv/bin/activate
     ```

4. **Install dependencies**
   ```bash
   pip install -r requirements.txt
   ```

5. **Set up environment variables**
   ```bash
   cp .env.example .env
   ```
   Edit `.env` file with your configuration.

6. **Run migrations**
   ```bash
   python manage.py makemigrations
   python manage.py migrate
   ```

7. **Create a superuser**
   ```bash
   python manage.py createsuperuser
   ```

8. **Collect static files**
   ```bash
   python manage.py collectstatic --noinput
   ```

9. **Run the development server**
   ```bash
   python manage.py runserver
   ```

10. **Access the application**
    - Frontend: http://127.0.0.1:8000/
    - Admin Panel: http://127.0.0.1:8000/admin/
    - API Root: http://127.0.0.1:8000/api/

## API Endpoints

### Blog Posts
- `GET /api/blog/posts/` - List all published posts
- `GET /api/blog/posts/{slug}/` - Get post details
- `POST /api/blog/posts/` - Create a new post (authenticated)
- `PUT /api/blog/posts/{slug}/` - Update post (author only)
- `DELETE /api/blog/posts/{slug}/` - Delete post (author only)
- `POST /api/blog/posts/{slug}/add_comment/` - Add comment to post

### Categories
- `GET /api/blog/categories/` - List all categories
- `GET /api/blog/categories/{slug}/` - Get category details
- `POST /api/blog/categories/` - Create category (authenticated)

### Comments
- `GET /api/blog/comments/` - List all comments
- `POST /api/blog/comments/` - Create comment (authenticated)
- `PUT /api/blog/comments/{id}/` - Update comment (author only)
- `DELETE /api/blog/comments/{id}/` - Delete comment (author only)

### Users
- `GET /api/users/` - List all users
- `GET /api/users/{username}/` - Get user profile
- `POST /api/users/` - Register new user
- `GET /api/users/me/` - Get current user profile (authenticated)
- `PUT /api/users/update_profile/` - Update profile (authenticated)

## Query Parameters

### Filter Posts
- `?category=slug` - Filter by category
- `?tag=name` - Filter by tag
- `?author=username` - Filter by author
- `?search=query` - Search in title, content, excerpt
- `?ordering=-created_at` - Order by field (prefix with `-` for descending)

## Configuration

### Database
By default, the project uses SQLite. To use PostgreSQL:

1. Install PostgreSQL driver:
   ```bash
   pip install psycopg2-binary
   ```

2. Update `config/settings.py`:
   ```python
   DATABASES = {
       'default': {
           'ENGINE': 'django.db.backends.postgresql',
           'NAME': 'blog_db',
           'USER': 'your_user',
           'PASSWORD': 'your_password',
           'HOST': 'localhost',
           'PORT': '5432',
       }
   }
   ```

### Media Files
Media files are stored in the `media/` directory. Make sure to configure your web server to serve these files in production.

### Static Files
Static files are collected to `staticfiles/` directory. In production, configure your web server to serve from this directory.

## Development

### Running Tests
```bash
pytest
```

### Code Formatting
```bash
black .
```

### Linting
```bash
flake8
```

## Deployment

### Production Checklist
- [ ] Set `DEBUG = False` in settings
- [ ] Configure `ALLOWED_HOSTS`
- [ ] Use environment variables for sensitive data
- [ ] Set up a production database (PostgreSQL recommended)
- [ ] Configure static files serving
- [ ] Configure media files serving
- [ ] Set up HTTPS
- [ ] Configure email backend
- [ ] Set up logging
- [ ] Use a production WSGI server (Gunicorn, uWSGI)
- [ ] Configure CORS properly

### Recommended Production Stack
- **Web Server**: Nginx
- **WSGI Server**: Gunicorn
- **Database**: PostgreSQL
- **Cache**: Redis
- **Static Files**: AWS S3 or CDN
- **Hosting**: AWS, DigitalOcean, Heroku, or Railway

## Contributing

1. Fork the repository
2. Create a feature branch
3. Make your changes
4. Run tests
5. Submit a pull request

## License

This project is open source and available under the MIT License.

## Support

For issues and questions, please open an issue on the repository.

## Author

Created with ❤️ for learning Django full-stack development.
