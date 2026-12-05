# === Stage 14: Просмотр истории ===
# Project: SkinCareLog
from datetime import date

class ProductView:
    def __init__(self, product):
        self.product = product

    def render(self):
        product = self.product
        opened = product.opened_date or "не указано"
        expiry = product.expiry_date or "не указано"
        line1 = f"{product.name} ({product.type})"
        line2 = f"открыто: {opened}, срок: {expiry}"
        return line1 + "\n" + line2

def format_product_compact(product):
    view = ProductView(product)
    return view.render()

class Product:
    def __init__(self, name, type, opened_date=None, expiry_date=None):
        self.name = name
        self.type = type
        self.opened_date = opened_date
        self.expiry_date = expiry_date

if __name__ == "__main__":
    sample = Product("CeraVe PM", "крем", date(2024, 1, 15), date(2025, 1, 15))
    print(format_product_compact(sample))
