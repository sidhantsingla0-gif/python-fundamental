import unittest


def is_even(n: int) -> bool:
    return n % 2 == 0


def calculate_discount(price: float, percent: float) -> float:
    if percent < 0 or percent > 100:
        raise ValueError("Discount must be between 0 and 100.")
    return price - (price * percent / 100)


# Quick sanity checks using plain assert
assert is_even(4) is True
assert is_even(7) is False


# Structured tests using Python's built-in unittest module
class TestHelpers(unittest.TestCase):
    def test_is_even(self):
        self.assertTrue(is_even(10))
        self.assertFalse(is_even(3))
        self.assertTrue(is_even(0))

    def test_calculate_discount(self):
        self.assertEqual(calculate_discount(1000, 10), 900)
        self.assertAlmostEqual(calculate_discount(250, 20), 200.0)

    def test_invalid_discount_raises(self):
        with self.assertRaises(ValueError):
            calculate_discount(500, 120)


if __name__ == "__main__":
    unittest.main()
