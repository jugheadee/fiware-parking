import requests

ORION_URL = "http://localhost:1026/v2/entities"
IOTA_URL = "http://localhost:4041/iot/devices"
HEADERS = {
    "Fiware-Service": "openiot",
    "Fiware-ServicePath": "/"
}

def delete_all_orion_entities():
    res = requests.get(ORION_URL, headers=HEADERS, params={"options": "keyValues", "limit": 1000})
    entities = res.json()
    print(f"🔍 {len(entities)} entités trouvées dans Orion.")
    for entity in entities:
        eid = entity["id"]
        del_res = requests.delete(f"{ORION_URL}/{eid}", headers=HEADERS)
        print(f"❌ Supprimé {eid} ➤ {del_res.status_code}")

def delete_all_iot_agent_devices():
    res = requests.get(IOTA_URL, headers=HEADERS)
    devices = res.json().get("devices", [])
    print(f"🔍 {len(devices)} devices trouvés dans IoT Agent.")
    for device in devices:
        device_id = device["device_id"]
        del_res = requests.delete(f"{IOTA_URL}/{device_id}", headers=HEADERS)
        print(f"❌ Supprimé device {device_id} ➤ {del_res.status_code}")

if __name__ == "__main__":
    delete_all_orion_entities()
    delete_all_iot_agent_devices()
