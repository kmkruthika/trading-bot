import os
from functools import lru_cache
from pathlib import Path

from binance.client import Client
from dotenv import load_dotenv


TESTNET_BASE_URL = "https://testnet.binancefuture.com"


def _load_environment() -> None:
    project_root = Path(__file__).resolve().parents[1]
    load_dotenv(project_root / ".env")
    load_dotenv(project_root / ".env.txt")


@lru_cache(maxsize=1)
def get_client() -> Client:
    """Return a reusable Binance Futures Testnet client."""
    _load_environment()

    api_key = os.getenv("API_KEY")
    secret_key = os.getenv("SECRET_KEY")

    if not api_key or not secret_key:
        raise ValueError("API_KEY and SECRET_KEY must be set in .env or .env.txt")

    client = Client(api_key=api_key, api_secret=secret_key, testnet=True)
    client.FUTURES_URL = f"{TESTNET_BASE_URL}/fapi"
    return client
