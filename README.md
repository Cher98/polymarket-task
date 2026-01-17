# Polymarket Dashboard

A Streamlit-based dashboard for analyzing Polymarket prediction markets.

## Main Market Table

The dashboard features a **comprehensive market overview table** that displays all active Polymarket markets:

- **Complete Market Listing**: Browse all active markets with full pagination support
- **Key Market Data**: Question, category, end date, active status, and current prices
- **48-Hour Filter**: Automatically shows markets closing within the next 48 hours
- **Real-time Updates**: Cached data with 5-minute refresh intervals
- **Market Statistics**: Summary showing total, active, crypto, and sports market counts

## Focus Markets

### Crypto Markets

Dedicated section showcasing the **top 5 crypto-related prediction markets**:

- **Smart Filtering**: Uses case-insensitive substring search on category field
- **Category Detection**: Markets containing "crypto" (e.g., "Crypto", "Cryptocurrency", "DeFi Crypto")
- **Priority Display**: First 5 crypto markets shown by API order
- **Key Information**: Question, category, end date, and active status

### Sports Markets

Specialized section highlighting the **top 5 sports prediction markets**:

- **Comprehensive Coverage**: Case-insensitive search for "sports" in category field
- **Category Matching**: Markets like "Sports", "Sports Betting", "Football Sports", etc.
- **Curated Selection**: Top 5 sports markets displayed by API order
- **Essential Details**: Question, category, end date, and active status

## Additional Features

- **Market Categorization**: Intelligent filtering for crypto and sports markets
- **Binary Market Focus**: Yes/No outcome markets only
- **UTC Timezone Support**: Consistent time calculations across all markets
- **Graceful Error Handling**: Missing price data displayed as N/A

## Installation & Execution

### Prerequisites

- Python 3.8 or higher
- Virtual environment (recommended)

### Setup

1. **Clone the repository**:
   ```bash
   git clone <repository-url>
   cd polymarket
   ```

2. **Create and activate virtual environment**:
   ```bash
   python -m venv venv
   
   # Windows:
   venv\Scripts\activate
   
   # macOS/Linux:
   source venv/bin/activate
   ```

3. **Install dependencies**:
   ```bash
   pip install -r requirements.txt
   ```

### Running the Application

```bash
streamlit run app.py
```

The dashboard will automatically open in your browser at `http://localhost:8501`

## Technical Implementation

### API Integration

#### Primary API: Gamma API

The application uses the **Gamma API** as the primary data source:

- **Base URL**: `https://gamma-api.polymarket.com`
- **Endpoints Used**:
  - `/markets` - Fetches market data with filtering options
- **Authentication**: None required (public API)
- **Rate Limiting**: Built-in caching with 5-minute TTL to respect API limits

#### Secondary API: CLOB Client

The `py-clob-client` is implemented to fetch best bid prices based on clobTokenIds:

- **Purpose**: Fetches real-time order book prices using `clobTokenIds`
- **Implementation**: `src/clients/clob.py` contains `ClobClient.get_price(token_id)` method
- **Data Model Support**: Market model includes `clobTokenIds`, `yes_token_id`, `no_token_id`, `yes_price`, `no_price` fields
- **Current Status**: Available for integration but dashboard currently uses `outcomePrices` from Gamma API
- **Version**: `>=0.34.5`

### Market Filtering Logic

#### 48-Hour Closing Window

The application filters markets to show only those closing within the next 48 hours:

```python
def get_filtered_markets(self, limit: int = 100, offset: int = 0):
    now = datetime.now(timezone.utc)
    cutoff = now + timedelta(hours=48)
    params = {
        "active": "true",
        "closed": "false", 
        "endDateMax": cutoff.strftime('%Y-%m-%dT%H:%M:%SZ'),
        "binary": "true"
    }
```

**Filter Parameters**:
- **Active Only**: `"active": "true"`
- **Not Closed**: `"closed": "false"`
- **Time Window**: Markets with `endDate` ≤ current time + 48 hours
- **Binary Markets**: `"binary": "true"` (Yes/No outcomes only)

#### Category Selection Strategy

**Crypto Markets Detection**:
```python
def filter_crypto_markets(markets):
    return [market for market in markets 
            if market.get('category', '').lower().find('crypto') != -1]
```

**Sports Markets Detection**:
```python
def filter_sports_markets(markets):
    return [market for market in markets 
            if market.get('category', '').lower().find('sports') != -1]
```

### Data Handling

#### Price Data Management
- **Primary Source**: `outcomePrices` field from Gamma API
- **Missing Values**: Displays as `N/A` when `outcomePrices` field is absent or null
- **Display Format**: Shows raw `outcomePrices` array (e.g., `[0.45, 0.55]`)
- **Error Handling**: Graceful degradation when price data is unavailable

#### Time Calculations
- **Hours to Close**: Calculated as `(endDate - now).total_seconds() / 3600`
- **Missing End Dates**: Shows `None` for markets without `endDate` field
- **Timezone**: All calculations use UTC timezone

## Project Structure

```
polymarket/
├── app.py                 # Main Streamlit dashboard
├── requirements.txt       # Python dependencies
├── src/
│   ├── clients/
│   │   ├── gamma.py       # Gamma API client
│   │   └── clob.py        # CLOB client
│   └── core/
│       ├── select_focus.py # Market categorization logic
│       ├── models.py      # Data models
│       └── parse.py       # Parsing utilities
└── tests/
    ├── test_filtered_markets.py  # Test 48-hour filter
    └── test_focused_markets.py   # Test category selection
```

## Data Flow

1. **Market Fetching**: `GammaClient.get_all_markets()` retrieves all markets with 48-hour filter
2. **Categorization**: `get_focus_markets()` separates crypto and sports markets
3. **Dashboard Display**: Streamlit renders paginated tables and focus sections
4. **Caching**: 5-minute TTL cache reduces API calls and improves performance

## Testing & Dependencies

### Testing

Run the test files to verify functionality:

```bash
# Test 48-hour filtering
python tests/test_filtered_markets.py

# Test market categorization
python tests/test_focused_markets.py
```

### Dependencies

- **streamlit** (>=1.28.0): Web dashboard framework
- **requests** (>=2.28.0): HTTP client for API calls
- **pandas**: Data manipulation and display
- **pydantic** (>=2.0.0): Data validation
- **python-dateutil** (>=2.8.0): Date utilities
- **py-clob-client** (>=0.34.5): Optional CLOB trading client
