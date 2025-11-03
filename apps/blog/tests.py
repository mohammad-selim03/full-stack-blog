from django.test import TestCase
from django.contrib.auth import get_user_model
from .models import Category, Post, Comment

User = get_user_model()


class CategoryModelTest(TestCase):
    def setUp(self):
        self.category = Category.objects.create(
            name="Technology",
            description="Tech related posts"
        )

    def test_category_creation(self):
        self.assertEqual(self.category.name, "Technology")
        self.assertEqual(self.category.slug, "technology")

    def test_category_str(self):
        self.assertEqual(str(self.category), "Technology")


class PostModelTest(TestCase):
    def setUp(self):
        self.user = User.objects.create_user(
            username="testuser",
            email="test@example.com",
            password="testpass123"
        )
        self.category = Category.objects.create(name="Technology")
        self.post = Post.objects.create(
            title="Test Post",
            author=self.user,
            category=self.category,
            content="This is test content",
            excerpt="Test excerpt",
            status="published"
        )

    def test_post_creation(self):
        self.assertEqual(self.post.title, "Test Post")
        self.assertEqual(self.post.slug, "test-post")
        self.assertEqual(self.post.author, self.user)

    def test_post_str(self):
        self.assertEqual(str(self.post), "Test Post")


class CommentModelTest(TestCase):
    def setUp(self):
        self.user = User.objects.create_user(
            username="testuser",
            email="test@example.com",
            password="testpass123"
        )
        self.category = Category.objects.create(name="Technology")
        self.post = Post.objects.create(
            title="Test Post",
            author=self.user,
            category=self.category,
            content="Test content",
            status="published"
        )
        self.comment = Comment.objects.create(
            post=self.post,
            author=self.user,
            content="Test comment"
        )

    def test_comment_creation(self):
        self.assertEqual(self.comment.content, "Test comment")
        self.assertEqual(self.comment.author, self.user)
        self.assertTrue(self.comment.is_approved)
