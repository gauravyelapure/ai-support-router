import streamlit as st
import pandas as pd
from db import fetch_all_tickets
import os
from dotenv import load_dotenv

# ---------------- LOAD ENV ----------------
load_dotenv()

ADMIN_USERNAME = os.getenv("ADMIN_USERNAME")
ADMIN_PASSWORD = os.getenv("ADMIN_PASSWORD")

# ---------------- PAGE CONFIG ----------------
st.set_page_config(page_title="Admin Dashboard", layout="wide")

# ---------------- CUSTOM CSS ----------------
st.markdown("""
<style>
.main {
    background-color: #0f172a;
}
.title {
    font-size: 34px;
    font-weight: bold;
    color: #38bdf8;
}
.card {
    background-color: #1e293b;
    padding: 15px;
    border-radius: 12px;
    text-align: center;
}
.metric {
    font-size: 28px;
    font-weight: bold;
}
.label {
    color: #94a3b8;
}
</style>
""", unsafe_allow_html=True)

# ---------------- LOGIN ----------------
def login():
    st.title("🔐 Admin Login")

    username = st.text_input("Username")
    password = st.text_input("Password", type="password")

    if st.button("Login"):
        if username == ADMIN_USERNAME and password == ADMIN_PASSWORD:
            st.session_state.authenticated = True
            st.rerun()
        else:
            st.error("❌ Invalid credentials")


# ---------------- DASHBOARD ----------------
def dashboard():
    st.markdown('<div class="title">📊 Admin Dashboard</div>', unsafe_allow_html=True)

    # Logout
    if st.sidebar.button("🚪 Logout"):
        st.session_state.authenticated = False
        st.rerun()

    rows = fetch_all_tickets()

    if rows:
        df = pd.DataFrame(rows, columns=[
            "id", "time", "input", "category",
            "priority", "confidence", "department", "reason"
        ])

        # ---------------- KPI CARDS ----------------
        total = len(df)
        high = len(df[df["priority"] == "High"])
        billing = len(df[df["category"] == "Billing"])
        technical = len(df[df["category"] == "Technical"])

        col1, col2, col3, col4 = st.columns(4)

        col1.markdown(f"""
        <div class="card">
            <div class="metric">{total}</div>
            <div class="label">Total Tickets</div>
        </div>
        """, unsafe_allow_html=True)

        col2.markdown(f"""
        <div class="card">
            <div class="metric">{high}</div>
            <div class="label">High Priority</div>
        </div>
        """, unsafe_allow_html=True)

        col3.markdown(f"""
        <div class="card">
            <div class="metric">{billing}</div>
            <div class="label">Billing Issues</div>
        </div>
        """, unsafe_allow_html=True)

        col4.markdown(f"""
        <div class="card">
            <div class="metric">{technical}</div>
            <div class="label">Technical Issues</div>
        </div>
        """, unsafe_allow_html=True)

        st.markdown("---")

        # ---------------- CHARTS ----------------
        col1, col2 = st.columns(2)

        with col1:
            st.subheader("📂 Category Distribution")
            st.bar_chart(df["category"].value_counts())

        with col2:
            st.subheader("⚡ Priority Distribution")
            st.bar_chart(df["priority"].value_counts())

        st.markdown("---")

        # ---------------- TABLE ----------------
        st.subheader("📋 Recent Tickets")

        df = df.drop(columns=["id"])
        df.reset_index(drop=True, inplace=True)
        df.index += 1

        st.dataframe(df, use_container_width=True)

    else:
        st.warning("No data available")


# ---------------- APP FLOW ----------------
if "authenticated" not in st.session_state:
    st.session_state.authenticated = False

if not st.session_state.authenticated:
    login()
else:
    dashboard()