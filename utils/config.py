import os
from dotenv import load_dotenv

def load_config():
    load_dotenv()

    return {
        "MQTT_HOST": os.getenv("MQTT_HOST"),
        "MQTT_PORT": int(os.getenv("MQTT_PORT", 1883)),
        "MQTT_USER": os.getenv("MQTT_USER"),
        "MQTT_PASS": os.getenv("MQTT_PASS"),
        "MQTT_TOPIC": os.getenv("MQTT_TOPIC"),
    }
