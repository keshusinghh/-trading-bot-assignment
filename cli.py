import argparse

try:
    from .orders import place_limit_order, place_market_order
    from .validators import validate_order_type, validate_price, validate_quantity, validate_side, validate_symbol
except ImportError:  # pragma: no cover - supports python bot/cli.py
    from orders import place_limit_order, place_market_order
    from validators import validate_order_type, validate_price, validate_quantity, validate_side, validate_symbol


def build_parser():
    parser = argparse.ArgumentParser(description="Place a Binance futures order.")
    parser.add_argument("--symbol", required=True, help="Trading symbol such as BTCUSDT")
    parser.add_argument("--side", required=True, help="BUY or SELL")
    parser.add_argument("--type", required=True, help="MARKET or LIMIT")
    parser.add_argument("--quantity", required=True, help="Order quantity")
    parser.add_argument("--price", help="Limit price (required for LIMIT orders)")
    return parser


def main(argv=None):
    parser = build_parser()
    args = parser.parse_args(argv)

    try:
        symbol = validate_symbol(args.symbol)
        side = validate_side(args.side)
        order_type = validate_order_type(args.type)
        quantity = validate_quantity(args.quantity)

        if order_type == "MARKET":
            result = place_market_order(symbol, side, quantity)
        else:
            price = validate_price(args.price)
            result = place_limit_order(symbol, side, quantity, price)

        print("Order Success")
        print(result)
    except Exception as exc:
        print("Order Failed")
        print(str(exc))


if __name__ == "__main__":
    main()
