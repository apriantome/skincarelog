# === Stage 18: Срок годности ===
# Project: SkinCareLog
from datetime import date


def parse_open_date(s):
    year, month, day = s.split("-")
    return date(int(year), int(month), int(day))


def parse_expiry_date(s):
    year, month, day = s.split("-")
    return date(int(year), int(month), int(day))


def parse_quantity(s):
    return float(s)


def parse_days(s):
    return int(s)


def build_product(raw):
    return {
        "name": raw["name"],
        "type": raw["type"],
        "opened": parse_open_date(raw["opened"]),
        "expiry": parse_expiry_date(raw["expiry"]),
        "quantity": parse_quantity(raw["quantity"]),
        "days": parse_days(raw["days"]),
    }


def is_expired(product, today=None):
    if today is None:
        today = date.today()
    return product["expiry"] <= today


def is_expiring_soon(product, days_left, today=None):
    if today is None:
        today = date.today()
    return (product["expiry"] - today).days <= days_left


def expired_products(products, today=None):
    return [p for p in products if is_expired(p, today)]


def expiring_soon(products, days_left=30, today=None):
    return [p for p in products if is_expiring_soon(p, days_left, today)]


def print_report(products, today=None):
    expired = expired_products(products, today)
    soon = expiring_soon(products, days_left=30, today=today)
    print("Средства, срок годности которых уже закончился:")
    for p in expired:
        print(f"  {p['name']} ({p['type']})")
    print("Средства, которые скоро закончатся (в течение 30 дней):")
    for p in soon:
        print(f"  {p['name']} ({p['type']})")


if __name__ == "__main__":
    sample = [
        {"name": "Увлажняющий крем", "type": "Крем", "opened": "2025-01-01",
         "expiry": "2025-12-31", "quantity": 50, "days": 120},
        {"name": "Сыворотка с витамином С", "type": "Сыворотка", "opened": "2025-03-01",
         "expiry": "2025-06-01", "quantity": 30, "days": 90},
        {"name": "Тоник", "type": "Тоник", "opened": "2025-07-01",
         "expiry": "2025-08-15", "quantity": 100, "days": 60},
    ]
    print_report(sample)
