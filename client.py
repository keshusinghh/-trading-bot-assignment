import os

from binance.client import Client
from dotenv import load_dotenv

load_dotenv()


def get_client():
    api_key = os.getenv("API_KEY") or os.getenv("BINANCE_API_KEY")
    api_secret = os.getenv("API_SECRET") or os.getenv("BINANCE_API_SECRET")

    if not api_key or not api_secret:
        raise ValueError("API_KEY and API_SECRET must be set in the environment or .env file.")

    client = Client(api_key, api_secret)
    client.FUTURES_URL = "https://testnet.binancefuture.com/fapi"
    return client