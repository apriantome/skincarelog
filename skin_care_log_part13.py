# === Stage 13: История изменений ===
# Project: SkinCareLog
class SkinCareHistory:
    def __init__(self):
        self.changes = []

    def add_change(self, product_name, change_type, description, timestamp=None):
        if timestamp is None:
            timestamp = datetime.now()
        change = {
            "product_name": product_name,
            "change_type": change_type,
            "description": description,
            "timestamp": timestamp,
        }
        self.changes.append(change)
        return change

    def get_changes(self, product_name=None, change_type=None):
        result = []
        for change in self.changes:
            if product_name is not None and change["product_name"] != product_name:
                continue
            if change_type is not None and change["change_type"] != change_type:
                continue
            result.append(change)
        return result

    def get_latest_change(self, product_name):
        changes = self.get_changes(product_name)
        if not changes:
            return None
        return max(changes, key=lambda c: c["timestamp"])

    def format_history(self, product_name, limit=10):
        changes = self.get_changes(product_name)
        changes = sorted(changes, key=lambda c: c["timestamp"], reverse=True)
        lines = []
        for change in changes[:limit]:
            ts = change["timestamp"].strftime("%Y-%m-%d %H:%M:%S")
            lines.append(
                f"  [{ts}] {change['change_type']}: {change['description']}"
            )
        return "\n".join(lines)


class SkinCareProduct:
    def __init__(self, name, product_type, opened_date=None, expiry_date=None):
        self.name = name
        self.product_type = product_type
        self.opened_date = opened_date
        self.expiry_date = expiry_date
        self.history = SkinCareHistory()

    def add_change(self, change_type, description, timestamp=None):
        self.history.add_change(self.name, change_type, description, timestamp)

    def get_history(self, product_name=None, change_type=None):
        return self.history.get_changes(product_name, change_type)

    def get_latest_change(self):
        return self.history.get_latest_change(self.name)

    def print_history(self, limit=10):
        lines = ["История изменений для «{}»:".format(self.name)]
        lines.append(self.history.format_history(self.name, limit))
        print("\n".join(lines))


if __name__ == "__main__":
    product = SkinCareProduct("Увлажняющий крем", "cream")
    product.add_change("opened", "Средство открыто")
    product.add_change("note", "Появилась легкая шелушащаяся реакция")
    product.print_history()
