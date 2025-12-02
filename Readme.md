# 🚚 TruckTracker — IoT GPS Tracker com ESP32, MQTT e Dashboard Local

O **TruckTracker** é um projeto de rastreamento GPS usando:

- **ESP32 + módulo GPS (TinyGPS++)**
- **MQTT (Mosquitto) para telemetria**
- **Python** como backend para ingestão dos dados
- **Dashboard local (HTML + Leaflet)** para visualizar a posição em mapa

O objetivo do projeto é oferecer um rastreador IoT simples, leve e funcionando localmente, capaz de exibir localização, velocidade, altitude, número de satélites, HDOP e direção, com atualização automática.

---

## 📡 Como funciona o sistema

### 1. **ESP32 lê GPS e publica via MQTT**

O dispositivo coleta:

- latitude / longitude  
- altitude  
- velocidade  
- heading (bússola)  
- sats (satélites conectados)  
- hdop (qualidade do sinal)  
- timestamp  
- contador incremental (seq)

E envia tudo como JSON para o broker MQTT no tópico configurado (ex: `tracker/gps`).

---

## 2. **Python recebe telemetria via MQTT**

O backend contém:

- Um **MQTTController** que se conecta ao broker  
- Um callback que processa cada payload recebido  
- Armazenamento em memória das últimas posições (sem persistência)  

Toda a lógica de recepção está em:

```
mqtt/controller.py
```

---

## 3. **Servidor HTTP local expõe `/last` e `/history`**

O arquivo `app.py` inicia:

- A conexão MQTT  
- Um mini-servidor FastAPI rodando em `http://127.0.0.1:8000`  

Endpoints disponíveis:

| Rota       | Descrição |
|------------|-----------|
| `/last`    | Última telemetria recebida do ESP32 |
| `/history` | Lista de telemetrias recebidas desde o início da execução |

Esses endpoints são consumidos pelo dashboard.

---

## 4. **Dashboard local exibe o mapa**

O arquivo `dashboard.html` usa **LeafletJS** para:

- Renderizar o mapa  
- Exibir um marcador em tempo real  
- Traçar o caminho percorrido  
- Mostrar velocidade, HDOP, satélites, altitude e timestamp  

Atualização automática: **a cada 2 minutos**.

---

## 🗂 Estrutura do projeto

```
trucktracker/
│
├── app.py                 # Entry point do backend (MQTT + API)
├── .env                   # Variáveis de ambiente
├── requirements.txt       # Dependências Python
│
├── mqtt/
│   ├── controller.py      # Classe responsável pela comunicação MQTT
│   └── __init__.py
│
├── utils/
│   ├── config.py          # Carrega as variáveis do .env
│   └── __init__.py
│
├── logger/                # (atualmente vazio)
│
└── dashboard.html         # Dashboard local para visualização no mapa
```

---

## ⚙️ Configuração do `.env`

Crie um arquivo `.env` na raiz com:

```
MQTT_HOST=127.0.0.1
MQTT_PORT=1883
MQTT_USER=seu_usuario
MQTT_PASS=sua_senha
MQTT_TOPIC=tracker/gps
```

---

## 📦 Instalação

### 1. Crie o ambiente virtual

```
python -m venv venv
source venv/bin/activate   # Linux
venv\Scripts\activate      # Windows
```

### 2. Instale as dependências

```
pip install -r requirements.txt
```

---

## ▶️ Execução

Inicie o servidor MQTT + API:

```
python app.py
```

Você deve ver:

```
[MQTT] Conectado ao broker com status 0
[MQTT] Assinado tópico: tracker/gps
INFO:     Uvicorn running on http://127.0.0.1:8000
```

---

## 🌐 Visualização no dashboard

Após iniciar o backend:

1. Abra o arquivo `dashboard.html` no navegador:

   - clique duplo no arquivo  
   **ou**
   - arraste para o Chrome  
   **ou**
   - `CTRL + O` → selecione o arquivo  

2. O mapa carregará e atualizará automaticamente.

---

## 🔌 Endpoints úteis

### Última posição

```
GET http://127.0.0.1:8000/last
```

### Histórico da sessão

```
GET http://127.0.0.1:8000/history
```

---

## 🚀 Tecnologias utilizadas

- ESP32 (firmware em C++)  
- TinyGPS++ (parser NMEA)  
- MQTT (Mosquitto)  
- Python 3.11  
- FastAPI  
- Paho-MQTT  
- LeafletJS (frontend do mapa)  
- HTML / JavaScript puro  

---

## 📍 Próximos passos

- Persistência com SQLite ou MongoDB  
- Dashboard realtime usando WebSocket  
- Versão cloud (Oracle Free Tier)
- Múltiplos veículos no mesmo mapa  
- Autenticação na API  

---

## 👨‍💻 Autor

Projeto desenvolvido por **Pedro Bressan** como parte de estudos de IoT, redes e rastreamento GPS.
