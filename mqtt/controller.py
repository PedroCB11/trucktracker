import json
import paho.mqtt.client as mqtt


class MQTTController:
    def __init__(self, host, port, user, password, topic, on_message_callback=None):
        self.host = host
        self.port = port
        self.user = user
        self.password = password
        self.topic = topic
        self.on_message_callback = on_message_callback

        self.client = mqtt.Client()
        self.client.username_pw_set(self.user, self.password)

        # Bind de eventos do paho
        self.client.on_connect = self._on_connect
        self.client.on_message = self._on_message

    def _on_connect(self, client, userdata, flags, rc):
        print(f"[MQTT] Conectado ao broker com status {rc}")
        self.client.subscribe(self.topic)
        print(f"[MQTT] Assinado tópico: {self.topic}")

    def _on_message(self, client, userdata, msg):
        try:
            payload = json.loads(msg.payload.decode())
            print(f"[MQTT] Mensagem recebida no tópico {msg.topic}: {payload}")

            if self.on_message_callback:
                self.on_message_callback(msg.topic, payload)

        except Exception as e:
            print("[MQTT] Erro ao processar mensagem:", e)

    def start(self):
        print("[MQTT] Iniciando loop...")
        self.client.connect(self.host, self.port, keepalive=60)
        self.client.loop_forever()
