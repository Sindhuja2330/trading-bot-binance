from bot.client import client
from bot.logging_config import logger

def place_market_order(symbol, side, quantity):
    try:
        order = client.futures_create_order(
            symbol=symbol,
            side=side,
            type="MARKET",
            quantity=quantity
        )

        print("Market Order Placed Successfully!")
        print(order)

        logger.info(f"Market Order Request: {symbol}, {side}, {quantity}")
        logger.info(f"Market Order Response: {order}")

        return order

    except Exception as e:
        print("Error:", e)
        logger.error(f"Error placing market order: {e}")
        return None


def place_limit_order(symbol, side, quantity, price):
    try:
        order = client.futures_create_order(
            symbol=symbol,
            side=side,
            type="LIMIT",
            quantity=quantity,
            price=price,
            timeInForce="GTC"
        )

        print("Limit Order Placed Successfully!")
        print(order)

        logger.info(f"Limit Order Request: {symbol}, {side}, {quantity}, {price}")
        logger.info(f"Limit Order Response: {order}")

        return order

    except Exception as e:
        print("Error:", e)
        logger.error(f"Error placing limit order: {e}")
        return None
    