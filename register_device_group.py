import requests
import json

url = "http://localhost:4041/iot/services"
headers = {
    "Content-Type": "application/json",
    "Fiware-Service": "openiot",
    "Fiware-ServicePath": "/"
}

data = {
    "services": [
        {
            "apikey": "parkingkey",
            "resource": "/iot/json",
            "entity_type": "ParkingSpot",
            "transport": "MQTT",
            "attributes": [
                {"object_id": "ir", "name": "infrared", "type": "Text"},
                {"object_id": "mag", "name": "magnetometer", "type": "Text"},
                {"object_id": "ultra", "name": "ultrasonic", "type": "Number"},
                {"object_id": "cam", "name": "camera", "type": "Text"},
                {"object_id": "lvl", "name": "level", "type": "Integer"},
                {"object_id": "stat", "name": "status", "type": "Text"}
            ]
        }
    ]
}

response = requests.post(url, headers=headers, data=json.dumps(data))
print("Status Code:", response.status_code)
print("Response:", response.text)
