# === Stage 16: Месячный отчёт ===
# Project: SkinCareLog
import calendar
from datetime import datetime, timedelta


def _parse_date(value):
    for fmt in ("%Y-%m-%d", "%d.%m.%Y", "%Y-%m.%d"):
        try:
            return datetime.strptime(value, fmt).date()
        except (ValueError, TypeError):
            continue
    raise ValueError(f"Неверная дата: {value!r}")


def _bucket_month(day):
    return day.year, day.month


def _bucket_label(month):
    return calendar.month_name[month].title()


def _bucket_days(days):
    buckets = {}
    for day in days:
        key = _bucket_month(day)
        buckets.setdefault(key, []).append(day)
    return buckets


def build_report(entries, reference=None):
    """Собирает месячный отчёт с суммарными показателями.

    entries: список объектов с полями date (str) и reaction (str).
    reference: список за предыдущий месяц для сравнения (опционально).
    """
    if reference is None:
        reference = []

    days = [_parse_date(e.date) for e in entries]
    buckets = _bucket_days(days)
    keys = sorted(buckets.keys(), key=lambda k: (k[1], k[0]))

    summary = {"total_days": len(days), "reacted_days": 0}
    for day_list in buckets.values():
        summary["reacted_days"] += sum(
            1 for d in day_list if getattr(d, "reaction", None)
        )

    report = {
        "label": _bucket_label(keys[-1][1]) if keys else None,
        "summary": summary,
        "by_day": {},
        "comparison": None,
    }

    for key, day_list in buckets.items():
        label = _bucket_label(key[1])
        report["by_day"][label] = {
            "days": len(day_list),
            "reacted_days": sum(
                1 for d in day_list if getattr(d, "reaction", None)
            ),
            "reactions": {},
        }
        for d in day_list:
            reaction = getattr(d, "reaction", None) or "без"
            report["by_day"][label]["reactions"][reaction] = (
                report["by_day"][label]["reactions"].get(reaction, 0) + 1
            )

    report["comparison"] = compare_months(
        report["summary"], _summarize(reference)
    )
    return report


def _summarize(entries):
    days = [_parse_date(e.date) for e in entries]
    reacted = sum(1 for e in entries if getattr(e, "reaction", None))
    return {"total_days": len(days), "reacted_days": reacted}


def compare_months(current, previous):
    if not previous:
        return {"note": "Нет данных за прошлый месяц", "delta": None}

    total_delta = current["total_days"] - previous["total_days"]
    reaction_delta = current["reacted_days"] - previous["reacted_days"]
    previous
