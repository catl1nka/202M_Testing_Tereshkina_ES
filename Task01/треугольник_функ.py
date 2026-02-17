"""
Модуль с функцией определения типа треугольника по трём сторонам
Содержит doctest тесты в документации
"""


class IncorrectTriangleSides(Exception):
    """Исключение, выбрасываемое при некорректных сторонах треугольника"""
    pass


def get_triangle_type(side1, side2, side3):
    """
    Определяет тип треугольника по трём сторонам.

    Параметры:
        side1, side2, side3 (float): Длины сторон треугольника.

    Возвращает:
        str: Тип треугольника:
            - "равносторонний" - все стороны равны
            - "равнобедренный" - две стороны равны
            - "неравносторонний" - все стороны разные

    Исключения:
        IncorrectTriangleSides: Если стороны не удовлетворяют условиям треугольника:
            - любая сторона <= 0
            - нарушено неравенство треугольника (сумма любых двух сторон <= третьей)

    Примеры:
    Примеры:
        >>> get_triangle_type(7, 7, 7)
        'равносторонний'

        >>> get_triangle_type(5, 5, 3)
        'равнобедренный'

        >>> get_triangle_type(5, 3, 5)
        'равнобедренный'

        >>> get_triangle_type(3, 5, 5)
        'равнобедренный'

        >>> get_triangle_type(3, 4, 5)
        'неравносторонний'

        >>> get_triangle_type(2.5, 3.5, 5.0)
        'неравносторонний'

        >>> get_triangle_type(0, 4, 5)  # doctest: +IGNORE_EXCEPTION_DETAIL
        Traceback (most recent call last):
        ...
        IncorrectTriangleSides

        >>> get_triangle_type(-1, 4, 5)  # doctest: +IGNORE_EXCEPTION_DETAIL
        Traceback (most recent call last):
        ...
        IncorrectTriangleSides

        >>> get_triangle_type(1, 2, 10)  # doctest: +IGNORE_EXCEPTION_DETAIL
        Traceback (most recent call last):
        ...
        IncorrectTriangleSides

        >>> get_triangle_type(1, 2, 3)  # doctest: +IGNORE_EXCEPTION_DETAIL
        Traceback (most recent call last):
        ...
        IncorrectTriangleSides
    """
    # Проверка на положительность сторон
    if side1 <= 0 or side2 <= 0 or side3 <= 0:
        raise IncorrectTriangleSides("Стороны треугольника должны быть положительными числами")

    # Проверка неравенства треугольника
    if (side1 + side2 <= side3) or (side1 + side3 <= side2) or (side2 + side3 <= side1):
        raise IncorrectTriangleSides("Нарушение неравенства треугольника")

    # Определение типа треугольника
    if side1 == side2 == side3:
        return "равносторонний"
    elif side1 == side2 or side1 == side3 or side2 == side3:
        return "равнобедренный"
    else:
        return "неравносторонний"


def main():
    """Демонстрация работы функции"""
    test_cases = [
        (3, 4, 5),    # неравносторонний
        (5, 5, 3),    # равнобедренный
        (7, 7, 7),    # равносторонний
        (2.5, 3.5, 5.0),  # неравносторонний с дробными
        (0, 4, 5),    # некорректный
        (1, 2, 10),   # некорректный
    ]

    for sides in test_cases:
        try:
            result = get_triangle_type(*sides)
            print(f"Треугольник со сторонами {sides} - {result}")
        except IncorrectTriangleSides as e:
            print(f"Треугольник со сторонами {sides} - ОШИБКА: {e}")


if __name__ == "__main__":
    import doctest
    print("=" * 50)
    print("ЗАПУСК DOCTest ТЕСТОВ")
    print("=" * 50)
    doctest.testmod(verbose=True)

    print("\n" + "=" * 50)
    print("ДЕМОНСТРАЦИЯ РАБОТЫ ФУНКЦИИ")
    print("=" * 50)
    main()