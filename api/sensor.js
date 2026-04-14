// api/sensor.js
export default async function handler(req, res) {
  try {
    // Replace with your real sensor server API
    const response = await fetch(https://cloud-sensor-dashboard.vercel.app/api/sensor);
    const sensorData = await response.json();

    res.status(200).json({
      temperature: sensorData.temperature,
      humidity: sensorData.humidity,
      timestamp: new Date().toISOString()
    });
  } catch (error) {
    res.status(500).json({ error: "Failed to fetch sensor data" });
  }
}
