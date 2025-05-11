import paho.mqtt.client as mqtt
import time
import random
import json

# MQTT Configuration
MQTT_BROKER = "localhost"
MQTT_PORT = 1883
PARKING_TOPIC_TEMPLATE = "/json/parkingkey/Spot_L{level}_S{spot:02}/attrs"
ULTRASONIC_TOPIC_TEMPLATE = "/json/ultrasonic123/US_L{level}_S{spot1:02}_S{spot2:02}/attrs"

# Initialize MQTT client
client = mqtt.Client(protocol=mqtt.MQTTv311)
client.connect(MQTT_BROKER, MQTT_PORT, 60)
client.loop_start()  # Handle MQTT network loop in background

# Generate fake parking spot data
def generate_parking_data(level, spot):
    return {
        "i": random.choice(["occupied", "free"]),
        "m": random.choice(["occupied", "free"]),
        "c": random.choice(["vehicle_detected", "empty"]),
        "s": random.choice(["occupied", "free"]),
        "l": level,
        "r": random.choice([True, False]),
        "sn": spot,
        "ls": f"US_L{level}S{spot - 1:02}{spot:02}" if spot > 1 else "",
        "rs": f"US_L{level}S{spot:02}{spot + 1:02}" if spot < 20 else ""
    }

# Generate fake ultrasonic sensor data
def generate_ultrasonic_data():
    return {
        "d": random.randint(20, 150),  # distance in cm
        "s": random.choice(["clear", "blocked"])
    }

# Simulate data publishing
def simulate():
    while True:
        for level in range(1, 5):  # 4 levels
            for spot in range(1, 21):  # 20 spots per level
                # Publish parking spot data
                topic = PARKING_TOPIC_TEMPLATE.format(level=level, spot=spot)
                payload = generate_parking_data(level, spot)
                client.publish(topic, json.dumps(payload))
                print(f"🚗 Parking: {topic} => {payload}")
                time.sleep(0.01)  # Prevent broker flooding

                # Publish ultrasonic sensor data (between spots)
                if spot < 20:
                    us_topic = ULTRASONIC_TOPIC_TEMPLATE.format(level=level, spot1=spot, spot2=spot + 1)
                    us_payload = generate_ultrasonic_data()
                    client.publish(us_topic, json.dumps(us_payload))
                    print(f"📡 Ultrasonic: {us_topic} => {us_payload}")
                    time.sleep(0.01)

        print("✅ Completed one full publish cycle.\n")
        time.sleep(10)

# Entry point
if __name__ == "__main__":
    simulate()
