# === Stage 24: Взвешенный рейтинг ===
# Project: SkinCareLog
from __future__ import annotations

from dataclasses import dataclass, field
from typing import Dict, Iterable, Mapping, Tuple


@dataclass(frozen=True, slots=True)
class RatingWeights:
    """Веса показателей для взвешенного рейтинга средства.

    Сумма весов не обязательно должна быть единицей; при вычислении
    рейтинга применяется нормализация, поэтому явные значения не критичны.
    """

    efficacy: float = 0.0
    texture: float = 0.0
    price: float = 0.0
    safety: float = 0.0
    availability: float = 0.0

    def total(self) -> float:
        return sum(self.values())

    def normalized(self) -> Mapping[str, float]:
        total = self.total()
        if total <= 0:
            return {key: 0.0 for key, _ in self._pairs()}
        return {key: weight / total for key, weight in self._pairs()}


@dataclass(frozen=True, slots=True)
class Score:
    """Отдельный показатель качества средства в диапазоне 0..100."""

    key: str
    value: float

    def as_fraction(self) -> float:
        return max(0.0, min(1.0, self.value / 100.0))


@dataclass(frozen=True, slots=True)
class WeightedRating:
    """Результат взвешенного суммирования показателей средства."""

    name: str
    scores: Mapping[str, Score]
    weights: RatingWeights
    value: float
    breakdown: Dict[str, float] = field(default_factory=dict)


def _pairs() -> Iterable[Tuple[str, float]]:
    yield "efficacy", "efficacy"
    yield "texture", "texture"
    yield "price", "price"
    yield "safety", "safety"
    yield "availability", "availability"


def weighted_rating(
    name: str,
    scores: Mapping[str, Score],
    weights: RatingWeights,
) -> WeightedRating:
    """Вычисляет взвешенный рейтинг средства.

    Каждая оценка переводится в долю (0..1) и умножается на соответствующий
    вес. При отсутствии веса для какого-либо показателя он не участвует в
    вычислении. Результат нормализуется относительно суммы весов.
    """

    normalized = weights.normalized()
    breakdown: Dict[str, float] = {}
    total = 0.0
    for key, score in scores.items():
        weight = normalized.get(key, 0.0)
        contribution = weight * score.as_fraction()
        breakdown[key] = contribution
        total += contribution

    value = total * 100.0 if weights.total() > 0 else 0.0

    return WeightedRating(
        name=name,
        scores=scores,
        weights=weights,
        value=value,
        breakdown=breakdown,
    )


def rank_products(
    products: Iterable[Mapping[str, object]],
    scores_map: Mapping[object, Mapping[str, Score]],
    weights: RatingWeights,
) -> list[WeightedRating]:
    """Сортирует список средств по взвешенному рейтингу по убыванию."""

    ratings = [
        weighted_rating(name, scores_map.get(product, {}), weights)
        for name, product in products.items()
    ]
    return sorted(ratings, key=lambda rating: rating.value, reverse=True)
