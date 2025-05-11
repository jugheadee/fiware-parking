import requests
import paho.mqtt.client as mqtt
import json

MQTT_BROKER = "localhost"
MQTT_PORT = 1883
TOPIC_TEMPLATE = "/json/parkingkey/Spot_L{level}_S{spot:02}/attrs"

ORION_URL = "http://localhost:1026/v2/entities"
HEADERS = {
    "Fiware-Service": "openiot",
    "Fiware-ServicePath": "/"
}

# Set up MQTT client
client = mqtt.Client(protocol=mqtt.MQTTv311)
client.connect(MQTT_BROKER, MQTT_PORT, 60)
client.loop_start()

# Get all spots
def get_all_spots():
    try:
        res = requests.get(f"{ORION_URL}?type=ParkingSpot&options=keyValues&limit=100", headers=HEADERS)
        res.raise_for_status()
        return res.json()
    except requests.exceptions.RequestException as e:
        print(f"Error fetching spots: {e}")
        return []

# Publish reset payload
def reset_spot(spot_id):
    try:
        parts = spot_id.split("_")
        level = int(parts[1][1:])  # 'Lx' → x
        spot = int(parts[2][1:])   # 'Sy' → y
    except (IndexError, ValueError):
        print(f"Invalid spot_id format: {spot_id}")
        return

    topic = TOPIC_TEMPLATE.format(level=level, spot=spot)
    payload = {
        "s": "free",
        "r": False
    }

    client.publish(topic, json.dumps(payload))
    print(f"✅ Reset {spot_id} → {payload}")

def main():
    spots = get_all_spots()
    print(f"Found {len(spots)} spots to reset.")

    for spot in spots:
        reset_spot(spot["id"])

    print("✅ All spots reset.")

if __name__ == "__main__":
    main()
