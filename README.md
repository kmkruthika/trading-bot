# Binance Futures Testnet Trading Bot

A simplified Python command-line trading bot for placing orders on the Binance USDT-M Futures Testnet.

The project is built for the hiring assignment requirements: clean structure, reusable Binance client, CLI input validation, order placement, logging, and graceful error handling.

## Features

- Places orders on Binance Futures Testnet
- Supports `BUY` and `SELL`
- Supports required order types:
  - `MARKET`
  - `LIMIT`
- Bonus order type:
  - `STOP_LIMIT`
- Validates CLI input before sending requests to Binance
- Logs order requests, responses, and errors to `logs/bot.log`
- Uses `python-binance`
- Reads API credentials from `.env`
- Keeps API logic separate from CLI logic

## Project Structure

```text
trading_bot/
  bot/
    __init__.py
    client.py          # Binance Futures Testnet client
    logging_config.py  # Logging setup
    orders.py          # Order placement functions
    validators.py      # Input validation
  logs/
    bot.log            # Runtime log file
  cli.py               # Command-line entry point
  README.md
  requirements.txt
```

## Requirements

- Python 3.x
- Binance Futures Testnet account
- Binance Futures Testnet API key and secret

Important: use Futures Testnet credentials from:

```text
https://testnet.binancefuture.com
```

Do not use regular Binance API keys or Spot Testnet keys.

## Setup

Clone or open the project folder:

```powershell
cd C:\code\trading_bot
```

Create and activate a virtual environment:

```powershell
python -m venv venv
.\venv\Scripts\activate
```

Install dependencies:

```powershell
pip install -r requirements.txt
```

Create a `.env` file in the project root:

```env
API_KEY=your_futures_testnet_api_key
SECRET_KEY=your_futures_testnet_secret_key
```

The app also supports `.env.txt` for local testing, but `.env` is recommended.

## How To Run

The CLI format is:

```powershell
python cli.py SYMBOL SIDE ORDER_TYPE QUANTITY [--price PRICE] [--stop-price STOP_PRICE]
```

Arguments:

```text
SYMBOL       Trading pair, e.g. BTCUSDT
SIDE         BUY or SELL
ORDER_TYPE   MARKET, LIMIT, STOP_LIMIT, STOP, or STOP-LIMIT
QUANTITY     Order quantity greater than 0
--price      Required for LIMIT and STOP_LIMIT orders
--stop-price Required for STOP_LIMIT orders
```

## Examples

Place a market buy order:

```powershell
python cli.py BTCUSDT BUY MARKET 0.001
```

Place a market sell order:

```powershell
python cli.py BTCUSDT SELL MARKET 0.001
```

Place a limit buy order:

```powershell
python cli.py BTCUSDT BUY LIMIT 0.001 --price 65000
```

Place a limit sell order:

```powershell
python cli.py BTCUSDT SELL LIMIT 0.001 --price 70000
```

Place a Stop-Limit order:

```powershell
python cli.py BTCUSDT SELL STOP_LIMIT 0.001 --price 69000 --stop-price 69500
```

For Stop-Limit orders:

- `--stop-price` is the trigger price
- `--price` is the limit order price submitted after the stop is triggered
- `STOP`, `STOP_LIMIT`, and `STOP-LIMIT` are accepted by the CLI
- Binance Futures receives the correct `STOP` order type internally

## Example Output

```text
Order Request Summary
---------------------
Symbol     : BTCUSDT
Side       : BUY
Order Type : MARKET
Quantity   : 0.001

Order Response
--------------
Order ID     : 123456789
Status       : FILLED
Executed Qty : 0.001
Avg Price    : 67250.10

Success: order request completed.
```

If an order fails, the CLI prints a readable error:

```text
Order Response
--------------
Status  : FAILED
Error   : BinanceAPIException
Message : APIError(code=-2015): Invalid API-key, IP, or permissions for action
```

## Logging

Logs are written to:

```text
logs/bot.log
```

Each log entry includes:

- timestamp
- log level
- message
- order request details
- order response details
- validation, API, and network errors

Example log lines:

```text
2026-06-01 20:15:03 - INFO - MARKET order request: {'symbol': 'BTCUSDT', 'side': 'BUY', 'type': 'MARKET', 'quantity': '0.001', 'newOrderRespType': 'RESULT'}
2026-06-01 20:15:04 - INFO - MARKET order response: {...}
```

API secrets are not printed or logged.

## Validation Rules

The app validates:

- symbol is present and alphanumeric
- side is only `BUY` or `SELL`
- order type is `MARKET`, `LIMIT`, `STOP`, `STOP_LIMIT`, or `STOP-LIMIT`
- quantity is a number greater than 0
- price is required and greater than 0 for `LIMIT` orders
- price and stop price are required and greater than 0 for Stop-Limit orders

Invalid input raises a clear message before any Binance API request is made.

## Error Handling

The app handles:

- invalid CLI input
- missing API credentials
- Binance API errors
- Binance request/network errors
- unexpected runtime errors

Errors are shown in the terminal and also written to `logs/bot.log`.

## Common Troubleshooting

Invalid API key or permissions:

```text
APIError(code=-2015): Invalid API-key, IP, or permissions for action
```

Fix:

- confirm the credentials are from Binance Futures Testnet
- do not use Spot Testnet or real Binance credentials
- check that the API key and secret are copied correctly
- check whether IP restrictions are enabled
- confirm the `.env` file is in the project root

Price required for limit orders:

```text
Input error: Price is required for LIMIT orders.
```

Fix:

```powershell
python cli.py BTCUSDT BUY LIMIT 0.001 --price 65000
```

Stop price required for Stop-Limit orders:

```text
Input error: Stop price is required for STOP orders.
```

Fix:

```powershell
python cli.py BTCUSDT SELL STOP_LIMIT 0.001 --price 69000 --stop-price 69500
```

## Assumptions

- This bot is for Binance USDT-M Futures Testnet only.
- It places one order per CLI command.
- It is not an automated trading strategy.
- It does not manage open positions, leverage, margin mode, or account balances.
- It is designed as a clean assignment implementation, not a production trading system.

## Notes For Submission

Before submitting, run at least:

```powershell
python cli.py BTCUSDT BUY MARKET 0.001
python cli.py BTCUSDT SELL LIMIT 0.001 --price 70000
```

Optional bonus run:

```powershell
python cli.py BTCUSDT SELL STOP_LIMIT 0.001 --price 69000 --stop-price 69500
```

Then include `logs/bot.log` showing at least one MARKET order and one LIMIT order request/response.
