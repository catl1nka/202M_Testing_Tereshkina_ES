"""
Модуль с классом Triangle для работы с треугольниками
"""


class IncorrectTriangleSides(Exception):
    """Исключение, выбрасываемое при некорректных сторонах треугольника"""

    def __init__(self, message="Некорректные стороны треугольника"):
        self.message = message
        super().__init__(self.message)


class Triangle:
    """
    Класс, описывающий треугольник.

    Атрибуты:
        side1 (float): первая сторона треугольника
        side2 (float): вторая сторона треугольника
        side3 (float): третья сторона треугольника
    """

    def __init__(self, side1, side2, side3):
        """
        Конструктор класса Triangle.

        Параметры:
            side1 (float): первая сторона
            side2 (float): вторая сторона
            side3 (float): третья сторона

        Исключения:
            IncorrectTriangleSides: если стороны некорректны
        """
        self.side1 = side1
        self.side2 = side2
        self.side3 = side3

        self._validate_sides()

    def _validate_sides(self):
        """
        Проверяет корректность сторон треугольника.

        Исключения:
            IncorrectTriangleSides: если стороны некорректны
        """
        # Проверка типа данных
        if not all(isinstance(side, (int, float)) for side in [self.side1, self.side2, self.side3]):
            raise IncorrectTriangleSides("Стороны должны быть числами")

        # Проверка на положительность
        if self.side1 <= 0 or self.side2 <= 0 or self.side3 <= 0:
            raise IncorrectTriangleSides("Стороны должны быть положительными числами")

        # Проверка неравенства треугольника
        if (self.side1 + self.side2 <= self.side3 or
                self.side1 + self.side3 <= self.side2 or
                self.side2 + self.side3 <= self.side1):
            raise IncorrectTriangleSides("Нарушение неравенства треугольника")

    def triangle_type(self):
        """
        Определяет тип треугольника.

        Возвращает:
            str: "равносторонний", "равнобедренный" или "неравносторонний"
        """
        if self.side1 == self.side2 == self.side3:
            return "равносторонний"
        elif (self.side1 == self.side2 or
              self.side1 == self.side3 or
              self.side2 == self.side3):
            return "равнобедренный"
        else:
            return "неравносторонний"

    def perimeter(self):
        """
        Вычисляет периметр треугольника.

        Возвращает:
            float: периметр треугольника
        """
        return self.side1 + self.side2 + self.side3

    def __repr__(self):
        """Строковое представление объекта"""
        return f"Triangle({self.side1}, {self.side2}, {self.side3})"

    def __str__(self):
        """Пользовательское строковое представление"""
        return f"Треугольник со сторонами: {self.side1}, {self.side2}, {self.side3}"


def main():
    """Демонстрация работы класса Triangle"""
    triangles = [
        (3, 4, 5),  # неравносторонний
        (5, 5, 3),  # равнобедренный
        (7, 7, 7),  # равносторонний
        (2.5, 3.5, 5.0)  # неравносторонний
    ]

    print("=" * 50)
    print("ДЕМОНСТРАЦИЯ РАБОТЫ КЛАССА TRIANGLE")
    print("=" * 50)

    for sides in triangles:
        try:
            t = Triangle(*sides)
            print(f"\n{t}")
            print(f"  Тип: {t.triangle_type()}")
            print(f"  Периметр: {t.perimeter()}")
        except IncorrectTriangleSides as e:
            print(f"\nОшибка для сторон {sides}: {e}")

    print("\n" + "=" * 50)
    print("ПРОВЕРКА НЕКОРРЕКТНЫХ ТРЕУГОЛЬНИКОВ")
    print("=" * 50)

    invalid_triangles = [
        (0, 4, 5),  # нулевая сторона
        (-1, 4, 5),  # отрицательная сторона
        (1, 2, 10),  # нарушение неравенства
        (1, 2, 3)  # вырожденный
    ]

    for sides in invalid_triangles:
        try:
            t = Triangle(*sides)
            print(f"\n{t} - создан (ОШИБКА, не должно быть)")
        except IncorrectTriangleSides as e:
            print(f"\nСтороны {sides} - ОШИБКА: {e}")


if __name__ == "__main__":
    main()