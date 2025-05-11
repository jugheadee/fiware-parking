import requests
import json

BASE_URL = "http://localhost:4041/iot/services"
HEADERS = {
    "Content-Type": "application/json",
    "Fiware-Service": "openiot",
    "Fiware-ServicePath": "/"
}

data = {
    "services": [
        {
            "apikey": "ultrasonic123",
            "cbroker": "http://orion:1026",
            "entity_type": "UltrasonicSensor",
            "resource": "/iot/json",
            "type": "IoTA-JSON",
            "service": "openiot",
            "service_path": "/",
            "transport": "MQTT",
            "attributes": [              # ← add this block
                {"object_id": "d", "name": "distance", "type": "Number"},
                {"object_id": "s", "name": "status",   "type": "Text"}
            ]
        }
    ]
}

# (Re)create the service
resp = requests.post(BASE_URL, headers=HEADERS, data=json.dumps(data))
print(resp.status_code, resp.text)
