from typing import List, Dict, Any
import pandas as pd

def filter_crypto_markets(markets: List[Dict[str, Any]]) -> List[Dict[str, Any]]:
    """Filter markets for crypto category"""
    return [market for market in markets 
            if market.get('category', '').lower().find('crypto') != -1]

def filter_sports_markets(markets: List[Dict[str, Any]]) -> List[Dict[str, Any]]:
    """Filter markets for sports category"""
    return [market for market in markets 
            if market.get('category', '').lower().find('sports') != -1]

def get_focus_markets(markets: List[Dict[str, Any]]) -> Dict[str, List[Dict[str, Any]]]:
    """Get crypto and sports markets"""
    return {
        'crypto': filter_crypto_markets(markets),
        'sports': filter_sports_markets(markets)
    }