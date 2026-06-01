from binance.exceptions import BinanceAPIException, BinanceRequestException

from bot.client import get_client
from bot.logging_config import setup_logger
from bot.validators import validate_order_inputs


logger = setup_logger()


def _failure_response(message: str, error_type: str) -> dict:
    return {
        "success": False,
        "error_type": error_type,
        "message": message,
    }


def place_market_order(symbol: str, side: str, quantity) -> dict:
    """Place a MARKET order on Binance Futures Testnet."""
    try:
        order = validate_order_inputs(symbol, side, "MARKET", quantity)
        request = {
            "symbol": order["symbol"],
            "side": order["side"],
            "type": "MARKET",
            "quantity": order["quantity"],
            "newOrderRespType": "RESULT",
        }

        logger.info("MARKET order request: %s", request)
        response = get_client().futures_create_order(**request)
        logger.info("MARKET order response: %s", response)
        return {"success": True, "response": response}

    except ValueError as exc:
        logger.error("Validation error for MARKET order: %s", exc)
        return _failure_response(str(exc), "ValidationError")
    except BinanceAPIException as exc:
        logger.error("Binance API error for MARKET order: %s", exc)
        return _failure_response(str(exc), "BinanceAPIException")
    except BinanceRequestException as exc:
        logger.error("Network/request error for MARKET order: %s", exc)
        return _failure_response(str(exc), "BinanceRequestException")
    except Exception as exc:
        logger.exception("Unexpected error for MARKET order")
        return _failure_response(str(exc), exc.__class__.__name__)


def place_limit_order(symbol: str, side: str, quantity, price) -> dict:
    """Place a LIMIT order on Binance Futures Testnet."""
    try:
        order = validate_order_inputs(symbol, side, "LIMIT", quantity, price)
        request = {
            "symbol": order["symbol"],
            "side": order["side"],
            "type": "LIMIT",
            "quantity": order["quantity"],
            "price": order["price"],
            "timeInForce": "GTC",
            "newOrderRespType": "RESULT",
        }

        logger.info("LIMIT order request: %s", request)
        response = get_client().futures_create_order(**request)
        logger.info("LIMIT order response: %s", response)
        return {"success": True, "response": response}

    except ValueError as exc:
        logger.error("Validation error for LIMIT order: %s", exc)
        return _failure_response(str(exc), "ValidationError")
    except BinanceAPIException as exc:
        logger.error("Binance API error for LIMIT order: %s", exc)
        return _failure_response(str(exc), "BinanceAPIException")
    except BinanceRequestException as exc:
        logger.error("Network/request error for LIMIT order: %s", exc)
        return _failure_response(str(exc), "BinanceRequestException")
    except Exception as exc:
        logger.exception("Unexpected error for LIMIT order")
        return _failure_response(str(exc), exc.__class__.__name__)


def place_stop_limit_order(symbol: str, side: str, quantity, price, stop_price) -> dict:
    """Place a STOP order, Binance Futures' stop-limit order type."""
    try:
        order = validate_order_inputs(symbol, side, "STOP", quantity, price, stop_price)
        request = {
            "symbol": order["symbol"],
            "side": order["side"],
            "type": "STOP",
            "quantity": order["quantity"],
            "price": order["price"],
            "stopPrice": order["stop_price"],
            "timeInForce": "GTC",
            "newOrderRespType": "RESULT",
        }

        logger.info("STOP order request: %s", request)
        response = get_client().futures_create_order(**request)
        logger.info("STOP order response: %s", response)
        return {"success": True, "response": response}

    except ValueError as exc:
        logger.error("Validation error for STOP order: %s", exc)
        return _failure_response(str(exc), "ValidationError")
    except BinanceAPIException as exc:
        logger.error("Binance API error for STOP order: %s", exc)
        return _failure_response(str(exc), "BinanceAPIException")
    except BinanceRequestException as exc:
        logger.error("Network/request error for STOP order: %s", exc)
        return _failure_response(str(exc), "BinanceRequestException")
    except Exception as exc:
        logger.exception("Unexpected error for STOP order")
        return _failure_response(str(exc), exc.__class__.__name__)
