from django.core.management.base import BaseCommand
from django.contrib.auth import get_user_model
from apps.blog.models import Category, Post
from django.utils import timezone

User = get_user_model()


class Command(BaseCommand):
    help = 'Seed database with sample blog data'

    def handle(self, *args, **kwargs):
        self.stdout.write('Seeding database...')

        # Create sample user if doesn't exist
        if not User.objects.filter(username='admin').exists():
            user = User.objects.create_user(
                username='admin',
                email='admin@example.com',
                password='admin123',
                first_name='Admin',
                last_name='User'
            )
            self.stdout.write(self.style.SUCCESS('Created admin user'))
        else:
            user = User.objects.get(username='admin')
            self.stdout.write('Admin user already exists')

        # Create categories
        categories_data = [
            {'name': 'Technology', 'description': 'Tech news and tutorials'},
            {'name': 'Programming', 'description': 'Programming guides and tips'},
            {'name': 'Web Development', 'description': 'Web development resources'},
            {'name': 'Data Science', 'description': 'Data science and ML articles'},
            {'name': 'DevOps', 'description': 'DevOps practices and tools'},
        ]

        categories = []
        for cat_data in categories_data:
            category, created = Category.objects.get_or_create(
                name=cat_data['name'],
                defaults={'description': cat_data['description']}
            )
            categories.append(category)
            if created:
                self.stdout.write(f'Created category: {category.name}')

        # Create sample posts
        posts_data = [
            {
                'title': 'Getting Started with Django',
                'content': '<p>Django is a high-level Python web framework that encourages rapid development and clean, pragmatic design. In this tutorial, we will explore the basics of Django and build a simple web application.</p>',
                'excerpt': 'Learn the basics of Django web framework',
                'category': categories[1],
            },
            {
                'title': 'Introduction to Machine Learning',
                'content': '<p>Machine Learning is a subset of artificial intelligence that provides systems the ability to automatically learn and improve from experience without being explicitly programmed.</p>',
                'excerpt': 'Understanding the fundamentals of ML',
                'category': categories[3],
            },
            {
                'title': 'Modern JavaScript Features',
                'content': '<p>JavaScript has evolved significantly over the years. ES6 and beyond have introduced many powerful features that make JavaScript development more efficient and enjoyable.</p>',
                'excerpt': 'Explore modern JavaScript features',
                'category': categories[2],
            },
            {
                'title': 'Docker for Beginners',
                'content': '<p>Docker is a platform for developing, shipping, and running applications in containers. Learn how to containerize your applications and streamline your development workflow.</p>',
                'excerpt': 'Get started with Docker containers',
                'category': categories[4],
            },
            {
                'title': 'RESTful API Design Best Practices',
                'content': '<p>Designing a good REST API requires careful planning and adherence to best practices. This guide covers the essential principles of RESTful API design.</p>',
                'excerpt': 'Best practices for REST API design',
                'category': categories[2],
            },
        ]

        for post_data in posts_data:
            post, created = Post.objects.get_or_create(
                title=post_data['title'],
                defaults={
                    'author': user,
                    'category': post_data['category'],
                    'content': post_data['content'],
                    'excerpt': post_data['excerpt'],
                    'status': 'published',
                    'published_at': timezone.now(),
                }
            )
            if created:
                self.stdout.write(f'Created post: {post.title}')

        self.stdout.write(self.style.SUCCESS('Database seeded successfully!'))
