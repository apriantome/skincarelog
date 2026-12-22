# === Stage 20: Текстовая гистограмма ===
# Project: SkinCareLog
from collections import Counter


def _parse_date_to_days(date_str):
    try:
        year, month, day = (int(x) for x in date_str.split("-"))
        return year * 365 + month * 31 + day
    except (ValueError, AttributeError):
        return None


def build_opening_histogram(applications, buckets=12):
    values = []
    for app in applications:
        parsed = _parse_date_to_days(app.get("date_opened"))
        if parsed is not None:
            values.append(parsed)

    if not values:
        return "Нет данных о дате открытия.\n"

    min_val, max_val = min(values), max(values)
    span = max_val - min_val + 1

    hist = [0] * buckets
    for value in values:
        index = int((value - min_val) / span * buckets)
        index = min(buckets - 1, index)
        hist[index] += 1

    max_count = max(hist)
    if max_count == 0:
        return "Нет данных о дате открытия.\n"

    labels = []
    for i in range(buckets):
        label = f"{min_val + i * span // buckets}"
        labels.append(label)

    lines = ["Распределение даты открытия:", "=" * 40, ""]
    for i in range(buckets):
        bar = "#" * hist[i]
        lines.append(f"{labels[i]:>20} | {bar} ({hist[i]} применений)")

    lines.append("")
    lines.append(f"Диапазон: {min_val}-{max_val} дней")
    lines.append(f"Всего применений: {len(values)}")
    return "\n".join(lines)


def print_opening_histogram(applications):
    print(build_opening_histogram(applications))
