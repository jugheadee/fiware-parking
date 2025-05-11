import paho.mqtt.client as mqtt
import requests
import json

MQTT_BROKER = "localhost"
MQTT_PORT = 1883
TOPIC_TEMPLATE = "/json/parkingkey/Spot_L{level}_S{spot:02}/attrs"
ULTRASONIC_TOPIC_TEMPLATE = "/json/ultrasonic123/US_L{level}_S{spot1:02}_S{spot2:02}/attrs"


ORION_URL = "http://localhost:1026/v2/entities"
HEADERS = {
    "Fiware-Service": "openiot",
    "Fiware-ServicePath": "/"
}

client = mqtt.Client(protocol=mqtt.MQTTv311)
client.connect(MQTT_BROKER, MQTT_PORT, 60)
client.loop_start()

def get_all_spots():
    try:
        res = requests.get(f"{ORION_URL}?type=ParkingSpot&options=keyValues&limit=100", headers=HEADERS)
        res.raise_for_status()
        return res.json()
    except requests.exceptions.RequestException as e:
        print(f"Error getting all spots: {e}")
        return []

def get_spot(spot_id):
    try:
        res = requests.get(f"{ORION_URL}/{spot_id}?options=keyValues", headers=HEADERS)
        res.raise_for_status()
        spot_data = res.json()
        return {
            "id": spot_data["id"],
            "level": spot_data.get("l"),
            "spotNumber": spot_data.get("sn"),
            "status": spot_data.get("s"),
            "reserved": spot_data.get("r"),
            "size": "regular"
        }
    except requests.exceptions.RequestException as e:
        print(f"Error getting spot {spot_id}: {e}")
        return {}

def update_spot_attribute(spot_id, attribute, value):
    try:
        parts = spot_id.split("_")
        level = int(parts[1][1:])  # 'Lx' → x
        spot = int(parts[2][1:])   # 'Sy' → y
    except (IndexError, ValueError):
        print(f"Invalid spot_id format: {spot_id}")
        return

    topic = TOPIC_TEMPLATE.format(level=level, spot=spot)
    payload = {attribute: value}

    client.publish(topic, json.dumps(payload))
    print(f"📡 MQTT published: {topic} => {payload}")
    
    
    
def update_spot_attributes(spot_id, attributes):
    try:
        parts = spot_id.split("_")
        level = int(parts[1][1:])
        spot = int(parts[2][1:])
    except (IndexError, ValueError):
        print(f"Invalid spot_id format: {spot_id}")
        return

    topic = TOPIC_TEMPLATE.format(level=level, spot=spot)
    client.publish(topic, json.dumps(attributes))
    print(f"📡 MQTT multi-attribute publish: {topic} => {attributes}")



def publish_ultrasonic(level, spot1, spot2, distance, status):
    topic = ULTRASONIC_TOPIC_TEMPLATE.format(level=level, spot1=spot1, spot2=spot2)
    payload = {
        "d": distance,
        "s": status
    }
    client.publish(topic, json.dumps(payload))
    print(f"📡 MQTT ultrasonic: {topic} => {payload}")