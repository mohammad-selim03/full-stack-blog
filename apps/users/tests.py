from django.test import TestCase
from django.contrib.auth import get_user_model

User = get_user_model()


class UserModelTest(TestCase):
    def setUp(self):
        self.user = User.objects.create_user(
            username="testuser",
            email="test@example.com",
            password="testpass123",
            first_name="Test",
            last_name="User"
        )

    def test_user_creation(self):
        self.assertEqual(self.user.username, "testuser")
        self.assertEqual(self.user.email, "test@example.com")
        self.assertTrue(self.user.check_password("testpass123"))

    def test_user_str(self):
        self.assertEqual(str(self.user), "testuser")

    def test_full_name_property(self):
        self.assertEqual(self.user.full_name, "Test User")

    def test_full_name_fallback(self):
        user = User.objects.create_user(
            username="noname",
            email="noname@example.com",
            password="testpass123"
        )
        self.assertEqual(user.full_name, "noname")
