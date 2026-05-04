import psycopg2
import os
from dotenv import load_dotenv

load_dotenv()

DATABASE_URL = os.getenv("DATABASE_URL")

def get_connection():
    return psycopg2.connect(DATABASE_URL)

# ---------------- CREATE TABLE ----------------
def create_table():
    conn = get_connection()
    cur = conn.cursor()

    cur.execute("""
        CREATE TABLE IF NOT EXISTS tickets (
            id SERIAL PRIMARY KEY,
            time TIMESTAMP,
            input TEXT,
            category TEXT,
            priority TEXT,
            confidence INT,
            department TEXT,
            reason TEXT
        )
    """)

    conn.commit()
    cur.close()
    conn.close()

# ---------------- INSERT ----------------
def insert_ticket(data):
    conn = get_connection()
    cur = conn.cursor()

    cur.execute("""
        INSERT INTO tickets (time, input, category, priority, confidence, department, reason)
        VALUES (%s, %s, %s, %s, %s, %s, %s)
    """, (
        data["time"],
        data["input"],
        data["category"],
        data["priority"],
        data["confidence"],
        data["department"],
        data["reason"]
    ))

    conn.commit()
    cur.close()
    conn.close()

# ---------------- FETCH LAST 10 (for sidebar) ----------------
def fetch_tickets():
    conn = get_connection()
    cur = conn.cursor()

    cur.execute("""
        SELECT * FROM tickets
        ORDER BY time ASC
        LIMIT 10
    """)

    rows = cur.fetchall()

    cur.close()
    conn.close()

    return rows

# ---------------- FETCH ALL (for dashboard) ----------------
def fetch_all_tickets():
    conn = get_connection()
    cur = conn.cursor()

    cur.execute("""
        SELECT * FROM tickets
        ORDER BY time ASC
    """)

    rows = cur.fetchall()

    cur.close()
    conn.close()

    return rows

# ---------------- CLEAR TABLE (optional utility) ----------------
def clear_tickets():
    conn = get_connection()
    cur = conn.cursor()

    cur.execute("DELETE FROM tickets")

    conn.commit()
    cur.close()
    conn.close()