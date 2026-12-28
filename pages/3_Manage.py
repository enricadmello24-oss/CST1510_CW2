import pandas as pd
import streamlit as st

from app_model.db import connect_database
from app_model.records import add_record, delete_record, EarthquakeRecords, get_columns, update_record, count_records
from app_model.session import require_login

st.set_page_config(page_title="Manage", layout="wide")
require_login()

st.title("🗂️ Manage Earthquake Records")
st.write("Add, edit or delete earthquake records.")
st.divider()

conn = connect_database()

records = EarthquakeRecords(conn)
df = records.get_all_records()
# Record overview
c1, c2 = st.columns(2)
c1.metric("Total Records", count_records(conn))
c2.metric("Available Columns", len(get_columns(conn)))

st.divider()

# Recently added records
st.subheader("Recently Added Records")
recent = df.sort_values("row_id", ascending=False).head(5)
st.dataframe(recent, hide_index=True, use_container_width=True)

st.divider()

# View record details
st.subheader("View Record Details")

selected_id = st.selectbox(
    "Select a record ID",
    df["row_id"].tolist(),
    key="view_id"
)

selected_record = df[df["row_id"] == selected_id]
st.dataframe(selected_record, hide_index=True, use_container_width=True)

st.divider()
if df.empty:
    st.info("The database is empty. Run `python load_data.py` in the terminal first.")
    st.stop()

columns = get_columns(conn)
is_number = {c: pd.api.types.is_numeric_dtype(df[c]) for c in columns}

add_tab, edit_tab, delete_tab = st.tabs(["Add a row", "Edit a value", "Delete a row"])

with add_tab:
    with st.form("add_form"):
        st.subheader("Add a New Record")
        st.write("Enter the earthquake details below")
        values = {}
        for column in columns:
            if is_number[column]:
                values[column] = st.number_input(column, value=0.0)
            else:
                values[column] = st.text_input(column)
        if st.form_submit_button("Add row"):
            add_record(conn, values)
            st.success("Row added.")

with edit_tab:
    st.subheader("Edit an Existing Record")
    st.write("Choose a row ID and the value you want to update")
    left, right = st.columns(2)
    row_id = left.number_input("row_id (shown on the Data page)", min_value=1, step=1, key="edit_id")
    column = right.selectbox("Column to change", columns, key="edit_col")
    if is_number[column]:
        new_value = st.number_input("New value", value=0.0, key="edit_number")
    else:
        new_value = st.text_input("New value", key="edit_text")
    if st.button("Save change"):
        if update_record(conn, int(row_id), column, new_value):
            st.success("Updated.")
        else:
            st.error("No row has that id.")

with delete_tab:
    st.subheader("Delete a Record")
    st.write("Select the record you want to permanently delete.")
    delete_id = st.number_input("row_id of the row to delete", min_value=1, step=1, key="delete_id")
    sure = st.checkbox("Yes, delete it")
    if st.button("Delete row", disabled=not sure):
        if delete_record(conn, int(delete_id)):
            st.success("Deleted.")
        else:
            st.error("No row has that id.")

conn.close()