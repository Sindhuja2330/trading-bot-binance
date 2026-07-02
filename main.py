import argparse

from bot.orders import place_market_order, place_limit_order
from bot.validators import (
    validate_symbol,
    validate_side,
    validate_order_type,
    validate_quantity,
    validate_price,
)


def main():
    parser = argparse.ArgumentParser(description="Binance Futures Trading Bot")

    parser.add_argument("--symbol", required=True, help="Trading Symbol (e.g. BTCUSDT)")
    parser.add_argument("--side", required=True, choices=["BUY", "SELL"], help="BUY or SELL")
    parser.add_argument("--type", required=True, choices=["MARKET", "LIMIT"], help="Order Type")
    parser.add_argument("--quantity", required=True, type=float, help="Order Quantity")
    parser.add_argument("--price", type=float, help="Price (Required for LIMIT Order)")

    args = parser.parse_args()

    symbol = validate_symbol(args.symbol)
    side = validate_side(args.side)
    order_type = validate_order_type(args.type)
    quantity = validate_quantity(args.quantity)

    if order_type == "MARKET":
        place_market_order(symbol, side, quantity)
    else:
        price = validate_price(args.price, order_type)
        place_limit_order(symbol, side, quantity, price)


if __name__ == "__main__":
    main()
    