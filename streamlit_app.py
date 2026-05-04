import streamlit as st
from classifier import classify_ticket
from router import map_department
from guardrails import apply_fallback
from db import create_table, insert_ticket

import datetime

# ---------------- PAGE CONFIG ----------------
st.set_page_config(page_title="AI Support Router", layout="centered")

# ---------------- CUSTOM CSS ----------------
st.markdown("""
    <style>
    .main {
        background-color: #0f172a;
    }
    .title {
        font-size: 36px;
        font-weight: bold;
        color: #38bdf8;
        text-align: center;
        margin-bottom: 10px;
    }
    .subtitle {
        text-align: center;
        color: #94a3b8;
        margin-bottom: 30px;
    }
    .card {
        background-color: #1e293b;
        padding: 20px;
        border-radius: 15px;
        margin-top: 20px;
        box-shadow: 0px 4px 20px rgba(0,0,0,0.3);
    }
    </style>
""", unsafe_allow_html=True)

# ---------------- HEADER ----------------
st.markdown('<div class="title">🤖 AI Support Router</div>', unsafe_allow_html=True)
st.markdown('<div class="subtitle">Smart ticket classification & routing system</div>', unsafe_allow_html=True)

# Initialize DB
create_table()

# ---------------- INPUT SECTION ----------------
st.markdown("### 📝 Describe Your Issue")

user_input = st.text_area(
    "Enter your issue below",
    placeholder="e.g. Payment failed but money deducted...",
    height=120
)

# ---------------- BUTTON ----------------
if st.button("🚀 Submit Issue"):

    if user_input.strip() == "":
        st.warning("⚠️ Please enter a message")

    else:
        with st.spinner("🔍 Analyzing your issue..."):
            raw_result = classify_ticket(user_input)
            result = apply_fallback(raw_result, user_input)

        category = result.get("category", "Unknown")
        priority = result.get("priority", "Unknown")
        confidence = result.get("confidence", 0)
        reason = result.get("reason", "Not provided")

        department = map_department(category)

        # ---------------- RESULT CARD ----------------
        st.markdown('<div class="card">', unsafe_allow_html=True)

        st.markdown("### 📊 Analysis Result")

        col1, col2 = st.columns(2)
        col1.metric("📂 Category", category)
        col2.metric("⚡ Priority", priority)

        st.write(f"**🏢 Department:** {department}")
        st.write(f"**🎯 Confidence:** {confidence}%")
        st.write(f"**💡 Reason:** {reason}")

        # Alerts
        if priority.lower() == "high":
            st.error("🚨 High Priority Issue! Immediate attention required!")

        if result.get("needs_review", False):
            st.warning("⚠️ Needs manual review (uncertain classification)")

        st.success(f"✅ Routed to {department}")

        st.markdown('</div>', unsafe_allow_html=True)

        # ---------------- SAVE TO DB ----------------
        entry = {
            "time": datetime.datetime.now(),
            "input": user_input,
            "category": category,
            "priority": priority,
            "confidence": confidence,
            "department": department,
            "reason": reason
        }

        insert_ticket(entry)