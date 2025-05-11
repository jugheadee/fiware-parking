import time
import random
from parking_flow import simulate_car_entry, simulate_car_exit
from pymongo import MongoClient

# MongoDB setup
mongo_client = MongoClient("mongodb://localhost:27017")
sim_db = mongo_client["simulation"]
log_collection = sim_db["simulation_logs"]

# Track currently parked cars with their spot and entry time
active_cars = []

# Stats
total_entered = 0
total_exited = 0
entry_times = {}

# Config
MIN_PARK_TIME = 15
MAX_PARK_TIME = 60
ARRIVAL_INTERVAL = 5

print("🚦 Starting traffic simulation...")

try:
    while True:
        # Simulate new car arrival
        if random.random() < 0.7:
            spot_id = simulate_car_entry()
            if spot_id:
                stay_duration = random.randint(MIN_PARK_TIME, MAX_PARK_TIME)
                leave_at = time.time() + stay_duration
                active_cars.append({"spot_id": spot_id, "leave_at": leave_at})
                entry_times[spot_id] = time.time()
                total_entered += 1

                log_collection.insert_one({
                    "event": "entry",
                    "spot_id": spot_id,
                    "timestamp": time.time(),
                    "stay_duration_estimate": stay_duration
                })

        # Simulate car departures
        now = time.time()
        still_active = []
        for car in active_cars:
            if now >= car["leave_at"]:
                simulate_car_exit(car["spot_id"])
                total_exited += 1
                log_collection.insert_one({
                    "event": "exit",
                    "spot_id": car["spot_id"],
                    "timestamp": now
                })
            else:
                still_active.append(car)

        active_cars = still_active

        # Print current stats
        occupied = len(active_cars)
        avg_stay = 0.0
        if total_exited > 0:
            durations = [car["leave_at"] - entry_times[car["spot_id"]] for car in active_cars if car["spot_id"] in entry_times]
            avg_stay = sum(durations) / len(durations) if durations else 0.0

        print(f"📊 Stats — Entered: {total_entered} | Exited: {total_exited} | Occupied: {occupied} | Avg Stay: {avg_stay:.1f}s")

        time.sleep(ARRIVAL_INTERVAL)

except KeyboardInterrupt:
    print("\n🛑 Simulation stopped manually.")