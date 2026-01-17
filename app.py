import streamlit as st
import pandas as pd
from datetime import datetime
from src.clients.gamma import GammaClient
from src.core.select_focus import get_focus_markets

st.set_page_config(
    page_title="Polymarket Dashboard",
    page_icon="📊",
    layout="wide"
)

st.title("📊 Polymarket Market Dashboard")

st.sidebar.header("Controls")

# Pagination
page_size = st.sidebar.selectbox("Rows per page", [10, 25, 50, 100], index=1)
page_number = st.sidebar.number_input(
    "Page", 
    min_value=1, 
    value=int(st.query_params.get("page", 1)), 
    step=1
)

# Refresh button
if st.sidebar.button("Refresh Data"):
    st.cache_data.clear()
    st.rerun()

# Load data
@st.cache_data(ttl=300)
def load_all_markets():
    client = GammaClient()
    return client.get_all_markets(limit=1000)

@st.cache_data(ttl=300)
def load_focus_markets():
    client = GammaClient()
    return client.get_all_focus_markets(limit=1000)

# Main content
with st.spinner("Loading markets..."):
    all_markets = load_all_markets()

if not all_markets:
    st.error("No markets found!")
    st.stop()

df = pd.DataFrame(all_markets)

from datetime import datetime, timezone
now = datetime.now(timezone.utc)
df['hours_to_close'] = df.apply(lambda row: 
    (datetime.fromisoformat(row['endDate'].replace('Z', '+00:00')) - now).total_seconds() / 3600 
    if pd.notna(row['endDate']) else None, axis=1)

df.insert(0, '#', range(1, len(df) + 1))

# Calculate pagination
total_pages = (len(df) + page_size - 1) // page_size
start_idx = (page_number - 1) * page_size
end_idx = start_idx + page_size

# Ensure page number is valid
if page_number > total_pages:
    page_number = total_pages
    start_idx = (page_number - 1) * page_size
    end_idx = start_idx + page_size

# Display pagination info
st.sidebar.write(f"Showing {start_idx + 1}-{min(end_idx, len(df))} of {len(df)} markets")

# Paginated data
paginated_df = df.iloc[start_idx:end_idx]

display_columns = [
    '#', 'category', 'question', 'endDate', 'hours_to_close', 'outcomePrices', 'slug'
]

# Filter columns that exist in the dataframe
available_columns = [col for col in display_columns if col in paginated_df.columns]

st.dataframe(
    paginated_df[available_columns],
    width='stretch',
    hide_index=True
)

# Pagination controls at bottom
col1, col2, col3 = st.columns([1, 2, 1])

with col1:
    if st.button("← Previous", disabled=page_number <= 1):
        st.query_params.page = max(1, page_number - 1)
        st.rerun()

with col2:
    st.write(f"Page {page_number} of {total_pages}")

with col3:
    if st.button("Next →", disabled=page_number >= total_pages):
        st.query_params.page = page_number + 1
        st.rerun()

##################################
st.markdown("<br><br>", unsafe_allow_html=True)

# Crypto & Sports Markets Section
st.subheader("🎯 Focus Markets: Crypto & Sports")
# Filter from backend
focus_markets = get_focus_markets(load_focus_markets())
crypto_markets_data = focus_markets['crypto']
sports_markets_data = focus_markets['sports']
# Convert to DataFrames for display
crypto_markets = pd.DataFrame(crypto_markets_data)
sports_markets = pd.DataFrame(sports_markets_data)
# Add row numbers to focus markets
if len(crypto_markets) > 0:
    crypto_markets.insert(0, '#', range(1, len(crypto_markets) + 1))
if len(sports_markets) > 0:
    sports_markets.insert(0, '#', range(1, len(sports_markets) + 1))
# Create columns for side-by-side display
col1, col2 = st.columns(2)
with col1:
    st.write("🪙 **Crypto Markets**")
    if len(crypto_markets) > 0:
        # Show top 5 crypto markets
        crypto_display = crypto_markets.head(5)[['#', 'question', 'category', 'endDate', 'active']]
        st.dataframe(crypto_display, width='stretch', hide_index=True)
    else:
        st.info("No crypto markets found")
with col2:
    st.write("⚽ **Sports Markets**")
    if len(sports_markets) > 0:
        # Show top 5 sports markets
        sports_display = sports_markets.head(5)[['#', 'question', 'category', 'endDate', 'active']]
        st.dataframe(sports_display, width='stretch', hide_index=True)
    else:
        st.info("No sports markets found")

##################################
st.markdown("<br><br>", unsafe_allow_html=True)

# Summary stats
st.subheader("📈 Market Summary")
col1, col2, col3, col4 = st.columns(4)

with col1:
    st.metric("Total Markets", len(df))

with col2:
    st.metric("Active Markets", len(df[df['active'] == True]))

with col3:
    st.metric("Crypto Markets", len(crypto_markets))

with col4:
    st.metric("Sports Markets", len(sports_markets))