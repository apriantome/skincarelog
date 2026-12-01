# === Stage 12: Смена статуса ===
# Project: SkinCareLog
from datetime import date


ALLOWED_TRANSITIONS = {
    "new": {"used": "Начато", "discarded": "Отказался", "expired": "Истекло"},
    "used": {"discarded": "Брошено", "expired": "Истекло"},
    "discarded": set(),
    "expired": set(),
}


class InvalidTransition(Exception):
    pass


class SkinCareProduct:
    def __init__(self, name, kind, opened, expiry):
        self.name = name
        self.kind = kind
        self.opened = opened
        self.expiry = expiry
        self.status = "new"
        self.reasons = []

    def change_status(self, new_status, reason):
        if new_status == self.status:
            raise InvalidTransition(
                f"Средство уже в статусе {self.status!r}, переподтверждать переход не нужно"
            )
        allowed = ALLOWED_TRANSITIONS.get(self.status, set())
        if new_status not in allowed:
            raise InvalidTransition(
                f"Переход из {self.status!r} в {new_status!r} невозможен. Разрешены: {sorted(allowed)}"
            )
        if reason:
            self.reasons.append(reason)
        self.status = new_status
        return self.status
