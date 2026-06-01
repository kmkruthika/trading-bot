import argparse
import json
import sys

from bot.orders import place_limit_order, place_market_order, place_stop_limit_order
from bot.validators import validate_order_inputs


def build_parser() -> argparse.ArgumentParser:
    parser = argparse.ArgumentParser(
        description="Place MARKET, LIMIT, and STOP orders on Binance Futures Testnet."
    )
    parser.add_argument("symbol", help="Trading pair symbol, e.g. BTCUSDT")
    parser.add_argument("side", help="Order side: BUY or SELL")
    parser.add_argument("order_type", help="Order type: MARKET, LIMIT, STOP, or STOP_LIMIT")
    parser.add_argument("quantity", help="Order quantity, e.g. 0.001")
    parser.add_argument(
        "--price",
        help="Limit price. Required for LIMIT and STOP orders.",
        default=None,
    )
    parser.add_argument(
        "--stop-price",
        help="Trigger price. Required for STOP orders.",
        default=None,
    )
    return parser


def print_order_summary(order: dict) -> None:
    print("\nOrder Request Summary")
    print("---------------------")
    print(f"Symbol     : {order['symbol']}")
    print(f"Side       : {order['side']}")
    print(f"Order Type : {order['order_type']}")
    print(f"Quantity   : {order['quantity']}")
    if order["price"] is not None:
        print(f"Price      : {order['price']}")
    if order["stop_price"] is not None:
        print(f"Stop Price : {order['stop_price']}")


def print_order_response(result: dict) -> None:
    print("\nOrder Response")
    print("--------------")

    if not result.get("success"):
        print(f"Status  : FAILED")
        print(f"Error   : {result.get('error_type')}")
        print(f"Message : {result.get('message')}")
        return

    response = result.get("response", {})
    print(f"Order ID     : {response.get('orderId', 'N/A')}")
    print(f"Status       : {response.get('status', 'N/A')}")
    print(f"Executed Qty : {response.get('executedQty', 'N/A')}")
    print(f"Avg Price    : {response.get('avgPrice', 'N/A')}")
    print("\nFull Response")
    print(json.dumps(response, indent=2))
    print("\nSuccess: order request completed.")


def main() -> int:
    parser = build_parser()
    args = parser.parse_args()

    try:
        order = validate_order_inputs(
            args.symbol,
            args.side,
            args.order_type,
            args.quantity,
            args.price,
            args.stop_price,
        )
        print_order_summary(order)

        if order["order_type"] == "MARKET":
            result = place_market_order(order["symbol"], order["side"], order["quantity"])
        elif order["order_type"] == "LIMIT":
            result = place_limit_order(
                order["symbol"],
                order["side"],
                order["quantity"],
                order["price"],
            )
        else:
            result = place_stop_limit_order(
                order["symbol"],
                order["side"],
                order["quantity"],
                order["price"],
                order["stop_price"],
            )

        print_order_response(result)
        return 0 if result.get("success") else 1

    except ValueError as exc:
        print(f"Input error: {exc}")
        return 2
    except KeyboardInterrupt:
        print("\nCancelled by user.")
        return 130
    except Exception as exc:
        print(f"Unexpected error: {exc}")
        return 1


if __name__ == "__main__":
    sys.exit(main())
