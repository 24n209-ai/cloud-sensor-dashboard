import requests
import streamlit as st

st.title("Cloud Sensor Dashboard")

url = "https://cloud-sensor-dashboard.vercel.app/api/sensor"
try:
    response = requests.get(url)
    data = response.json()

    st.metric("Temperature", f"{data['temperature']} °C")
    st.metric("Humidity", f"{data['humidity']} %")
    st.write("Last updated:", data["timestamp"])
except Exception as e:
    st.error("Failed to fetch data")
    st.write(e)
