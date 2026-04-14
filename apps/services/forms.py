from django import forms

from apps.services.models import Service


class ServiceForm(forms.ModelForm):
    """Форма создания/редактирования медицинской услуги."""

    class Meta:
        model = Service
        fields = ["name", "description", "price", "duration", "is_active"]

        widgets = {
            "name": forms.TextInput(attrs={"class": "form-control"}),
            "description": forms.Textarea(attrs={"class": "form-control", "rows": 4}),
            "price": forms.NumberInput(attrs={"class": "form-control"}),
            "duration": forms.NumberInput(attrs={"class": "form-control"}),
            "is_active": forms.CheckboxInput(attrs={"class": "form-check-input"}),
        }
