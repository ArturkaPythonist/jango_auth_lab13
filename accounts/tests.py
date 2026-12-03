from django.contrib.auth.models import User
from django.test import TestCase
from django.urls import reverse


class AuthScenarioTests(TestCase):
    def setUp(self):
        self.user = User.objects.create_user(
            username="student",
            password="secret123",
        )

    def test_login_success(self):
        """Сценарий 1: успешный вход с верным логином и паролем."""
        response = self.client.post(
            reverse("login"),
            data={"username": "student", "password": "secret123"},
            follow=True,
        )
        self.assertEqual(response.status_code, 200)
        self.assertContains(response, "Привет, student!")
        self.assertTrue(response.wsgi_request.user.is_authenticated)

    def test_login_wrong_password(self):
        """Сценарий 2: ошибка при неверном пароле."""
        response = self.client.post(
            reverse("login"),
            data={"username": "student", "password": "wrong"},
        )
        self.assertEqual(response.status_code, 200)
        self.assertContains(response, "Неверный логин или пароль")
        self.assertFalse(response.wsgi_request.user.is_authenticated)

    def test_profile_requires_login(self):
        """Сценарий 3: неавторизованного пользователя перекидывает на вход."""
        response = self.client.get(reverse("profile"))
        self.assertRedirects(response, "/login/?next=/profile/")

    def test_logout(self):
        """Сценарий 4: после выхода доступ в профиль снова закрыт."""
        self.client.login(username="student", password="secret123")

        self.client.get(reverse("logout"))
        response = self.client.get(reverse("profile"))

        self.assertRedirects(response, "/login/?next=/profile/")
