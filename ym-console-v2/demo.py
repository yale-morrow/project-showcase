import math
from typing import Optional, Sequence

def pearson_r(xs: Sequence[float], ys: Sequence[float]) -> Optional[float]:
    if len(xs) != len(ys) or len(xs) < 2:
        return None
    mx, my = sum(xs) / len(xs), sum(ys) / len(ys)
    cov = sum((x - mx) * (y - my) for x, y in zip(xs, ys))
    denom = math.sqrt(sum((x - mx) ** 2 for x in xs) * sum((y - my) ** 2 for y in ys))
    return None if denom <= 1e-12 else max(-1.0, min(1.0, cov / denom))

sleep_hours = [7, 8, 6, 7, 9]
next_day_scores = [70, 80, 68, 62, 82]
print("Correlation:", round(pearson_r(sleep_hours, next_day_scores), 3))
assert pearson_r([1, 1], [2, 3]) is None
assert pearson_r([1, 2], [2, 1]) == -1
