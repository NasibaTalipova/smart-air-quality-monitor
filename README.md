# Smart Air Quality Monitor
An independent offline IoT portfolio prototype reading synthetic temperature, relative humidity and CO2 sensor measurements from CSV. It checks input validity and displays demonstration warnings as JSON.

## Run
Python 3.10+, no external dependencies.
```bash
python monitor.py sample.csv
python -m unittest -v
```
Tests cover nominal readings, thresholds and invalid measurements. All sample records are synthetic; no ESP32 or physical sensors are connected. The warnings are illustrative application rules, not medical or occupational safety guidance. Future work: authorized ESP32 firmware, BLE/MQTT transport, calibration, live dashboard and mobile integration.

## Interactive browser demo

**[Open live demo](https://nasibatalipova.github.io/smart-air-quality-monitor/)**

Open the standalone `index.html` directly in a web browser, or run `python -m http.server 8000` in the repository and visit http://localhost:8000. No package installation is needed for this browser demo. It is separate from the Python implementation and uses fictional inputs.

Enter simulated readings and review recent CO₂ measurements and threshold warnings. No sensors are connected.

Run the browser-logic checks with Node.js 18+:

```bash
node standalone.test.cjs
```
