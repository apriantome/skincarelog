# === Stage 22: Календарная сетка ===
# Project: SkinCareLog
from datetime import date


def format_usage_grid(applications, year, month):
    first_day = date(year, month, 1)
    calendar_first = date(year, month - (first_day.weekday() + 1) % 7, 1)
    start = calendar_first - date(1, 0, calendar_first.weekday())
    rows = []
    for row in range(6):
        cells = []
        for col in range(7):
            day = start + date(1, 0, row * 7 + col)
            day_number = day.day
            marker = ""
            for application in applications:
                if application["date"] == day:
                    marker = application.get("symbol", "*")
            cells.append(f"{day_number:<2}{marker}")
        rows.append(" ".join(cells))
    return "\n".join(rows)


def render_month(applications, year, month):
    header = f"{year}-{month:02d}"
    grid = format_usage_grid(applications, year, month)
    return f"=== {header} ===\n{grid}"


if __name__ == "__main__":
    data = [
        {"date": date(2024, 1, 15), "symbol": "A"},
        {"date": date(2024, 1, 16), "symbol": "B"},
        {"date": date(2024, 1, 22), "symbol": "A"},
        {"date": date(2024, 1, 23), "symbol": "C"},
    ]
    print(render_month(data, 2024, 1))
