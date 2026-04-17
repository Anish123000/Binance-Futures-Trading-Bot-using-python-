import argparse
from bot.client import BinanceClient
from bot.validators import validate_input
from bot.orders import format_order_response
from bot.logging_config import setup_logger

# ⚠️ Replace these with your Binance Testnet API keys
API_KEY = "YOUR_API_KEY"
API_SECRET = "YOUR_API_SECRET"


def main():
    logger = setup_logger()
    client = BinanceClient(API_KEY, API_SECRET, logger)

    parser = argparse.ArgumentParser(
        description="Binance Futures Testnet Trading Bot"
    )

    parser.add_argument("--symbol", required=True, help="e.g. BTCUSDT")
    parser.add_argument("--side", required=True, help="BUY or SELL")
    parser.add_argument("--type", required=True, help="MARKET or LIMIT")
    parser.add_argument("--quantity", required=True, help="Order quantity")
    parser.add_argument("--price", required=False, help="Required only for LIMIT order")

    args = parser.parse_args()

    try:
        # Convert numeric values safely
        quantity = float(args.quantity)
        price = float(args.price) if args.price else None

        # Validation
        validate_input(
            args.symbol,
            args.side,
            args.type,
            quantity,
            price
        )

        print("\n================ ORDER REQUEST ================")
        print(f"Symbol   : {args.symbol}")
        print(f"Side     : {args.side}")
        print(f"Type     : {args.type}")
        print(f"Quantity : {quantity}")
        print(f"Price    : {price}")

        # Place order
        response = client.place_order(
            symbol=args.symbol,
            side=args.side,
            order_type=args.type,
            quantity=quantity,
            price=price
        )

        formatted = format_order_response(response)

        print("\n================ ORDER RESPONSE ================")
        print(formatted)

        if response.get("orderId"):
            print("\nSUCCESS ✅ Order placed successfully")

        elif response.get("code"):
            print(f"\nFAILED ❌ {response.get('msg')}")

        else:
            print("\nFAILED ❌ Unknown error")

    except Exception as e:
        logger.error(str(e))
        print("\nERROR ❌", str(e))


if __name__ == "__main__":
    main()
