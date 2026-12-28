import streamlit as st

from app_model.db import connect_database
from app_model.records import EarthquakeRecords, get_columns
from app_model.session import require_login

st.set_page_config(page_title="Data", layout="wide")
require_login()

st.title("🌍 Earthquake Records")
st.write("Search, sort and explore earthquake records.")
st.info(
    "Earthquakes occur when energy is released within the Earth's crust. "
    "This dataset contains information about recorded earthquakes, "
    "including their location, magnitude, depth and significance. "
    "Use the filters below to explore individual records and understand "
    "the information collected."
)

st.divider()
conn = connect_database()
records = EarthquakeRecords(conn)
try:
    df = records.get_all_records()
except Exception as e:
    st.error(f"Database error: {e}")
    st.stop()

if df.empty:
    st.info("The database has no data yet. Run `python load_data.py` in the terminal first.")
    st.stop()

# search
st.subheader("Search Records")
left, right = st.columns([1, 2])
search_column = left.selectbox("Search in column", get_columns(conn))
search_text = right.text_input("Contains")
if search_text:
    df = records.search_records(search_column, search_text)

# sort
st.subheader("Sort Records")
sort_column = st.selectbox("Sort by", df.columns)
largest_first = st.checkbox("Largest first", value=True)
df = df.sort_values(sort_column, ascending=not largest_first)

st.divider()
st.subheader("Earthquake Data")
st.caption(f"Showing {len(df)} of {records.count_records()} records")
st.dataframe(df, hide_index=True, use_container_width=True)
conn.close()