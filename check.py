from itertools import product

from knights import knight_move, knights_collision

cells = list(product(range(1, 9), repeat=2))
edges = {a: {b for b in cells
             if sorted(abs(x - y) for x, y in zip(a, b)) == [1, 2]}
         for a in cells}
# Точные множества достижимости после каждого раунда.
layers = [{a: {a} for a in cells}]
for _ in range(6):
    layers.append({a: set().union(*(edges[b] for b in layers[-1][a]))
                   for a in cells})

for a, b in product(cells, repeat=2):
    dist = next(i for i, layer in enumerate(layers) if b in layer[a])
    assert knight_move(a, b) == dist
    if a != b:
        meet = next((i for i, row in enumerate(layers)
                     if row[a] & row[b]), -1)
        assert knights_collision(a, b) == meet

for bad in [(0, 1), (1, 9), (1,), ("a", 1), (True, 1), [1, 2]]:
    try:
        knight_move(bad, (1, 1))
    except ValueError:
        continue
    raise AssertionError(bad)
try:
    knights_collision((1, 1), (1, 1))
except ValueError:
    pass
else:
    raise AssertionError("Одинаковые клетки")
print("knight_move: 4096/4096")
print("knights_collision: 4032/4032")
print("Проверки ошибок: 7/7")
