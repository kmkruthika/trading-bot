from decimal import Decimal, InvalidOperation
from typing import Optional


VALID_SIDES = {"BUY", "SELL"}
VALID_ORDER_TYPES = {"MARKET", "LIMIT", "STOP", "STOP_LIMIT"}


def validate_symbol(symbol: str) -> str:
    if not symbol or not symbol.strip():
        raise ValueError("Symbol is required.")

    normalized = symbol.strip().upper()
    if not normalized.isalnum():
        raise ValueError("Symbol must contain only letters and numbers, e.g. BTCUSDT.")

    if len(normalized) < 6:
        raise ValueError("Symbol looks too short. Use a futures symbol like BTCUSDT.")

    return normalized


def validate_side(side: str) -> str:
    normalized = side.strip().upper() if side else ""
    if normalized not in VALID_SIDES:
        raise ValueError("Side must be BUY or SELL.")
    return normalized


def validate_order_type(order_type: str) -> str:
    normalized = order_type.strip().upper().replace("-", "_") if order_type else ""
    if normalized not in VALID_ORDER_TYPES:
        raise ValueError("Order type must be MARKET, LIMIT, STOP, or STOP_LIMIT.")
    return "STOP" if normalized == "STOP_LIMIT" else normalized


def validate_quantity(quantity) -> str:
    try:
        value = Decimal(str(quantity))
    except (InvalidOperation, ValueError):
        raise ValueError("Quantity must be a valid number.") from None

    if value <= 0:
        raise ValueError("Quantity must be greater than 0.")

    return format(value, "f")


def _validate_positive_decimal(value, field_name: str) -> str:
    try:
        decimal_value = Decimal(str(value))
    except (InvalidOperation, ValueError):
        raise ValueError(f"{field_name} must be a valid number.") from None

    if decimal_value <= 0:
        raise ValueError(f"{field_name} must be greater than 0.")

    return format(decimal_value, "f")


def validate_price(order_type: str, price=None) -> Optional[str]:
    normalized_type = validate_order_type(order_type)

    if normalized_type == "MARKET":
        return None

    if price is None:
        raise ValueError(f"Price is required for {normalized_type} orders.")

    return _validate_positive_decimal(price, "Price")


def validate_stop_price(order_type: str, stop_price=None) -> Optional[str]:
    normalized_type = validate_order_type(order_type)

    if normalized_type != "STOP":
        return None

    if stop_price is None:
        raise ValueError("Stop price is required for STOP orders.")

    return _validate_positive_decimal(stop_price, "Stop price")


def validate_order_inputs(
    symbol: str,
    side: str,
    order_type: str,
    quantity,
    price=None,
    stop_price=None,
) -> dict:
    validated_type = validate_order_type(order_type)
    return {
        "symbol": validate_symbol(symbol),
        "side": validate_side(side),
        "order_type": validated_type,
        "quantity": validate_quantity(quantity),
        "price": validate_price(validated_type, price),
        "stop_price": validate_stop_price(validated_type, stop_price),
    }
