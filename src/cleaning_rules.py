from datetime import datetime

DATE_FORMATS = ["%Y-%m-%d", "%d/%m/%Y", "%b %d, %Y"]


def parse_order_date(date_text):
    for date_format in DATE_FORMATS:
        try:
            return datetime.strptime(date_text.strip(), date_format)
        except ValueError:
            continue
    return None


def validate_amount(amount_text):
    amount_text = amount_text.strip()

    try:
        amount = float(amount_text)
    except ValueError:
        if amount_text == "":
            return None, "Missing amount"
        return None, "Non-numeric amount"

    if amount <= 0:
        return None, "Amount must be greater than zero"

    return amount, None


def is_duplicate_order(order_id, seen_order_ids):
    if order_id in seen_order_ids:
        return True

    seen_order_ids.add(order_id)
    return False


def normalize_customer_name(name):
    return " ".join(name.split()).title()