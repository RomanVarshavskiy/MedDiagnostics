from django import forms
from apps.core.models import Feedback


class FeedbackForm(forms.ModelForm):
    """Форма обратной связи."""

    class Meta:
        model = Feedback
        fields = ["name", "email", "message"]

        widgets = {
            "name": forms.TextInput(attrs={
                "class": "form-control",
                "placeholder": "Ваше имя"
            }),
            "email": forms.EmailInput(attrs={
                "class": "form-control",
                "placeholder": "Ваш email"
            }),
            "message": forms.Textarea(attrs={
                "class": "form-control",
                "rows": 4,
                "placeholder": "Ваше сообщение"
            }),
        }

    def clean(self):
        cleaned_data = super().clean()

        name = cleaned_data.get("name")
        email = cleaned_data.get("email")
        message = cleaned_data.get("message")

        if not name or not email or not message:
            raise forms.ValidationError("Все поля обязательны для заполнения")

        return cleaned_data