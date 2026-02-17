"""
Модуль для решения квадратных уравнений ax^2 + bx + c = 0
Возвращает корни, отсортированные по возрастанию
"""

import math
from typing import Union, Tuple


def solve_quadratic(a: float, b: float, c: float) -> Union[Tuple[float, ...], str]:
    """
    Решает квадратное уравнение ax^2 + bx + c = 0

    Параметры:
        a (float): коэффициент при x^2
        b (float): коэффициент при x
        c (float): свободный член

    Возвращает:
        Tuple[float, ...]: кортеж корней, отсортированных по возрастанию
        str: "inf" для случая бесконечного множества решений (a=b=c=0)

    Примеры:
        >>> solve_quadratic(1, -3, 2)
        (1.0, 2.0)
        >>> solve_quadratic(1, -4, 4)
        (2.0,)
        >>> solve_quadratic(1, 2, 5)
        ()
        >>> solve_quadratic(0, 1, 1)
        (-1.0,)
        >>> solve_quadratic(0, 0, 5)
        ()
        >>> solve_quadratic(0, 0, 0)
        'inf'
    """
    # Случай бесконечного множества решений
    if a == 0 and b == 0 and c == 0:
        return "inf"

    # Случай линейного уравнения
    if a == 0:
        if b == 0:  # Уравнение вида 0*x + c = 0
            return ()  # Нет решений
        # Уравнение вида bx + c = 0
        x = -c / b
        return (x,)

    # Квадратное уравнение
    discriminant = b ** 2 - 4 * a * c

    if discriminant < 0:
        return ()  # Нет действительных корней

    if discriminant == 0:
        x = -b / (2 * a)
        return (x,)

    # Два различных корня
    sqrt_d = math.sqrt(discriminant)
    x1 = (-b - sqrt_d) / (2 * a)
    x2 = (-b + sqrt_d) / (2 * a)

    # Возвращаем корни в порядке возрастания
    return (min(x1, x2), max(x1, x2))


def main():
    """Демонстрация работы функции"""
    test_cases = [
        (1, -3, 2),  # два корня
        (1, -4, 4),  # один корень
        (1, 2, 5),  # нет корней
        (0, 1, 1),  # линейное уравнение
        (0, 0, 5),  # нет решений
        (0, 0, 0),  # бесконечно много решений
    ]

    for a, b, c in test_cases:
        result = solve_quadratic(a, b, c)
        print(f"Уравнение {a}x^2 + {b}x + {c} = 0 -> Корни: {result}")


if __name__ == "__main__":
    main()