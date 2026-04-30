import streamlit as st
import pandas as pd

st.title("🚨 AEGIS - SOS Validation System")

# Store alerts
if "alerts" not in st.session_state:
    st.session_state.alerts = []

# Input
user_id = st.text_input("User ID")
location = st.selectbox("Location", ["Home", "College", "Street"])

# Send SOS
if st.button("Send SOS 🚨"):
    alert = {"user_id": user_id, "location": location}
    st.session_state.alerts.append(alert)

    # Get user alerts
    user_alerts = [a for a in st.session_state.alerts if a["user_id"] == user_id]

    score = 0
    reasons = []

    # Frequency check
    if len(user_alerts) >= 3:
        score += 40
        reasons.append("High frequency alerts")

    # Same location
    last_locations = [a["location"] for a in user_alerts[-3:]]
    if len(set(last_locations)) == 1 and len(last_locations) == 3:
        score += 30
        reasons.append("Repeated same location")

    # Location change
    if len(user_alerts) >= 2:
        if user_alerts[-1]["location"] != user_alerts[-2]["location"]:
            score += 20
            reasons.append("Location changing frequently")

    # Status
    if score < 30:
        status = "GENUINE"
        st.success(f"✅ {status}")
    elif score < 70:
        status = "SUSPICIOUS"
        st.warning(f"⚠️ {status}")
    else:
        status = "HIGHLY SUSPICIOUS"
        st.error(f"🚫 {status}")

    st.write("Score:", score)
    st.write("Reason:", ", ".join(reasons))

# Dashboard
st.subheader("📊 Alert Dashboard")

if st.session_state.alerts:
    df = pd.DataFrame(st.session_state.alerts)
    st.dataframe(df)