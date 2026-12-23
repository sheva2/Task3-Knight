from knights import knight_move, knights_collision

for target in [(3, 4), (3, 6), (4, 3), (4, 7),
               (6, 3), (6, 7), (7, 4), (7, 6)]:
    print(f"knight_move((5, 5), {target}) =", knight_move((5, 5), target))

for cell in [(1, 1), (8, 8), (2, 2)]:
    print(f"knight_move((1, 1), {cell}) =", knight_move((1, 1), cell))

for cell in [(3, 1), (8, 8), (2, 1)]:
    print(f"knights_collision((1, 1), {cell}) =",
          knights_collision((1, 1), cell))
