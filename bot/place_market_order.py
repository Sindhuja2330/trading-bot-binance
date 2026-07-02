import os
from bot.client import client

def place_market_order(symbol, side, quantity):
    try:
        order = client.futures_create_order(
            symbol=symbol,
            side=side,
            type="MARKET",
            quantity=quantity
        )
        print("Order placed successfully!")
        print(order)
        return order  # <-- ADD THIS LINE HERE
        
    except Exception as e:
        print("Error:", e)
        return None  # <-- ALSO GOOD TO ADD THIS TO HANDLE ERRORS CLEANLY
    