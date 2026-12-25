"""Вариант 4: два способа измерить расстояние между прямоугольниками."""

from math import hypot


# Расстояние между центрами прямоугольников
def cg_distance(x1, y1, x2, y2, x3, y3, x4, y4) -> float:
    # Вычисление координат центров двух прямоугольников
    cx1 = (x1 + x2) / 2
    cy1 = (y1 + y2) / 2
    cx2 = (x3 + x4) / 2
    cy2 = (y3 + y4) / 2

    # Вычисление и округление расстояния между центрами
    return round(hypot(cx2 - cx1, cy2 - cy1), 2)


# Сумма расстояний между соответствующими углами прямоугольников
def corner_distance(x1, y1, x2, y2, x3, y3, x4, y4) -> float:
    # Расстояние между верхними левыми углами
    top_left = hypot(x1 - x3, y1 - y3)

    # Расстояние между нижними правыми углами
    bottom_right = hypot(x2 - x4, y2 - y4)

    # Суммирование расстояний и округление результата
    return round(top_left + bottom_right, 2)


# Демонстрация работы функций на примерах
if __name__ == "__main__":
    examples = [
        (1, 2, 3, 0, 3, 4, 5, 2),
        (-1, 1, 1, -1, -2, 2, 2, -2),
        (-3, 3, 0, 0, -2, 3, 0, 0),
    ]

    for coordinates in examples:
        print(f"Координаты: {coordinates}")
        print(f"Расстояние между центрами: {cg_distance(*coordinates):.2f}")
        print(f"Сумма расстояний между углами: {corner_distance(*coordinates):.2f}")
        print()

