# scripts/simulate_infrared.py
import paho.mqtt.client as mqtt
import time
import random
import json

MQTT_BROKER = "localhost"
MQTT_PORT = 1883
TOPIC_TEMPLATE = "/json/parkingkey/Spot_L{level}_S{spot:02}/attrs"

client = mqtt.Client(protocol=mqtt.MQTTv311)
client.connect(MQTT_BROKER, MQTT_PORT, 60)
client.loop_start()

def simulate_infrared():
    while True:
        for level in range(1, 5):
            for spot in range(1, 21):
                topic = TOPIC_TEMPLATE.format(level=level, spot=spot)
                payload = {
                    "i": random.choice(["free", "occupied"])
                }
                client.publish(topic, json.dumps(payload))
                print(f"📡 Infrared: {topic} => {payload}")
                time.sleep(0.01)
        time.sleep(5)  # 2-second delay between update cycles

if __name__ == "__main__":
    simulate_infrared()
