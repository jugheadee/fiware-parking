import requests
import json

BASE_URL = "http://localhost:4041/iot/devices"
HEADERS = {
    "Content-Type": "application/json",
    "Fiware-Service": "openiot",
    "Fiware-ServicePath": "/"
}

def generate_ultrasonic_devices():
    devices = []
    for level in range(1, 5):  # Levels 1-4
        for spot in range(1, 20):  # Spot 1 to 19 (20 has no right neighbor)
            device_id = f"US_L{level}_S{str(spot).zfill(2)}_S{str(spot+1).zfill(2)}"
            entity_name = f"UltrasonicSensor:{device_id}"

            devices.append({
                "device_id": device_id,
                "entity_name": entity_name,
                "entity_type": "UltrasonicSensor",
                "protocol": "IoTA-JSON",
                "transport": "MQTT",
                "attributes": [
                    {"object_id": "d", "name": "distance", "type": "Number"},
                    {"object_id": "s", "name": "status", "type": "Text"}
                ],
                "timezone": "Europe/Algiers"
            })
    return devices

data = {
    "devices": generate_ultrasonic_devices()
}

response = requests.post(BASE_URL, headers=HEADERS, data=json.dumps(data))
print("Status Code:", response.status_code)
print("Response:", response.text)
