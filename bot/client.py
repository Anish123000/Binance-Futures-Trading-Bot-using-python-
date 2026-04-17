import requests
import time
import hmac
import hashlib
from urllib.parse import urlencode

BASE_URL = "https://testnet.binancefuture.com"

class BinanceClient:
    def __init__(self, api_key, api_secret, logger):
        self.api_key = api_key
        self.api_secret = api_secret
        self.logger = logger

    def _sign(self, params):
        query_string = urlencode(params)
        return hmac.new(
            self.api_secret.encode(),
            query_string.encode(),
            hashlib.sha256
        ).hexdigest()

    def place_order(self, symbol, side, order_type, quantity, price=None):
        url = BASE_URL + "/fapi/v1/order"

        params = {
            "symbol": symbol,
            "side": side,
            "type": order_type,
            "quantity": quantity,
            "timestamp": int(time.time() * 1000)
        }

        if order_type == "LIMIT":
            params["price"] = price
            params["timeInForce"] = "GTC"

        params["signature"] = self._sign(params)

        headers = {
            "X-MBX-APIKEY": self.api_key
        }

        self.logger.info(f"REQUEST: {params}")

        try:
            response = requests.post(url, params=params, headers=headers)
            data = response.json()

            self.logger.info(f"RESPONSE: {data}")
            return data

        except Exception as e:
            self.logger.error(str(e))
            return {"error": str(e)}
