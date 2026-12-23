from knights import knight_move, knights_collision, validate


def read_cell(label):
    while True:
        try:
            cell = tuple(map(int, input(label).split()))
            validate(cell)
            return cell
        except ValueError:
            print("Введите два целых числа от 1 до 8 через пробел.")


def main():
    while True:
        print("1. Кратчайший путь   2. Встреча коней   0. Выход")
        choice = input("Ваш выбор: ").strip()
        if choice == "0":
            return
        if choice not in ("1", "2"):
            print("Выберите 0, 1 или 2.")
            continue
        a = read_cell("Первая клетка (x y): ")
        b = read_cell("Вторая клетка (x y): ")
        if choice == "1":
            print("Минимум ходов:", knight_move(a, b))
        else:
            while a == b:
                b = read_cell("Укажите другую клетку: ")
            rounds = knights_collision(a, b)
            if rounds == -1:
                print("Встреча невозможна.")
            else:
                print("Ходов каждого коня до встречи:", rounds)


if __name__ == "__main__":
    try:
        main()
    except (EOFError, KeyboardInterrupt):
        print()
