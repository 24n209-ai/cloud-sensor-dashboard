import requests
import streamlit as st

st.title("Cloud Sensor Dashboard")

url = "https://cloud-sensor-dashboard-dgyh.vercel.app/api/sensor"  # update with your real Vercel URL
try:
    response = requests.get(url)
    if response.status_code == 200:
        data = response.json()

        # Show metrics
        st.metric("Temperature", f"{data['temperature']} °C")
        st.metric("Humidity", f"{data['humidity']} %")
        st.write("Last updated:", data["timestamp"])

        # Alert logic
        if data["temperature"] > 80:
            st.error("⚠️ ALERT: Temperature is above 80 °C!")
        else:
            st.success("✅ Status OK: Temperature is safe.")
    else:
        st.error(f"API error: {response.status_code}")
except Exception as e:
    st.error("Failed to fetch data")
    st.write(e)
