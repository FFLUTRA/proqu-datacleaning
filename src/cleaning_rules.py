
from datetime import datetime
from math import isfinite

DATE_FORMATS = [
    "%Y-%m-%d",
    "%d/%m/%Y",
    "%b %d, %Y"
]


def parse_order_date(date_text):
    if not date_text or not date_text.strip():
        return None

    for date_format in DATE_FORMATS:
        try:
            return datetime.strptime(
                date_text.strip(),
                date_format
            )
        except ValueError:
            continue

    return None


def validate_amount(amount_text):
    if amount_text is None:
        return None, "Missing amount"

    amount_text = str(amount_text).strip()

    if amount_text == "":
        return None, "Missing amount"

    try:
        amount = float(amount_text)
    except (ValueError, TypeError):
        return None, "Non-numeric amount"

    if not isfinite(amount):
        return None, "Amount must be a finite number"

    if amount <= 0:
        return None, "Amount must be greater than zero"

    return amount, None


def is_duplicate_order(order_id, seen_order_ids):
    if order_id in seen_order_ids:
        return True

    seen_order_ids.add(order_id)
    return False


def normalize_customer_name(name):
    if not name:
        return ""

    return " ".join(str(name).split()).title()
