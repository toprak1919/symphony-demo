"""Tests for the calculator."""

from app import add, subtract, multiply, divide


def test_add():
    assert add(2, 3) == 5
    assert add(-1, 1) == 0


def test_subtract():
    assert subtract(10, 4) == 6
    assert subtract(0, 0) == 0


def test_multiply():
    assert multiply(5, 6) == 30
    assert multiply(0, 100) == 0


def test_divide():
    assert divide(15, 3) == 5.0
    assert divide(10, 2) == 5.0
