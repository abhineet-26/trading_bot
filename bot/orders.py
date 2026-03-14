from .client import BinanceFuturesClient
from .validators import (
    validate_symbol, validate_side, validate_order_type, 
    validate_quantity, validate_price, validate_stop_price
)
from .logging_config import logger

def execute_order(api_key: str, api_secret: str, symbol: str, side: str, order_type: str, quantity: float, price: float = None, stop_price: float = None):
    try:
        # Validation
        symbol = validate_symbol(symbol)
        side = validate_side(side)
        order_type = validate_order_type(order_type)
        quantity = validate_quantity(quantity)
        price = validate_price(order_type, price)
        stop_price = validate_stop_price(order_type, stop_price)
        
        logger.info(f"Attempting to place {order_type} {side} order for {quantity} {symbol}")
        
        client = BinanceFuturesClient(api_key, api_secret)
        response = client.place_order(
            symbol=symbol,
            side=side,
            order_type=order_type,
            quantity=quantity,
            price=price,
            stop_price=stop_price
        )
        
        logger.info(f"Order placed successfully. Order ID: {response.get('orderId')}")
        return response
        
    except ValueError as e:
        logger.error(f"Validation Error: {e}")
        raise
    except Exception as e:
        logger.error(f"Execution Error: {e}")
        raise
