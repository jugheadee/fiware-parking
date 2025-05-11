import paho.mqtt.client as mqtt
import json

# MQTT Broker settings
broker = "localhost"
port = 1883
topic = "/us/ultrasonic123/US_L1_S08_S09/attrs"

# Payload
payload = {
    "d": 123.45,
    "s": "free"
}

# Connect and publish
client = mqtt.Client()
client.connect(broker, port, 60)
client.publish(topic, json.dumps(payload))
client.disconnect()

print("Message published successfully!")
