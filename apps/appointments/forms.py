from datetime import date

from django import forms
from django.core.exceptions import ValidationError
from django.forms.widgets import ClearableFileInput
from datetime import datetime

from apps.appointments.utils import generate_time_slots

from .models import Appointment, DiagnosticResult


class AppointmentForm(forms.ModelForm):
    """Форма для создания записи на приём."""

    appointment_time = forms.ChoiceField(choices=[])

    class Meta:
        """Настройки формы записи."""

        model = Appointment
        fields = ["service", "appointment_date", "appointment_time", "notes"]

    def __init__(self, *args, **kwargs):
        """Инициализация формы и формирование доступных слотов времени."""

        super().__init__(*args, **kwargs)

        self.fields["appointment_date"].widget = forms.DateInput(attrs={"type": "date"})

        slots = generate_time_slots()
        date_value = self.data.get("appointment_date")

        if isinstance(date_value, str):
            date_value = datetime.strptime(date_value, "%Y-%m-%d").date()

        available_slots = []

        for slot in slots:
            slot_str = slot.strftime("%H:%M")

            is_taken = False

            if date_value:
                is_taken = Appointment.objects.filter(appointment_date=date_value, appointment_time=slot).exists()

            available_slots.append((slot_str, slot_str))

        self.fields["appointment_time"].choices = available_slots

        # Bootstrap
        for field in self.fields.values():
            field.widget.attrs.update({"class": "form-control"})

    def clean_appointment_date(self):
        """Запрет выбора прошлых дат."""
        appointment_date = self.cleaned_data["appointment_date"]

        if appointment_date < date.today():
            raise ValidationError("Нельзя выбрать прошедшую дату")

        return appointment_date

    def clean(self):
        cleaned_data = super().clean()

        service = cleaned_data.get("service")
        appointment_date = cleaned_data.get("appointment_date")
        appointment_time = cleaned_data.get("appointment_time")

        # преобразуем строку в time
        if appointment_time:
            try:
                appointment_time = datetime.strptime(appointment_time, "%H:%M").time()
                cleaned_data["appointment_time"] = appointment_time
            except ValueError:
                raise ValidationError("Некорректное время")

        # проверка занятости
        if service and appointment_date and appointment_time:
            exists = Appointment.objects.filter(
                service=service,
                appointment_date=appointment_date,
                appointment_time=appointment_time,
            ).exists()

            if exists:
                raise ValidationError("Это время уже занято. Выберите другое.")

        return cleaned_data


class DiagnosticResultForm(forms.ModelForm):
    """
    Форма для загрузки результатов диагностики пользователя.
    """

    file = forms.FileField(
        widget=ClearableFileInput(attrs={"class": "form-control"}),
        label="Файл с результатами",
        required=False
    )

    description = forms.CharField(
        widget=forms.Textarea(attrs={"class": "form-control", "rows": 3}), required=False, label="Описание результата"
    )

    class Meta:
        model = DiagnosticResult
        fields = ["file", "description"]
