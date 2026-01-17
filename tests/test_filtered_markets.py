# tests/test_filtered_markets.py
import sys
import os
sys.path.insert(0, os.path.join(os.path.dirname(__file__), '..'))

from src.clients.gamma import GammaClient

def test_filtered_markets():
    """Test fetching filtered markets and show questions and prices"""
    
    print("Testing GammaClient.get_filtered_markets()...")
    
    # Initialize client
    client = GammaClient()
    
    try:
        # Fetch markets
        print("Fetching markets...")
        markets = client.get_filtered_markets(limit=5)
        print(f"Fetched {len(markets)} markets\n")
        
        # Show question and prices for each market
        for i, market in enumerate(markets, 1):
            print(f"{i}. Question: {market.get('question', 'N/A')}")
            print(f"   Prices: {market.get('outcomePrices', 'N/A')}")
            print()
        
        print("✅ Test completed!")
        
    except Exception as e:
        print(f"❌ Error: {e}")

if __name__ == "__main__":
    test_filtered_markets()