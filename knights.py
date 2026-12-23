from collections import deque
from typing import Tuple


def validate(cell):
    if (not isinstance(cell, tuple) or len(cell) != 2 or
            any(type(n) is not int or not 1 <= n <= 8 for n in cell)):
        raise ValueError("Нужны две целые координаты от 1 до 8.")


def knight_move(start: Tuple[int, int],
                finish: Tuple[int, int]) -> int:
    """Минимальное число ходов между клетками."""
    validate(start)
    validate(finish)
    queue = deque([(start, 0)])
    seen = {start}
    steps = ((1, 2), (1, -2), (-1, 2), (-1, -2),
             (2, 1), (2, -1), (-2, 1), (-2, -1))
    while queue:
        (x, y), distance = queue.popleft()
        if (x, y) == finish:
            return distance
        for dx, dy in steps:
            a, b = x + dx, y + dy
            if 1 <= a <= 8 and 1 <= b <= 8 and (a, b) not in seen:
                seen.add((a, b))
                queue.append(((a, b), distance + 1))
    raise RuntimeError("Путь не найден.")


def knights_collision(first: Tuple[int, int],
                      second: Tuple[int, int]) -> int:
    """Оба коня ходят одновременно. При невозможности вернуть -1."""
    distance = knight_move(first, second)
    if distance == 0:
        raise ValueError("Начальные клетки должны различаться.")
    if distance % 2:
        return -1
    return distance // 2
