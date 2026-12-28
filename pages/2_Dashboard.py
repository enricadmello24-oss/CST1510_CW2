import streamlit as st

from app_model.db import connect_database
from app_model.records import EarthquakeRecords
from app_model.session import require_login

st.set_page_config(page_title="Dashboard", layout="wide")
require_login()

st.title("🗺️ Earthquake Dashboard")
st.write("Explore earthquake records, statistics and patterns")
st.divider()

conn = connect_database()
records = EarthquakeRecords(conn)
df = records.get_all_records()
conn.close()

if df.empty:
    st.info("The database is empty. Run `python load_data.py` in the terminal first.")
    st.stop()

# choose what to look at
text_columns = list(df.select_dtypes(exclude="number").columns)
number_columns = [c for c in df.select_dtypes("number").columns if c != "row_id"]

category = st.sidebar.selectbox("Group by (text column)", text_columns)
value = st.sidebar.selectbox("Measure (number column)", number_columns)

# filter
choices = sorted(df[category].dropna().unique())
chosen = st.sidebar.multiselect(f"Show these {category} values", choices, default=choices)
df = df[df[category].isin(chosen)].dropna(subset=[value])

if df.empty:
    st.warning("No rows match these filters.")
    st.stop()

st.subheader("Understanding the Visualisations")

st.info(
    f"The charts below explore earthquake records grouped by "
    f"'{category}'. They also compare the selected numerical "
    f"measurement, '{value}', across the selected groups."
)

st.info(
    f"The first chart shows the number of records in each "
    f"'{category}' group. The second compares the average "
    f"'{value}' for those groups. The final chart shows the "
    f"'{value}' measurements across the filtered records."
)

# headline numbers
c1, c2, c3 = st.columns(3)
c1.metric("Total Records", len(df))
c2.metric(f"Average {value}", round(df[value].mean(), 2))
c3.metric(f"Highest {value}", df[value].max())

# charts
st.subheader("Earthquake Analysis")
left, right = st.columns(2)
with left:
    with st.container(border=True):
        st.subheader(f"Number of records by {category}")
        st.bar_chart(df[category].value_counts())
with right:
    with st.container(border=True):
        st.subheader(f"Average {value} by {category}")
        st.bar_chart(df.groupby(category)[value].mean())
st.divider()
st.subheader(f"Overview of {value}")
st.line_chart(df[value].reset_index(drop=True))