from pydantic import BaseModel
from typing import Optional, List
from datetime import datetime

class MarketRecord(BaseModel):
    id: str
    slug: Optional[str] = None
    question: str
    category: str
    endDate: str  # ISO format
    hours_to_close: float
    enableOrderBook: bool
    active: bool
    closed: bool
    clobTokenIds: List[str]
    yes_token_id: Optional[str] = None
    no_token_id: Optional[str] = None
    yes_price: Optional[float] = None
    no_price: Optional[float] = None
    invalid_reason: Optional[str] = None