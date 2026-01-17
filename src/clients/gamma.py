from pandas.core.arrays import boolean
import requests
from typing import List, Dict, Any, Optional
import json
from datetime import datetime, timezone, timedelta

class GammaClient:
    def __init__(self, base_url: str = "https://gamma-api.polymarket.com"):
        self.base_url = base_url
        self.session = requests.Session()
    
    def get_filtered_markets(self, limit: int = 100, offset: int = 0) -> List[Dict[str, Any]]:
        """Fetch markets with pagination"""
        url = f"{self.base_url}/markets"
        now = datetime.now(timezone.utc)
        cutoff = now + timedelta(hours=48)
        params = {
            "active": "true",
            "closed": "false",
            "endDateMax": cutoff.strftime('%Y-%m-%dT%H:%M:%SZ'),
            "limit": limit,
            "offset": offset,
            "binary": "true"
        }
        
        response = self.session.get(url, params=params)
        response.raise_for_status()
        return response.json()
        
    def get_markets(self, limit: int = 100, offset: int = 0) -> List[Dict[str, Any]]:
        """Fetch markets with pagination"""
        url = f"{self.base_url}/markets"
        params = {
            "limit": limit,
            "offset": offset,
        }
        
        response = self.session.get(url, params=params)
        response.raise_for_status()
        return response.json()
    
    def get_all_markets(self, limit: int = 100) -> List[Dict[str, Any]]:
        """Fetch all markets using pagination"""
        all_markets = []
        offset = 0
        
        while True:
            markets = self.get_filtered_markets(limit=limit, offset=offset)
                
            if not markets:
                break
            
            all_markets.extend(markets)
            offset += limit
            
            # Stop if we got fewer results than requested (last page)
            if len(markets) < limit:
                break
        
        return all_markets
    
    def get_all_focus_markets(self, limit: int = 100) -> List[Dict[str, Any]]:
        """Fetch all markets using pagination"""
        all_markets = []
        offset = 0
        
        while True:
            markets = self.get_markets(limit=limit, offset=offset)
                
            if not markets:
                break
            
            all_markets.extend(markets)
            offset += limit
            
            # Stop if we got fewer results than requested (last page)
            if len(markets) < limit:
                break
        
        return all_markets
    
