import asyncio
import random
from datetime import datetime
import aiohttp

# The API endpoint you built in app/routers/telemetry.py
API_URL = "http://localhost:8000/api/v1/telemetry/"

async def send_metric(session):
    """Generates a random temperature reading and sends it to the API."""
    payload = {
        "sensor_id": "sensor-01",
        "metric_type": "temperature",
        "value": round(random.uniform(20.0, 35.0), 2),  # Random temp between 20°C and 35°C
        "timestamp": datetime.utcnow().isoformat()
    }
    
    try:
        async with session.post(API_URL, json=payload) as response:
            if response.status == 201:
                data = await response.json()
                print(f"✅ Success! Sent: {payload['value']}°C | Saved ID: {data['id']}")
            else:
                print(f"⚠️ Failed with status code: {response.status}")
    except Exception as e:
        print(f"❌ Connection error: {e}")

async def main():
    """Loops forever, sending data every 2 seconds."""
    print("🚀 Sensor-01 simulator started. Press Ctrl+C to stop.")
    async with aiohttp.ClientSession() as session:
        while True:
            await send_metric(session)
            await asyncio.sleep(2)  # Wait 2 seconds before sending next reading

if __name__ == "__main__":
    asyncio.run(main())