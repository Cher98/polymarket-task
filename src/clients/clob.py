import requests
from py_clob_client.client import ClobClient
from py_clob_client.clob_types import BookParams

class ClobClient:
    client = ClobClient("https://clob.polymarket.com")

    def get_price(self, token_id):
        """Fetch the best bid price for a given token ID"""
        try:
            price = self.client.get_price(token_id, side="BUY")
            print(f"Price for token {token_id}: {price}")
            return price
        except Exception as e:
            print(f"Error fetching price for token {token_id}: {e}")
            return None
