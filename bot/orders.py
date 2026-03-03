import logging
import time

logger = logging.getLogger(__name__)

class OrderService:
    def __init__(self, client):
        self.client = client

    def place_order(self, symbol, side, order_type, quantity, price=None):
        if order_type == "MARKET":
            payload = {
                "symbol": symbol,
                "side": side,
                "type": "MARKET",
                "quantity": quantity
            }
        elif order_type == "LIMIT":
            payload = {
                "symbol": symbol,
                "side": side,
                "type": "LIMIT",
                "quantity": quantity,
                "price": price,
                "timeInForce": "GTC"
            }
        else:
            raise ValueError("Unsupported order type.")

        response = self.client.create_order(**payload)

        # small delay to allow matching engine to update
        time.sleep(0.5)

        updated_order = self.client.client.futures_get_order(
            symbol=symbol,
            orderId=response["orderId"]
        )
        return {
            "orderId": updated_order.get("orderId"),
            "status": updated_order.get("status"),
            "executedQty": updated_order.get("executedQty"),
            "avgPrice": updated_order.get("avgPrice")
        }