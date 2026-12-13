# === Stage 17: Скользящее среднее ===
# Project: SkinCareLog
from collections import deque


def moving_average(values, window):
    if window <= 0:
        raise ValueError("Окно скользящего среднего должно быть положительным")
    if not values:
        return []
    result = []
    queue = deque(maxlen=window)
    running_sum = 0.0
    for value in values:
        running_sum += value
        if len(queue) == window:
            running_sum -= queue[0]
        queue.append(value)
        result.append(running_sum / len(queue))
    return result


def moving_average_by_product(records, field, window):
    grouped = {}
    for record in records:
        key = record.get("product")
        value = record.get(field)
        if key is not None and value is not None:
            grouped.setdefault(key, []).append(value)
    averages = {}
    for key, values in grouped.items():
        averages[key] = moving_average(sorted(values), window)
    return averages
