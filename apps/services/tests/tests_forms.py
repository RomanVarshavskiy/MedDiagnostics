from django.test import TestCase

from apps.services.forms import ServiceForm


class ServiceFormTest(TestCase):
    def test_form_valid(self):
        """Валидная форма проходит проверку"""
        form = ServiceForm(
            data={
                "name": "УЗИ",
                "description": "Описание",
                "price": 100,
                "duration": 30,
                "is_active": True,
            }
        )

        self.assertTrue(form.is_valid())

    def test_required_fields(self):
        """Проверка обязательных полей"""
        form = ServiceForm(data={})

        self.assertFalse(form.is_valid())
        self.assertIn("name", form.errors)
        self.assertIn("price", form.errors)

    def test_optional_fields(self):
        """Проверка необязательных полей"""
        form = ServiceForm(
            data={
                "name": "МРТ",
                "price": 200,
            }
        )

        self.assertTrue(form.is_valid())

    def test_widgets_classes(self):
        """Проверка CSS классов у полей"""
        form = ServiceForm()

        self.assertIn("form-control", form.fields["name"].widget.attrs.get("class", ""))
        self.assertIn("form-control", form.fields["price"].widget.attrs.get("class", ""))
        self.assertIn("form-check-input", form.fields["is_active"].widget.attrs.get("class", ""))
