import time
import hmac
import hashlib
import requests
from urllib.parse import urlencode
from .logging_config import logger

class BinanceFuturesClient:
    BASE_URL = "https://testnet.binancefuture.com"
    
    def __init__(self, api_key: str, api_secret: str):
        self.api_key = api_key
        self.api_secret = api_secret
        self.session = requests.Session()
        self.session.headers.update({
            "X-MBX-APIKEY": self.api_key
        })
        
    def _generate_signature(self, query_string: str) -> str:
        return hmac.new(
            self.api_secret.encode('utf-8'),
            query_string.encode('utf-8'),
            hashlib.sha256
        ).hexdigest()
        
    def _request(self, method: str, endpoint: str, params: dict = None):
        if params is None:
            params = {}
            
        params['timestamp'] = int(time.time() * 1000)
        query_string = urlencode(params)
        signature = self._generate_signature(query_string)
        
        url = f"{self.BASE_URL}{endpoint}?{query_string}&signature={signature}"
        
        logger.debug(f"API Request: {method} {endpoint} | Params: {params}")
        
        try:
            response = self.session.request(method, url)
            response.raise_for_status()
            data = response.json()
            logger.debug(f"API Response: {data}")
            return data
        except requests.exceptions.HTTPError as e:
            error_msg = response.text
            logger.error(f"HTTP Error: {e} | Response: {error_msg}")
            raise Exception(f"API Error: {error_msg}")
        except requests.exceptions.RequestException as e:
            logger.error(f"Network Error: {e}")
            raise Exception(f"Network Error: {e}")

    def place_order(self, symbol: str, side: str, order_type: str, quantity: float, price: float = None, stop_price: float = None):
        endpoint = "/fapi/v1/order"
        params = {
            "symbol": symbol,
            "side": side,
            "type": order_type,
            "quantity": quantity,
        }
        
        if order_type == "LIMIT":
            params["price"] = price
            params["timeInForce"] = "GTC"
        elif order_type == "STOP_MARKET":
            params["stopPrice"] = stop_price
            
        return self._request("POST", endpoint, params)
