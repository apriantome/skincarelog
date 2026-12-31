# === Stage 25: Активность по дням недели ===
# Project: SkinCareLog
from collections import defaultdict


# Карта активности по дням недели: текстовое представление того,
# в какие дни недели пользователем зафиксированы применения средств.
# Каждая строка соответствует дню недели и содержит список применений,
# отсортированный по названию средства для удобного чтения.


WEEKDAY_ORDER = {
    "Понедельник": 0,
    "Вторник": 1,
    "Среда": 2,
    "Четверг": 3,
    "Пятница": 4,
    "Суббота": 5,
    "Воскресенье": 6,
}


def build_activity_map_by_weekday(applications):
    """Формирует карту применений по дням недели из списка применений.

    applications: список словарей с ключами 'day' (строка дня недели)
                   и 'product' (название средства).
    Возвращает словарь: день недели -> список названий средств.
    """
    grouped = defaultdict(list)
    for application in applications:
        day = application.get("day")
        product = application.get("product", "неизвестно")
        grouped[day].append(product)
    for day in grouped:
        grouped[day].sort()
    return grouped


def format_activity_map_by_weekday(applications):
    """Формирует текстовое представление карты активности по дням недели.

    applications: список словарей с ключами 'day' и 'product'.
    Возвращает строку с отформатированным описанием активности.
    """
    grouped = build_activity_map_by_weekday(applications)
    lines = []
    for day, products in grouped.items():
        products_display = ", ".join(products)
        lines.append(f"{day}: {products_display}")
    return "\n".join(lines)


def print_activity_map_by_weekday(applications):
    """Выводит на экран текстовую карту активности по дням недели."""
    print(format_activity_map_by_weekday(applications))


if __name__ == "__main__":
    sample_applications = [
        {"day": "Понедельник", "product": "Умыватель"},
        {"day": "Понедельник", "product": "Сыворотка"},
        {"day": "Вторник", "product": "Умыватель"},
        {"day": "Среда", "product": "Крем"},
        {"day": "Среда", "product": "Сыворотка"},
        {"day": "Четверг", "product": "Крем"},
        {"day": "Пятница", "product": "Умыватель"},
        {"day": "Суббота", "product": "Маска"},
        {"day": "Воскресенье", "product": "Крем"},
    ]
    print_activity_map_by_weekday(sample_applications)
