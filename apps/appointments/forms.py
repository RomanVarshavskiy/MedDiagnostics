from django import forms
from .models import Appointment, DiagnosticResult
from django.forms.widgets import DateInput, TimeInput, ClearableFileInput


class AppointmentForm(forms.ModelForm):
    """
    Форма для создания и редактирования записи на медицинскую услугу.
    """

    appointment_date = forms.DateField(
        widget=DateInput(
            attrs={
                "type": "date",
                "class": "form-control",
            }
        ),
        label="Дата приёма"
    )

    appointment_time = forms.TimeField(
        widget=TimeInput(
            attrs={
                "type": "time",
                "class": "form-control",
            }
        ),
        label="Время приёма"
    )

    notes = forms.CharField(
        widget=forms.Textarea(attrs={"class": "form-control", "rows": 3}),
        required=False,
        label="Дополнительные заметки"
    )

    class Meta:
        model = Appointment
        fields = ["service", "appointment_date", "appointment_time", "notes", "status"]
        widgets = {
            "service": forms.Select(attrs={"class": "form-select"}),
            "status": forms.Select(attrs={"class": "form-select"}),
        }


class DiagnosticResultForm(forms.ModelForm):
    """
    Форма для загрузки результатов диагностики пользователя.
    """

    file = forms.FileField(
        widget=ClearableFileInput(attrs={"class": "form-control"}),
        label="Файл с результатами",
    )

    description = forms.CharField(
        widget=forms.Textarea(attrs={"class": "form-control", "rows": 3}),
        required=False,
        label="Описание результата"
    )

    class Meta:
        model = DiagnosticResult
        fields = ["file", "description"]
