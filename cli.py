import argparse
import logging
from bot.logging_config import setup_logging
from bot.client import BinanceFuturesClient
from bot.orders import OrderService
from bot.validators import validate_order_input

def main():
    parser = argparse.ArgumentParser(description="Binance Futures Testnet Trading Bot")

    parser.add_argument("--symbol", required=True)
    parser.add_argument("--side", required=True, choices=["BUY", "SELL"])
    parser.add_argument("--type", required=True, choices=["MARKET", "LIMIT"])
    parser.add_argument("--quantity", required=True)
    parser.add_argument("--price")

    args = parser.parse_args()

    setup_logging()
    logger = logging.getLogger(__name__)

    try:
        symbol, side, order_type, quantity, price = validate_order_input(
            args.symbol, args.side, args.type, args.quantity, args.price
        )

        print("\n==============================")
        print("ORDER REQUEST")
        print(f"Symbol: {symbol}")
        print(f"Side: {side}")
        print(f"Type: {order_type}")
        print(f"Quantity: {quantity}")
        if order_type == "LIMIT":
            print(f"Price: {price}")
        print("==============================\n")

        client = BinanceFuturesClient()
        order_service = OrderService(client)

        result = order_service.place_order(symbol, side, order_type, quantity, price)

        print("ORDER RESPONSE")
        print(f"Order ID: {result['orderId']}")
        print(f"Status: {result['status']}")
        print(f"Executed Quantity: {result['executedQty']}")
        print(f"Average Price: {result['avgPrice']}")
        print("\nResult: SUCCESS")

    except Exception as e:
        logger.error(f"Order failed: {e}")
        print("\nResult: FAILED")
        print(f"Reason: {e}")

if __name__ == "__main__":
    main()