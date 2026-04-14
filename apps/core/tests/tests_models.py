from django.test import TestCase

from apps.core.models import Feedback


class FeedbackModelTest(TestCase):
    def setUp(self):
        """Создание тестовых данных"""
        self.feedback = Feedback.objects.create(
            name="Иван Иванов", email="test@example.com", message="Тестовое сообщение"
        )

    def test_feedback_str(self):
        """Проверка строкового представления"""
        self.assertEqual(str(self.feedback), "Иван Иванов (test@example.com)")

    def test_feedback_fields(self):
        """Проверка сохранения полей"""
        self.assertEqual(self.feedback.name, "Иван Иванов")
        self.assertEqual(self.feedback.email, "test@example.com")
        self.assertEqual(self.feedback.message, "Тестовое сообщение")

    def test_created_at_auto_now(self):
        """Проверка автоматического заполнения даты"""
        self.assertIsNotNone(self.feedback.created_at)
