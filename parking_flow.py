import random
import time
import json
from orion_client import get_all_spots, update_spot_attributes, publish_ultrasonic

def find_free_unreserved_spot():
    spots = get_all_spots()
    candidates = [s for s in spots if s.get("s") == "free" and not s.get("r")]
    return random.choice(candidates) if candidates else None

def simulate_car_entry():
    spot = find_free_unreserved_spot()
    if not spot:
        print("🚫 No available spot. Gate remains closed.")
        return None

    spot_id = spot["id"]
    level = spot.get("l")
    sn = spot.get("sn")

    print(f"🚗 Car entering: assigning {spot_id}")

    update_spot_attributes(spot_id, {
        "i": "occupied",
        "m": "occupied",
        "c": "vehicle_detected",
        "s": "occupied"
    })

    if sn > 1:
        publish_ultrasonic(level, sn - 1, sn, random.randint(30, 80), "clear")
    if sn < 20:
        publish_ultrasonic(level, sn, sn + 1, random.randint(30, 80), "clear")

    print(f"✅ {spot_id} marked as occupied.")
    return spot_id

def simulate_car_exit(spot_id):
    print(f"🚙 Car exiting: clearing {spot_id}")
    update_spot_attributes(spot_id, {
        "i": "free",
        "m": "free",
        "c": "empty",
        "s": "free"
    })
    print(f"✅ {spot_id} marked as free.")
