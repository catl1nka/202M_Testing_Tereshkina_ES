"""
Модульные тесты для функции get_triangle_type с использованием unittest
"""

import unittest
import sys
import os

# Добавляем путь к текущей директории для импорта
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))

from треугольник_функ import get_triangle_type, IncorrectTriangleSides


class TestTriangleFunction(unittest.TestCase):
    """Класс с тестами для функции определения типа треугольника"""

    # ========== ПОЗИТИВНЫЕ ТЕСТЫ ==========

    def test_equilateral(self):
        """Тест равностороннего треугольника"""
        self.assertEqual(get_triangle_type(7, 7, 7), "равносторонний")

    def test_equilateral_float(self):
        """Тест равностороннего треугольника с дробными числами"""
        self.assertEqual(get_triangle_type(5.5, 5.5, 5.5), "равносторонний")

    def test_isosceles_first(self):
        """Тест равнобедренного треугольника (равны a и b)"""
        self.assertEqual(get_triangle_type(5, 5, 3), "равнобедренный")

    def test_isosceles_second(self):
        """Тест равнобедренного треугольника (равны a и c)"""
        self.assertEqual(get_triangle_type(5, 3, 5), "равнобедренный")

    def test_isosceles_third(self):
        """Тест равнобедренного треугольника (равны b и c)"""
        self.assertEqual(get_triangle_type(3, 5, 5), "равнобедренный")

    def test_isosceles_float(self):
        """Тест равнобедренного треугольника с дробными числами"""
        self.assertEqual(get_triangle_type(4.2, 4.2, 3.1), "равнобедренный")

    def test_scalene(self):
        """Тест неравностороннего треугольника"""
        self.assertEqual(get_triangle_type(3, 4, 5), "неравносторонний")

    def test_scalene_float(self):
        """Тест неравностороннего треугольника с дробными числами"""
        self.assertEqual(get_triangle_type(2.5, 3.5, 5.0), "неравносторонний")

    # ========== НЕГАТИВНЫЕ ТЕСТЫ ==========

    def test_zero_side_first(self):
        """Тест с нулевой первой стороной"""
        with self.assertRaises(IncorrectTriangleSides):
            get_triangle_type(0, 4, 5)

    def test_zero_side_second(self):
        """Тест с нулевой второй стороной"""
        with self.assertRaises(IncorrectTriangleSides):
            get_triangle_type(4, 0, 5)

    def test_zero_side_third(self):
        """Тест с нулевой третьей стороной"""
        with self.assertRaises(IncorrectTriangleSides):
            get_triangle_type(4, 5, 0)

    def test_negative_side_first(self):
        """Тест с отрицательной первой стороной"""
        with self.assertRaises(IncorrectTriangleSides):
            get_triangle_type(-1, 4, 5)

    def test_negative_side_second(self):
        """Тест с отрицательной второй стороной"""
        with self.assertRaises(IncorrectTriangleSides):
            get_triangle_type(4, -2, 5)

    def test_negative_side_third(self):
        """Тест с отрицательной третьей стороной"""
        with self.assertRaises(IncorrectTriangleSides):
            get_triangle_type(4, 5, -3)

    def test_triangle_inequality_first(self):
        """Тест нарушения неравенства треугольника (a + b <= c)"""
        with self.assertRaises(IncorrectTriangleSides):
            get_triangle_type(1, 2, 10)

    def test_triangle_inequality_second(self):
        """Тест нарушения неравенства треугольника (a + c <= b)"""
        with self.assertRaises(IncorrectTriangleSides):
            get_triangle_type(1, 10, 2)

    def test_triangle_inequality_third(self):
        """Тест нарушения неравенства треугольника (b + c <= a)"""
        with self.assertRaises(IncorrectTriangleSides):
            get_triangle_type(10, 1, 2)

    def test_degenerate_triangle_first(self):
        """Тест вырожденного треугольника (a + b = c)"""
        with self.assertRaises(IncorrectTriangleSides):
            get_triangle_type(1, 2, 3)


if __name__ == "__main__":
    print("=" * 60)
    print("ЗАПУСК ТЕСТОВ UNITTEST ДЛЯ ФУНКЦИИ get_triangle_type")
    print("=" * 60)
    unittest.main(verbosity=2)