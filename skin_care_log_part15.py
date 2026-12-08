# === Stage 15: Недельный отчёт ===
# Project: SkinCareLog
from datetime import datetime, timedelta


def _week_range(reference: datetime) -> tuple[datetime, datetime]:
    start = reference - timedelta(days=reference.weekday())
    end = start + timedelta(days=6)
    return start, end


def _day_label(day: datetime) -> str:
    return day.strftime("%a %d.%m")


def weekly_report(applications, reference: datetime) -> str:
    """Формирует текстовый отчёт за неделю по применению средств.

    applications: список кортежей (средство, день применения, реакция).
    """
    start, end = _week_range(reference)
    rows = sorted(
        (a["day"], a["product"]["name"], a["reaction"])
        for a in applications
        if start <= a["day"] <= end
    )
    lines = [
        "Недельный отчёт по уходу за кожей",
        "=" * 40,
        f"Период: {_day_label(start)} - {_day_label(end)}",
        f"Применений за неделю: {len(rows)}",
        "",
    ]
    if not rows:
        lines.append("За неделю применения не зафиксированы.")
        return "\n".join(lines)

    lines.append(f"{'День':<12} {'Средство':<24} {'Реакция'}")
    lines.append("-" * 40)
    for day, name, reaction in rows:
        lines.append(f"{_day_label(day):<12} {name:<24} {reaction}")
    return "\n".join(lines)


def reaction_summary(applications, reference: datetime) -> str:
    """Краткая сводка по типам реакций за неделю."""
    start, end = _week_range(reference)
    counts: dict[str, int] = {}
    for a in applications:
        if start <= a["day"] <= end:
            counts[a["reaction"]] = counts.get(a["reaction"], 0) + 1
    if not counts:
        return ""
    lines = ["Сводка по реакциям за неделю:", "=" * 30]
    for reaction, total in sorted(counts.items(), key=lambda kv: -kv[1]):
        lines.append(f"{reaction:<15} {total} раз(а)")
    return "\n".join(lines)
