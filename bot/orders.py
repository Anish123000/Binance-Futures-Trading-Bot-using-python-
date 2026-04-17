def validate_input(symbol, side, order_type, quantity, price):
    if not symbol or not isinstance(symbol, str):
        raise ValueError("Invalid symbol")

    if side not in ["BUY", "SELL"]:
        raise ValueError("Side must be BUY or SELL")

    if order_type not in ["MARKET", "LIMIT"]:
        raise ValueError("Order type must be MARKET or LIMIT")

    if quantity is None or float(quantity) <= 0:
        raise ValueError("Quantity must be greater than 0")

    if order_type == "LIMIT" and (price is None or float(price) <= 0):
        raise ValueError("Price must be provided for LIMIT order")

    return True
