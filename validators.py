import re
from decimal import Decimal, InvalidOperation


_SYMBOL_PATTERN = re.compile(r"^[A-Z0-9]{2,12}$")


def validate_symbol(symbol):
    if not isinstance(symbol, str) or not symbol.strip():
        raise ValueError("Symbol must be a non-empty string.")

    normalized = symbol.strip().upper()
    if not _SYMBOL_PATTERN.fullmatch(normalized):
        raise ValueError("Symbol must contain only uppercase letters and digits.")

    return normalized


def validate_side(side):
    if not isinstance(side, str) or not side.strip():
        raise ValueError("Side must be BUY or SELL.")

    normalized = side.strip().upper()
    if normalized not in {"BUY", "SELL"}:
        raise ValueError("Side must be BUY or SELL.")

    return normalized


def validate_order_type(order_type):
    if not isinstance(order_type, str) or not order_type.strip():
        raise ValueError("Order type must be MARKET or LIMIT.")

    normalized = order_type.strip().upper()
    if normalized not in {"MARKET", "LIMIT"}:
        raise ValueError("Order type must be MARKET or LIMIT.")

    return normalized


def validate_quantity(quantity):
    try:
        value = Decimal(str(quantity).strip())
    except (InvalidOperation, AttributeError):
        raise ValueError("Quantity must be a positive number.")

    if value <= 0:
        raise ValueError("Quantity must be greater than zero.")

    return float(value)


def validate_price(price):
    try:
        value = Decimal(str(price).strip())
    except (InvalidOperation, AttributeError):
        raise ValueError("Price must be a positive number.")

    if value <= 0:
        raise ValueError("Price must be greater than zero.")

    return float(value)