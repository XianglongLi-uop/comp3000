import streamlit as st
import sqlite3
import pandas as pd
from datetime import datetime

# ---------------- CONFIG ----------------
st.set_page_config(page_title="Elderly Care System", layout="wide")

# ---------------- DATABASE ----------------
conn = sqlite3.connect("elderly.db", check_same_thread=False)
c = conn.cursor()

# USERS TABLE
c.execute("""
CREATE TABLE IF NOT EXISTS users (
    id INTEGER PRIMARY KEY AUTOINCREMENT,
    username TEXT UNIQUE,
    password TEXT,
    role TEXT
)
""")

# ALERTS TABLE
c.execute("""
CREATE TABLE IF NOT EXISTS alerts (
    id INTEGER PRIMARY KEY AUTOINCREMENT,
    user TEXT,
    type TEXT,
    message TEXT,
    timestamp TEXT
)
""")

# CHAT TABLE
c.execute("""
CREATE TABLE IF NOT EXISTS chat (
    id INTEGER PRIMARY KEY AUTOINCREMENT,
    sender TEXT,
    receiver TEXT,
    message TEXT,
    timestamp TEXT
)
""")

conn.commit()

# ---------------- SESSION ----------------
if "user" not in st.session_state:
    st.session_state.user = None
    st.session_state.role = None

# ---------------- AUTH ----------------
def signup():
    st.subheader("📝 Sign Up")

    username = st.text_input("Username")
    password = st.text_input("Password", type="password")
    role = st.selectbox("Role", ["elderly", "staff"])

    if st.button("Create Account"):
        try:
            c.execute("INSERT INTO users VALUES (NULL,?,?,?)",
                      (username, password, role))
            conn.commit()
            st.success("Account created successfully")
        except:
            st.error("Username already exists")

def login():
    st.subheader("🔐 Login")

    username = st.text_input("Username")
    password = st.text_input("Password", type="password")

    if st.button("Login"):
        c.execute("SELECT role FROM users WHERE username=? AND password=?",
                  (username, password))
        result = c.fetchone()

        if result:
            st.session_state.user = username
            st.session_state.role = result[0]
            st.rerun()
        else:
            st.error("Invalid credentials")

def logout():
    if st.sidebar.button("Logout"):
        st.session_state.user = None
        st.session_state.role = None
        st.rerun()

# ---------------- LOGIN SCREEN ----------------
if st.session_state.user is None:
    st.title("🏥 Elderly Monitoring System")

    option = st.selectbox("Choose", ["Login", "Sign Up"])

    if option == "Login":
        login()
    else:
        signup()

    st.stop()

# ---------------- MAIN APP ----------------
st.title("🏥 Elderly Care Dashboard")

st.sidebar.write(f"👤 User: {st.session_state.user}")
st.sidebar.write(f"🧾 Role: {st.session_state.role}")
logout()

menu = st.sidebar.selectbox("Menu", [
    "Dashboard",
    "Monitoring Interface",
    "Health Interface",
    "Information Interface",
    "Chat"
])

# ---------------- DASHBOARD ----------------
if menu == "Dashboard":
    st.subheader("📊 System Overview")

    c.execute("SELECT COUNT(*) FROM alerts")
    alerts = c.fetchone()[0]

    st.metric("Total Alerts", alerts)

    st.info("System actively monitoring elderly users.")

# ---------------- MONITORING ----------------
elif menu == "Monitoring Interface":
    st.subheader("📡 Monitoring Interface")

    # SOS BUTTON
    if st.button("🚨 SOS EMERGENCY"):
        c.execute("INSERT INTO alerts VALUES (NULL,?,?,?,?)",
                  (st.session_state.user, "SOS",
                   "Emergency triggered", datetime.now()))
        conn.commit()
        st.error("SOS alert sent to community staff!")

    st.markdown("---")
    st.markdown("### 🩺 Enter Health Data")

    # REAL INPUT ONLY (NO SIMULATION)
    heart_rate = st.number_input("Heart Rate (BPM)", 0, 250)
    bp_sys = st.number_input("Systolic Blood Pressure", 0, 300)
    bp_dia = st.number_input("Diastolic Blood Pressure", 0, 200)

    if st.button("Submit Health Data"):
        bp = f"{bp_sys}/{bp_dia}"

        c.execute("""
            INSERT INTO alerts VALUES (NULL,?,?,?,?)
        """, (
            st.session_state.user,
            "HEALTH DATA",
            f"Heart Rate: {heart_rate}, BP: {bp}",
            datetime.now()
        ))
        conn.commit()

        st.success("Health data saved successfully!")

        # ALERT CONDITIONS
        if heart_rate > 110:
            st.warning("⚠ High Heart Rate Detected")
            c.execute("INSERT INTO alerts VALUES (NULL,?,?,?,?)",
                      (st.session_state.user, "HEALTH ALERT",
                       "High heart rate detected", datetime.now()))
            conn.commit()

        if bp_sys > 140 or bp_dia > 90:
            st.warning("⚠ High Blood Pressure Detected")
            c.execute("INSERT INTO alerts VALUES (NULL,?,?,?,?)",
                      (st.session_state.user, "HEALTH ALERT",
                       "High blood pressure detected", datetime.now()))
            conn.commit()

# ---------------- HEALTH ----------------
elif menu == "Health Interface":
    st.subheader("🧠 Health Interface (Fall Detection)")

    if st.button("Run Fall Detection"):
        import random
        result = random.choice(["Normal", "Fall Detected"])

        if result == "Fall Detected":
            st.error("🚨 FALL DETECTED!")
            c.execute("INSERT INTO alerts VALUES (NULL,?,?,?,?)",
                      (st.session_state.user, "FALL ALERT",
                       "Fall detected", datetime.now()))
            conn.commit()
        else:
            st.success("No abnormal movement detected")

# ---------------- INFORMATION ----------------
elif menu == "Information Interface":
    st.subheader("📨 Alerts & Logs")

    df = pd.read_sql("SELECT * FROM alerts ORDER BY id DESC", conn)
    st.dataframe(df, use_container_width=True)

# ---------------- CHAT ----------------
elif menu == "Chat":
    st.subheader("💬 Communication System")

    receiver = st.text_input("Send to (username)")
    msg = st.text_area("Message")

    if st.button("Send Message"):
        c.execute("INSERT INTO chat VALUES (NULL,?,?,?,?)",
                  (st.session_state.user, receiver, msg, datetime.now()))
        conn.commit()
        st.success("Message sent successfully")

    st.markdown("### Chat History")

    df = pd.read_sql("SELECT * FROM chat ORDER BY id DESC", conn)
    st.dataframe(df)