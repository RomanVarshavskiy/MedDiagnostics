from django import forms
from apps.core.models import Feedback


class FeedbackForm(forms.ModelForm):
    """Форма обратной связи с сайта."""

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

