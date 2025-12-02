from utils.config import load_config
from mqtt.controller import MQTTController
from fastapi import FastAPI
from fastapi.middleware.cors import CORSMiddleware
import uvicorn
import threading
# Estado global do tracker
LAST = None
HISTORY = []

api = FastAPI()

api.add_middleware(
    CORSMiddleware,
    allow_origins=["*"],
    allow_methods=["*"],
    allow_headers=["*"],
)

@api.get("/last")
def get_last():
    return LAST

@api.get("/history")
def get_history():
    return HISTORY

def handle_message(topic, payload):
    global LAST, HISTORY

    print(f"[APP] Processando mensagem do tópico {topic}")
    print(f"[APP] Payload recebido: {payload}")

    LAST = payload
    HISTORY.append(payload)



import threading

def main():
    config = load_config()

    # ---------- THREAD DA API -------------
    def start_api():
        uvicorn.run(api, host="127.0.0.1", port=8000)

    threading.Thread(target=start_api, daemon=True).start()

    # ---------- MQTT ----------------------
    mqtt_controller = MQTTController(
        host=config["MQTT_HOST"],
        port=config["MQTT_PORT"],
        user=config["MQTT_USER"],
        password=config["MQTT_PASS"],
        topic=config["MQTT_TOPIC"],
        on_message_callback=handle_message
    )

    mqtt_controller.start()


if __name__ == "__main__":
    main()