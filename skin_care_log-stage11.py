# === Stage 11: Избранное ===
# Project: SkinCareLog
from datetime import date


class Favorite:
    def __init__(self, product, is_favorite):
        self.product = product
        self.is_favorite = is_favorite

    def toggle_favorite(self):
        self.is_favorite = not self.is_favorite

    def __repr__(self):
        return f"Favorite(product={self.product.name!r}, is_favorite={self.is_favorite})"


def add_favorite(products, product_name):
    for product in products:
        if product.name == product_name:
            favorite = Favorite(product, True)
            products.append(favorite)
            return favorite
    return None


def remove_favorite(products, product_name):
    for favorite in products:
        if isinstance(favorite, Favorite) and favorite.product.name == product_name:
            favorite.toggle_favorite()
            return favorite
    return None


def get_favorite_products(products):
    return [favorite.product for favorite in products if isinstance(favorite, Favorite) and favorite.is_favorite]


def set_favorite_status(products, product_name, is_favorite):
    for favorite in products:
        if isinstance(favorite, Favorite) and favorite.product.name == product_name:
            favorite.is_favorite = is_favorite
            return favorite
    return None


if __name__ == "__main__":
    products = [
        {"name": "Увлажняющий крем", "type": "Крем", "opened": date(2024, 1, 15), "expiry": date(2025, 1, 15)},
        {"name": "Сыворотка с витамином С", "type": "Сыворотка", "opened": date(2024, 2, 1), "expiry": date(2025, 2, 1)},
        {"name": "Тоник", "type": "Тоник", "opened": date(2024, 3, 10), "expiry": date(2025, 3, 10)},
    ]

    add_favorite(products, "Увлажняющий крем")
    add_favorite(products, "Сыворотка с витамином С")
    remove_favorite(products, "Тоник")
    print(get_favorite_products(products))
