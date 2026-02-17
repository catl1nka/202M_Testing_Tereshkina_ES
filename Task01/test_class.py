"""
Тесты для класса Triangle с использованием pytest
Запуск: pytest test_class.py -v
"""

import pytest
import sys
import os

# Добавляем путь к текущей директории для импорта
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))

from треугольник_класс import Triangle, IncorrectTriangleSides


# ========== ФИКСТУРЫ ==========

@pytest.fixture
def valid_scalene_triangle():
    """Фикстура с корректным неравносторонним треугольником"""
    return Triangle(3, 4, 5)


@pytest.fixture
def valid_isosceles_triangle():
    """Фикстура с корректным равнобедренным треугольником"""
    return Triangle(5, 5, 3)


@pytest.fixture
def valid_equilateral_triangle():
    """Фикстура с корректным равносторонним треугольником"""
    return Triangle(7, 7, 7)


# ========== ПОЗИТИВНЫЕ ТЕСТЫ ДЛЯ КОНСТРУКТОРА ==========

def test_triangle_creation_scalene():
    """Тест создания неравностороннего треугольника"""
    t = Triangle(3, 4, 5)
    assert t.side1 == 3
    assert t.side2 == 4
    assert t.side3 == 5


def test_triangle_creation_isosceles():
    """Тест создания равнобедренного треугольника"""
    t = Triangle(5, 5, 3)
    assert t.side1 == 5
    assert t.side2 == 5
    assert t.side3 == 3


def test_triangle_creation_equilateral():
    """Тест создания равностороннего треугольника"""
    t = Triangle(7, 7, 7)
    assert t.side1 == 7
    assert t.side2 == 7
    assert t.side3 == 7


def test_triangle_creation_float():
    """Тест создания треугольника с дробными сторонами"""
    t = Triangle(2.5, 3.5, 5.0)
    assert t.side1 == 2.5
    assert t.side2 == 3.5
    assert t.side3 == 5.0


# ========== НЕГАТИВНЫЕ ТЕСТЫ ДЛЯ КОНСТРУКТОРА ==========

def test_invalid_zero_side():
    """Тест с нулевой стороной"""
    with pytest.raises(IncorrectTriangleSides):
        Triangle(0, 4, 5)


def test_invalid_negative_side():
    """Тест с отрицательной стороной"""
    with pytest.raises(IncorrectTriangleSides):
        Triangle(-1, 4, 5)


def test_invalid_triangle_inequality():
    """Тест нарушения неравенства треугольника"""
    with pytest.raises(IncorrectTriangleSides):
        Triangle(1, 2, 10)


def test_invalid_degenerate_triangle():
    """Тест вырожденного треугольника"""
    with pytest.raises(IncorrectTriangleSides):
        Triangle(1, 2, 3)


# ========== ТЕСТЫ МЕТОДА TRIANGLE_TYPE ==========

def test_type_equilateral(valid_equilateral_triangle):
    """Тест метода triangle_type для равностороннего треугольника"""
    assert valid_equilateral_triangle.triangle_type() == "равносторонний"


def test_type_isosceles(valid_isosceles_triangle):
    """Тест метода triangle_type для равнобедренного треугольника"""
    assert valid_isosceles_triangle.triangle_type() == "равнобедренный"


def test_type_scalene(valid_scalene_triangle):
    """Тест метода triangle_type для неравностороннего треугольника"""
    assert valid_scalene_triangle.triangle_type() == "неравносторонний"


@pytest.mark.parametrize("sides,expected", [
    ((5, 5, 5), "равносторонний"),
    ((10, 10, 10), "равносторонний"),
    ((5, 5, 3), "равнобедренный"),
    ((5, 3, 5), "равнобедренный"),
    ((3, 5, 5), "равнобедренный"),
    ((3, 4, 5), "неравносторонний"),
    ((6, 8, 10), "неравносторонний"),
])
def test_type_parametrized(sides, expected):
    """Параметризованный тест метода triangle_type"""
    t = Triangle(*sides)
    assert t.triangle_type() == expected


# ========== ТЕСТЫ МЕТОДА PERIMETER ==========

def test_perimeter_scalene(valid_scalene_triangle):
    """Тест периметра неравностороннего треугольника"""
    assert valid_scalene_triangle.perimeter() == 12


def test_perimeter_isosceles(valid_isosceles_triangle):
    """Тест периметра равнобедренного треугольника"""
    assert valid_isosceles_triangle.perimeter() == 13


def test_perimeter_equilateral(valid_equilateral_triangle):
    """Тест периметра равностороннего треугольника"""
    assert valid_equilateral_triangle.perimeter() == 21


@pytest.mark.parametrize("sides,expected_perimeter", [
    ((3, 4, 5), 12),
    ((5, 5, 3), 13),
    ((7, 7, 7), 21),
    ((2.5, 3.5, 5.0), 11.0),
    ((100, 100, 150), 350),
])
def test_perimeter_parametrized(sides, expected_perimeter):
    """Параметризованный тест метода perimeter"""
    t = Triangle(*sides)
    assert t.perimeter() == expected_perimeter


# ========== ТЕСТЫ НА ГРАНИЧНЫЕ ЗНАЧЕНИЯ ==========

def test_boundary_very_small():
    """Тест с очень маленькими, но корректными значениями"""
    t = Triangle(0.001, 0.001, 0.001)
    assert t.triangle_type() == "равносторонний"
    assert abs(t.perimeter() - 0.003) < 1e-10


def test_boundary_very_large():
    """Тест с очень большими, но корректными значениями"""
    t = Triangle(1e6, 1e6, 1.5e6)
    assert t.triangle_type() == "равнобедренный"
    assert t.perimeter() == 3.5e6