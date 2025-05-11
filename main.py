from fastapi import FastAPI, HTTPException
from fastapi.middleware.cors import CORSMiddleware
import asyncio
from orion_client import get_all_spots, update_spot_attribute, get_spot
from car_models import get_car_size
from parking_flow import simulate_car_entry, simulate_car_exit

app = FastAPI()

# 👇 Autorise les requêtes depuis localhost:3000 (React)
app.add_middleware(
    CORSMiddleware,
    allow_origins=["http://localhost:3000"],
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)


@app.get("/spots")
def list_spots():
    spots = get_all_spots()
    print("🛠️ Spots reçus depuis Orion :", spots)  # <- ligne ajoutée pour debug

    sorted_spots = sorted(
        spots,
        key=lambda x: (x.get("l", 0), x.get("sn", 0))  # sort by level, then spotNumber
    )

    return [
        {
            "id": spot["id"],
            "level": spot["l"],
            "spotNumber": spot["sn"],
            "status": spot["s"],
            "reserved": spot["r"],
            "size": "regular"
        }
        for spot in sorted_spots
    ]

@app.post("/reserve")
async def reserve_spot(request: dict):
    car_model = request.get("car_model")
    if not car_model:
        raise HTTPException(status_code=400, detail="car_model required")

    car_size = get_car_size(car_model)
    spots = get_all_spots()

    # Sort by level, then spotNumber
    sorted_spots = sorted(
        spots,
        key=lambda x: (x.get("l", 0), x.get("sn", 0))
    )

    for spot in sorted_spots:
        print(f"🔍 Checking {spot['id']}: status={spot.get('s')} reserved={spot.get('r')}")
        if spot.get("s") == "free" and (spot.get("r") in [False, "false", None]):
            update_spot_attribute(spot["id"], "r", True)

            MAX_RETRIES = 3
            WAIT_TIME = 0.5

            for attempt in range(1, MAX_RETRIES + 1):
                await asyncio.sleep(WAIT_TIME)
                updated_spot = get_spot(spot["id"])
                reserved = updated_spot.get("reserved")
                print(f"🔄 Retry {attempt}: {spot['id']} reserved={reserved}")

                if reserved in [True, "true"]:
                    print(f"✅ {spot['id']} reserved after {attempt} retries.")
                    return {"success": True, "spot": spot["id"]}

            return {"success": False, "message": "Reservation not confirmed."}

    return {"success": True, "cleared_spot": spot_id}
