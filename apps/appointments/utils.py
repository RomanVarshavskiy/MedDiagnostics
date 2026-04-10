from datetime import time, datetime, timedelta


def generate_time_slots(start=9, end=18, duration=30):
    """
    Генерирует список временных слотов.
    Например: 09:00, 09:30, 10:00 ...
    """
    slots = []
    current = datetime(2026, 1, 1, start, 0)

    while current.hour < end:
        slots.append(current.time())
        current += timedelta(minutes=duration)

    return slots
