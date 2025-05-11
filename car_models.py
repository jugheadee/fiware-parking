# backend/car_models.py
CAR_SIZES = {
    "Toyota Corolla": "regular",
    "Smart Fortwo": "small",
    "Ford F-150": "large",
    "Honda Civic": "regular",
    "Mini Cooper": "small",
    "Chevy Suburban": "large"
}

def get_car_size(model):
    return CAR_SIZES.get(model, "regular")  # default to regular if unknown
