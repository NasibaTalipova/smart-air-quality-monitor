# Smart Air Quality Monitor
An independent offline IoT portfolio prototype reading synthetic temperature, relative humidity and CO2 sensor measurements from CSV. It checks input validity and displays demonstration warnings as JSON.

## Run
Python 3.10+, no external dependencies.
```bash
python monitor.py sample.csv
python -m unittest -v
```
Tests cover nominal readings, thresholds and invalid measurements. All sample records are synthetic; no ESP32 or physical sensors are connected. The warnings are illustrative application rules, not medical or occupational safety guidance. Future work: authorized ESP32 firmware, BLE/MQTT transport, calibration, live dashboard and mobile integration.
