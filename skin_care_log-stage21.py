# === Stage 21: Сравнение периодов ===
# Project: SkinCareLog
from datetime import date, datetime


def compare_periods(start_1, end_1, start_2, end_2):
    """Сравнить два периода по ключевым показателям: длительность,
    пересечение и частичное наложение.

    start_1, end_1, start_2, end_2 — даты или объекты datetime.
    Возвращает словарь с метриками сравнения.
    """
    start_1, end_1 = _to_date(start_1), _to_date(end_1)
    start_2, end_2 = _to_date(start_2), _to_date(end_2)

    duration_1 = (end_1 - start_1).days
    duration_2 = (end_2 - start_2).days

    overlap_start = max(start_1, start_2)
    overlap_end = min(end_1, end_2)
    overlap_days = (overlap_end - overlap_start).days

    is_disjoint = overlap_days <= 0

    return {
        "period_1": {"start": start_1, "end": end_1, "days": duration_1},
        "period_2": {"start": start_2, "end": end_2, "days": duration_2},
        "overlap_days": overlap_days,
        "is_disjoint": is_disjoint,
        "period_1_longer": duration_1 > duration_2,
        "period_2_longer": duration_2 > duration_1,
        "equal_length": duration_1 == duration_2,
    }


def _to_date(value):
    if isinstance(value, datetime):
        return value.date()
    return datetime.strptime(value, "%Y-%m-%d").date()
