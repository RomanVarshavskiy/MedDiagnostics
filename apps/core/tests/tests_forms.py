from django.test import TestCase

from apps.core.forms import FeedbackForm


class FeedbackFormTest(TestCase):
    def test_form_valid(self):
        """Валидная форма проходит проверку"""
        form = FeedbackForm(data={"name": "Иван", "email": "test@example.com", "message": "Привет"})

        self.assertTrue(form.is_valid())

    def test_empty_fields_invalid(self):
        """Пустые поля дают ошибку"""
        form = FeedbackForm(data={})

        self.assertFalse(form.is_valid())
        self.assertIn("Все поля обязательны", str(form.errors))

    def test_partial_data_invalid(self):
        """Частичные данные не проходят валидацию"""
        form = FeedbackForm(data={"name": "Иван", "email": "", "message": "Тест"})

        self.assertFalse(form.is_valid())

    def test_widgets_classes(self):
        """Проверка CSS классов у полей"""
        form = FeedbackForm()

        self.assertIn("form-control", form.fields["name"].widget.attrs.get("class", ""))
        self.assertIn("form-control", form.fields["email"].widget.attrs.get("class", ""))
        self.assertIn("form-control", form.fields["message"].widget.attrs.get("class", ""))
