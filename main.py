import streamlit as st
import base64
from pathlib import Path
from app_model.db import connect_database
from app_model.schema import create_user_table
from app_model.session import init_session, log_in, log_out
from app_model.users import get_user, login_user, register_user
from app_model.records import EarthquakeRecords, load_csv

st.set_page_config(page_title="Earthquake Data Explorer", layout="wide")

hero_path = Path(__file__).parent / "assets" / "Map_of_earthquakes_1900-.svg.webp"
hero_image = base64.b64encode(hero_path.read_bytes()).decode() if hero_path.exists() else ""

st.markdown(
    f"""
    <style>
    .hero {{
        background-image:
            linear-gradient(90deg, rgba(3,15,35,0.95),
            rgba(3,15,35,0.15)),
            url("data:image/png;base64,{hero_image}");
        background-size: cover;
        background-position: center;
        padding: 55px 40px;
        min-height: 390px;
        border-radius: 12px;
    }}
    .hero h1 {{
        color: white;
        font-size: 58px;
        line-height: 1.1;
    }}
    .hero p {{
        color: #e6efff;
        font-size: 19px;
    }}
    </style>

    <div class="hero">
        <h1>Earthquake<br>Data Explorer</h1>
        <p>Explore real-time earthquake data, view global<br>
        patterns and discover insights.</p>
    </div>
    """,
    unsafe_allow_html=True
)

init_session()

conn = connect_database()
create_user_table(conn)

csv_file = Path(__file__).parent / "DATA" / "raw.csv"

cur = conn.cursor()
cur.execute(
    "SELECT name FROM sqlite_master WHERE type='table' AND name='records'"
)
records_table_exists = cur.fetchone() is not None

if not records_table_exists and csv_file.exists():
    load_csv(conn, csv_file)

elif records_table_exists:
    records = EarthquakeRecords(conn)
    if records.count_records() == 0 and csv_file.exists():
        load_csv(conn, csv_file)

st.divider()

if st.session_state["logged_in"]:
    st.subheader("📍Welcome back to Earthquake Data Explorer!")
    st.success(f"You are logged in as {st.session_state['username']}.")
    st.write("Use the navigation menu on the left to explore the different features such as **Data**, **Dashboard**, **Manage** and **Ask AI**")
    col1, col2, col3, col4 = st.columns(4)
    with col1:
        st.info("📶 **Data**\n\nView and search earthquake records")
    with col2:
        st.info("📊 **Dashboard**\n\nExplore earthquake charts and statistics")
    with col3:
        st.info("⚙️ **Manage**\n\nAdd, edit and delete earthquake records")
    with col4:
        st.info("🤖 **Ask AI**\n\nAsk questions about earthquake data")

    st.divider()

    if st.button("Log out"):
        log_out()
        st.rerun()
else:
    st.subheader("Get Started")
    st.write("Log in to your account or register as a new user")
    login_tab, register_tab = st.tabs(["Log in", "Register"])

    with login_tab:
        with st.form("login_form"):
            username = st.text_input("Username")
            password = st.text_input("Password", type="password")
            submitted = st.form_submit_button("Log in", use_container_width=True)
        if submitted:
            ok, message = login_user(conn, username, password)
            if ok:
                user = get_user(conn, username.strip())
                log_in(user[1], user[3])          # the username and role stored in the database
                st.rerun()
            else:
                st.error(message)

    with register_tab:
        st.write("Create an account to access the application")
        with st.form("register_form"):
            new_name = st.text_input("Choose a username")
            new_password = st.text_input("Choose a password (8+ characters)", type="password")
            confirm = st.text_input("Confirm password", type="password")
            registered = st.form_submit_button("Create account", use_container_width=True)
        if registered:
            if new_password != confirm:
                st.error("The two passwords do not match.")
            else:
                ok, message = register_user(conn, new_name, new_password)
                if ok:
                    st.success(message)
                else:
                    st.error(message)

conn.close()
