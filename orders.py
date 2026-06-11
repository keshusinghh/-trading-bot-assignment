try:
    from .client import get_client
    from .validators import validate_price, validate_quantity, validate_side, validate_symbol
except ImportError:  # pragma: no cover - supports python bot/cli.py
    from client import get_client
    from validators import validate_price, validate_quantity, validate_side, validate_symbol


def place_market_order(symbol, side, quantity):
    validated_symbol = validate_symbol(symbol)
    validated_side = validate_side(side)
    validated_quantity = validate_quantity(quantity)
    client = get_client()

    return client.futures_create_order(
        symbol=validated_symbol,
        side=validated_side,
        type="MARKET",
        quantity=validated_quantity,
    )


def place_limit_order(symbol, side, quantity, price):
    if price is None:
        raise ValueError("Price is required for LIMIT orders.")

    validated_symbol = validate_symbol(symbol)
    validated_side = validate_side(side)
    validated_quantity = validate_quantity(quantity)
    validated_price = validate_price(price)

    client = get_client()

    return client.futures_create_order(
        symbol=validated_symbol,
        side=validated_side,
        type="LIMIT",
        quantity=validated_quantity,
        price=validated_price,
        timeInForce="GTC",
    )