
import unittest


def validate_amount(amount_text):
    try:
        amount = float(amount_text)

        if amount <= 0:
            return False, "Amount must be greater than zero"

        return True, None

    except ValueError:
        if amount_text.strip() == "":
            return False, "Missing amount"

        return False, "Non-numeric amount"


class TestOrderCleaning(unittest.TestCase):

    def test_duplicate_order_detection(self):
        seen_order_ids = set()

        first_order = "ORD001"
        second_order = "ORD001"

        self.assertNotIn(first_order, seen_order_ids)
        seen_order_ids.add(first_order)

        self.assertIn(second_order, seen_order_ids)

    def test_invalid_amounts(self):
        self.assertEqual(
            validate_amount(""),
            (False, "Missing amount")
        )

        self.assertEqual(
            validate_amount("-50"),
            (False, "Amount must be greater than zero")
        )

        self.assertEqual(
            validate_amount("abc"),
            (False, "Non-numeric amount")
        )

        self.assertEqual(
            validate_amount("100"),
            (True, None)
        )


if __name__ == "__main__":
    unittest.main()
