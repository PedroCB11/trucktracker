from utils.config import load_config
from mqtt.controller import MQTTController


def handle_message(topic, payload):
    print(f"[APP] Processando mensagem do tópico {topic}")
    print(f"[APP] Payload recebido: {payload}")

    # Aqui você envia para sua API.
    # Exemplo:
    # requests.post("https://minha-api.com/dados", json=payload)

    # Ou salvar em banco
    # db.save_location(payload)


def main():
    config = load_config()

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