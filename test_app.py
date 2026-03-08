"""Tests for the calculator."""

import unittest

from app import add, divide, multiply, subtract


class CalculatorTests(unittest.TestCase):
    def test_add(self) -> None:
        self.assertEqual(add(2, 3), 5)
        self.assertEqual(add(-1, 1), 0)

    def test_subtract(self) -> None:
        self.assertEqual(subtract(10, 4), 6)
        self.assertEqual(subtract(0, 0), 0)

    def test_multiply(self) -> None:
        self.assertEqual(multiply(5, 6), 30)
        self.assertEqual(multiply(0, 100), 0)

    def test_divide(self) -> None:
        self.assertEqual(divide(15, 3), 5.0)
        self.assertEqual(divide(10, 2), 5.0)

    def test_divide_by_zero_raises_value_error(self) -> None:
        with self.assertRaisesRegex(ValueError, "Cannot divide by zero."):
            divide(1, 0)


if __name__ == "__main__":
    unittest.main()
