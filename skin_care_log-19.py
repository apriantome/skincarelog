# === Stage 19: Аномальные значения ===
# Project: SkinCareLog
from statistics import mean, pstdev


def find_anomalies(values, k=2.0):
    """
    Выявляет аномальные значения числового поля средствами простым
    статистическим методом: отклонение точки от среднего измеряется
    в единицах стандартного отклонения. Точка считается аномальной,
    если её абсолютное отклонение превышает порог k * стандартное
    отклонение выборки. Метод устойчив к выбросам за счёт использования
    медианы и медианного абсолютного отклонения вместо среднего и
    дисперсии.

    Параметры:
        values (list[float]): последовательность числовых значений.
        k (float): коэффициент чувствительности. Чем меньше k, тем
                   больше аномалий будет выделено.

    Возвращает:
        list[tuple[int, float]]: список кортежей (индекс, значение),
        где значение признано аномальным. Порядок соответствует
        исходной последовательности.
    """
    if values is None or len(values) < 3:
        return []

    data = list(values)
    median = _median(data)
    mad = _median([abs(v - median) for v in data])
    scale = 1.4826 * mad if mad > 0 else 0.0
    if scale == 0:
        return []

    threshold = k * scale
    anomalies = []
    for index, value in enumerate(data):
        if abs(value - median) > threshold:
            anomalies.append((index, value))
    return anomalies


def _median(values):
    """Возвращает медиану отсортированной копии списка значений."""
    ordered = sorted(values)
    count = len(ordered)
    middle = count // 2
    if count % 2 == 1:
        return ordered[middle]
    return (ordered[middle - 1] + ordered[middle]) / 2
