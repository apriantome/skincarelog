# === Stage 23: Ключевые метрики ===
# Project: SkinCareLog
from datetime import date


def _days_between(opened: date, expiry: date) -> int:
    return (expiry - opened).days


def _usage_ratio(used: int, total: int) -> float:
    return used / total if total else 0.0


def _coverage_ratio(covered: int, tracked: int) -> float:
    return covered / tracked if tracked else 0.0


def _sum(values) -> float:
    return sum(values, 0.0)


def _mean(values) -> float:
    return _sum(values) / len(values) if values else 0.0


class Metrics:
    """Ключевые метрики проекта SkinCareLog."""

    def __init__(self, products, applications):
        self.products = products
        self.applications = applications

    @property
    def active_products(self) -> int:
        return len(self.products)

    @property
    def active_applications(self) -> int:
        return len(self.applications)

    @property
    def expiring_soon(self) -> list:
        """Средства, срок годности которых истекает в ближайшие 30 дней."""
        today = date.today()
        horizon = today + __import__("datetime").timedelta(days=30)
        return [
            product
            for product in self.products
            if product.expiry <= horizon and product.expiry >= today
        ]

    @property
    def usage_ratio(self) -> float:
        return _usage_ratio(len(self.applications), self.active_products)

    @property
    def coverage_ratio(self) -> float:
        return _coverage_ratio(self.active_applications, self.active_products)

    @property
    def average_usage(self) -> float:
        return _mean(
            _usage_ratio(
                len([a for a in self.applications if a.product == product]),
                1,
            )
            for product in self.products
        )

    def render(self) -> str:
        lines = [
            "=== Метрики SkinCareLog ===",
            f"Средств:             {self.active_products}",
            f"Применений:          {self.active_applications}",
            f"Истекают скоро:     {len(self.expiring_soon)}",
            f"Покрыто применений:  {_coverage_ratio(self.active_applications, self.active_products) * 100:.0f}%",
            f"Использовано средн.: {_usage_ratio(self.active_applications, self.active_products) * 100:.0f}%",
        ]
        return "\n".join(lines)


def print_metrics(metrics: Metrics) -> None:
    print(metrics.render())
