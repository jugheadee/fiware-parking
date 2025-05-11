import requests
import json

BASE_URL = "http://localhost:4041/iot/devices"
HEADERS = {
    "Content-Type": "application/json",
    "Fiware-Service": "openiot",
    "Fiware-ServicePath": "/"
}

# Attributes for Parking Spots
PARKING_ATTRIBUTES = [
    {"object_id": "i", "name": "infrared", "type": "Text"},
    {"object_id": "m", "name": "magnetometer", "type": "Text"},
    {"object_id": "c", "name": "camera", "type": "Text"},
    {"object_id": "s", "name": "status", "type": "Text"},
    {"object_id": "l", "name": "level", "type": "Integer"},
    {"object_id": "r", "name": "reserved", "type": "Boolean"},
    {"object_id": "sn", "name": "spotNumber", "type": "Integer"},
    {"object_id": "ls", "name": "leftSensor", "type": "Text"},
    {"object_id": "rs", "name": "rightSensor", "type": "Text"}
]

def generate_parking_devices():
    devices = []
    for level in range(1, 5):  # Levels 1-4
        for spot in range(1, 21):  # Spots 1-20
            device_id = f"Spot_L{level}_S{str(spot).zfill(2)}"
            entity_name = f"ParkingSpot:{device_id}"

            static_attributes = [
                {"name": "level", "type": "Integer", "value": level},
                {"name": "spotNumber", "type": "Integer", "value": spot},
                {"name": "reserved", "type": "Boolean", "value": False},
                {"name": "leftSensor", "type": "Text", "value": None},
                {"name": "rightSensor", "type": "Text", "value": None}
            ]

            # Set references to ultrasonic sensors
            if spot > 1:
                static_attributes[3]["value"] = f"UltrasonicSensor:US_L{level}_S{str(spot-1).zfill(2)}_S{str(spot).zfill(2)}"
            if spot < 20:
                static_attributes[4]["value"] = f"UltrasonicSensor:US_L{level}_S{str(spot).zfill(2)}_S{str(spot+1).zfill(2)}"

            devices.append({
                "device_id": device_id,
                "entity_name": entity_name,
                "entity_type": "ParkingSpot",
                "protocol": "IoTA-JSON",
                "transport": "MQTT",
                "attributes": PARKING_ATTRIBUTES,
                "static_attributes": static_attributes,
                "timezone": "Europe/Algiers"
            })
    return devices

# --- Send registration ---
data = {
    "devices": generate_parking_devices()
}

response = requests.post(BASE_URL, headers=HEADERS, data=json.dumps(data))
print("Status Code:", response.status_code)
print("Response:", response.text)
