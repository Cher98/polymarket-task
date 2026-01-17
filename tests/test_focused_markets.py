# tests/test_focused_markets.py
import sys
import os
sys.path.insert(0, os.path.join(os.path.dirname(__file__), '..'))

from src.clients.gamma import GammaClient
from src.core.select_focus import get_focus_markets

def test_filtered_markets():
    """Test fetching markets using get_markets()"""
    
    print("Testing GammaClient.get_markets()...")
    
    # Initialize client
    client = GammaClient()
    
    try:
        # Fetch markets
        print("Fetching markets...")
        markets = client.get_markets(limit=20)
        print(f"Fetched {len(markets)} markets")
        
        # Get focused markets
        focus_markets = get_focus_markets(markets)
        print(f"Got focused markets: {list(focus_markets.keys())}")
        
        # Show crypto markets
        crypto_markets = focus_markets.get('crypto', [])
        print(f"\nFound {len(crypto_markets)} crypto markets:")
        
        for i, market in enumerate(crypto_markets, 1):
            print(f"{i}. Question: {market.get('question', 'N/A')}")
            print(f"   Category: {market.get('category', 'N/A')}")
            print()
        
        print("✅ Test completed!")
        
    except Exception as e:
        print(f"❌ Error: {e}")

if __name__ == "__main__":
    test_filtered_markets()