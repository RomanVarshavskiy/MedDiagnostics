import logging

from django.conf import settings
from django.core.mail import send_mail

from apps.appointments.models import Appointment

logger = logging.getLogger(__name__)


def send_appointment_confirmation(appointment):
    """Отправка email подтверждения записи."""

    logger.info(f"Отправка письма подтверждения | запись_id={appointment.id}")

    subject = "Подтверждение записи на приём"

    message = f"""
Здравствуйте, {appointment.user}!

Вы успешно записаны на приём.

Услуга: {appointment.service}
Дата: {appointment.appointment_date}
Время: {appointment.appointment_time}

Спасибо, что выбрали нас!
"""

    try:
        send_mail(
            subject,
            message,
            settings.DEFAULT_FROM_EMAIL or "noreply@meddiagnostics.com",
            [appointment.user.email],
            fail_silently=False,
        )
        logger.info(f"Письмо успешно отправлено | запись_id={appointment.id}")

    except Exception as e:
        logger.error(f"Ошибка отправки письма | запись_id={appointment.id} | ошибка={e}")


def create_appointment(user, cleaned_data):
    """Создаёт запись на приём и отправляет подтверждение."""

    appointment = Appointment.objects.create(
        user=user,
        service=cleaned_data["service"],
        appointment_date=cleaned_data["appointment_date"],
        appointment_time=cleaned_data["appointment_time"],
        notes=cleaned_data.get("notes", ""),
    )

    send_appointment_confirmation(appointment)

    return appointment
