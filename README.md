# Smart Device Dev

A web-based IDE for Arduino and embedded device development. Provides device discovery, a code editor, compilation & upload, serial monitoring, and I2C scanning — all through a browser interface.

## Features

- **Device Discovery** — Detects known Arduino and Raspberry Pi Pico boards by USB VID/PID; identifies USB-serial adapters generically
- **Code Editor** — Browser-based C/C++ editor with Arduino syntax highlighting and dark theme
- **Compile & Upload** — Compile and upload Arduino, ESP32, and ESP8266 sketches via `arduino-cli`
- **Serial Monitor** — Real-time serial terminal via WebSocket with configurable baud rate
- **I2C/GPIO Scanner** — Scan I2C buses and identify connected chips/sensors by address
- **ESP8266 Examples** — Built-in blink, Wi-Fi scan, and I2C scan sketches

## Tech Stack

| Layer     | Technology                          |
|-----------|-------------------------------------|
| Backend   | Python 3, FastAPI, Uvicorn          |
| Frontend  | Vue 3, Vite, CodeMirror 6           |
| Comms     | REST API, WebSockets                |
| Tools     | arduino-cli, pyserial, i2c-tools    |

## Prerequisites

- **Python 3** with `pip`
- **Node.js** (any recent version)
- **arduino-cli** (optional, for compile/upload)
- **i2c-tools** (optional, Linux only, for I2C scanning)

### ESP8266 setup

Install the ESP8266 Arduino core once before compiling or uploading ESP8266 sketches:

```bash
arduino-cli config add board_manager.additional_urls https://arduino.esp8266.com/stable/package_esp8266com_index.json
arduino-cli core update-index
arduino-cli core install esp8266:esp8266
```

In the editor, select the board matching the hardware: **ESP8266 NodeMCU 1.0**
(`esp8266:esp8266:nodemcuv2`), **LOLIN (WEMOS) D1 mini**
(`esp8266:esp8266:d1_mini`), or **ESP8266 Generic Module**
(`esp8266:esp8266:generic`). Select the serial port separately to upload.

USB-to-serial chips such as CH340 and CP210x are used by many different boards,
so their USB IDs alone cannot reliably identify an ESP8266 model. If the device
is shown as a generic USB serial device, choose its board model manually.

ESP8266 GPIO is 3.3 V and is not 5 V tolerant. The included I2C scan sketch
assumes a NodeMCU/D1 mini pinout (SDA = D2/GPIO4, SCL = D1/GPIO5); check your
board's pinout and sensor voltage before wiring. The GPIO Scanner tab scans
the host computer's Linux I2C bus, not the ESP8266; use the example sketch and
Serial Monitor to scan an I2C bus connected to the board.

## Quick Start

```bash
./start.sh
```

This launches both the backend (port 8720) and frontend dev server (port 5173). Press `Ctrl+C` to stop.

## Manual Setup

### Backend

```bash
cd backend
pip install -r requirements.txt
python3 main.py
```

Runs on `http://localhost:8720`.

### Frontend

```bash
cd frontend
npm install
npm run dev        # dev server on :5173
npm run build      # production build to dist/
npm run preview    # preview production build
```

## Architecture

```
start.sh                          # One-command launcher
backend/
  main.py                         # FastAPI app (REST + WebSocket endpoints)
  board_detector.py               # USB VID/PID board detection
  serial_manager.py               # Serial connection management
  i2c_scanner.py                  # I2C bus scanning
  requirements.txt
frontend/
  src/
    App.vue                       # Root layout, tabs, keyboard shortcuts
    api/index.js                  # HTTP + WebSocket client helpers
    components/
      BoardDetector.vue           # Device discovery sidebar
      CodeEditor.vue              # CodeMirror editor + compile/upload
      SerialMonitor.vue           # WebSocket serial terminal
      GpioScanner.vue             # I2C bus scanner UI
  vite.config.js                  # Proxies /api and /ws to backend
examples/                         # Bundled Arduino example sketches
```

The Vite dev server proxies `/api` and `/ws` requests to the Python backend at `localhost:8720`. CORS allows all origins for development convenience.

## License

MIT
