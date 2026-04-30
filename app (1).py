import streamlit as st
import time, math, pandas as pd

st.set_page_config(layout="wide")

# ---------- UI ----------
st.title("🚨 AEGIS - Intelligent SOS System")
st.caption("Smart SOS Validation with Behavioral Analysis")

# ---------- STORAGE ----------
if "alerts" not in st.session_state:
    st.session_state.alerts = []

# ---------- INPUT ----------
col1, col2 = st.columns([1,2])

with col1:
    st.subheader("📡 Send Alert")

    user_id = st.text_input("👤 Enter your ID")

    # 👉 Manual location input
    coords = st.text_input("📍 Enter Location (lat,long)", "13.0827,80.2707")

    send = st.button("🚨 Send SOS", use_container_width=True)

# ---------- HELPER ----------
def distance(a,b):
    try:
        lat1,lon1 = map(float,a.split(","))
        lat2,lon2 = map(float,b.split(","))
        return math.sqrt((lat2-lat1)**2+(lon2-lon1)**2)
    except:
        return 0

# ---------- LOGIC ----------
if send:
    if not user_id or not coords:
        st.error("Enter all fields")
    else:
        now = time.time()

        alert = {"user": user_id, "location": coords, "time": now}
        st.session_state.alerts.append(alert)

        user_alerts = [a for a in st.session_state.alerts if a["user"] == user_id]
        recent = st.session_state.alerts[-5:]

        score = 0
        reasons = []

        # Rules
        if len(user_alerts) >= 3:
            score += 30
            reasons.append("High frequency alerts")

        last_locs = [a["location"] for a in user_alerts[-3:]]
        if len(set(last_locs)) == 1 and len(last_locs) == 3:
            score += 30
            reasons.append("Repeated same location")

        if len(user_alerts) >= 2:
            if distance(user_alerts[-1]["location"], user_alerts[-2]["location"]) > 5:
                score += 40
                reasons.append("Impossible movement")

        same_area = [a for a in recent if distance(a["location"], coords) < 0.01]
        if len(set([a["user"] for a in same_area])) >= 3:
            score -= 40
            reasons.append("Multi-user validation")

        # Behavior
        if len(set(last_locs)) == 1:
            behavior = "Repeated"
        elif len(set(last_locs)) > 2:
            behavior = "Erratic"
        else:
            behavior = "Stable"

        # Status
        if score < 30:
            status = "GENUINE"
            st.success("✅ GENUINE ALERT")
        elif score < 70:
            status = "SUSPICIOUS"
            st.warning("⚠️ SUSPICIOUS ALERT")
        else:
            status = "HIGHLY SUSPICIOUS"
            st.error("🚫 HIGHLY SUSPICIOUS")

        st.metric("Risk Score", score)
        st.write("🧠 Behavior:", behavior)
        st.write("📌 Reasons:", ", ".join(reasons) if reasons else "Normal")

        alert.update({"score":score,"status":status,"behavior":behavior})

# ---------- DASHBOARD ----------
st.subheader("📊 Activity Overview")

if st.session_state.alerts:
    df = pd.DataFrame(st.session_state.alerts)

    colA, colB = st.columns(2)
    colA.metric("Total Alerts", len(df))
    colB.metric("Users", df["user"].nunique())

    st.dataframe(df[["user","location","score","status","behavior"]], use_container_width=True)
    st.bar_chart(df["status"].value_counts())

else:
    st.info("No alerts yet — try sending one 🚀")
