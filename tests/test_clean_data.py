
import unittest

from src.cleaning_rules import (
    parse_order_date,
    validate_amount,
    is_duplicate_order,
    normalize_customer_name
)


class TestOrderCleaning(unittest.TestCase):

    def test_duplicate_order_detection(self):
        seen_order_ids = set()

        self.assertFalse(is_duplicate_order("ORD001", seen_order_ids))
        self.assertTrue(is_duplicate_order("ORD001", seen_order_ids))

    def test_invalid_amounts(self):
        self.assertEqual(validate_amount(""), (None, "Missing amount"))
        self.assertEqual(
            validate_amount("-50"),
            (None, "Amount must be greater than zero")
        )
        self.assertEqual(
            validate_amount("abc"),
            (None, "Non-numeric amount")
        )
        self.assertEqual(validate_amount("100"), (100.0, None))

    def test_supported_date_formats(self):
        self.assertIsNotNone(parse_order_date("2026-01-15"))
        self.assertIsNotNone(parse_order_date("15/01/2026"))
        self.assertIsNotNone(parse_order_date("Jan 15, 2026"))

    def test_invalid_date(self):
        self.assertIsNone(parse_order_date("not-a-date"))

    def test_customer_name_normalization(self):
        self.assertEqual(
            normalize_customer_name("  arta   krasniqi  "),
            "Arta Krasniqi"
        )


if __name__ == "__main__":
    unittest.main()
