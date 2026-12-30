# Greenhouse Hydroponics Logger (Raspberry Pi)

![Platform](https://img.shields.io/badge/Platform-Raspberry%20Pi-A22846?logo=raspberrypi&logoColor=white)
![Python](https://img.shields.io/badge/Python-3-3776AB?logo=python&logoColor=white)
![Sensors](https://img.shields.io/badge/Sensors-DHT22%20%7C%20DS18B20%20%7C%20pH%20%7C%20EC-2e7d32)

A Raspberry Pi script for monitoring a small hydroponic greenhouse. It reads air temperature and humidity (DHT22), water temperature (DS18B20), and the pH and EC of the nutrient solution, then appends timestamped readings to CSV files so trends can be checked later. Built after the aquarium project, reusing the same water-quality sensing approach for plants.

Built in May 2021.

<p align="center">
  <img src="images/greenhouse-diagram.png" width="760" alt="Hydroponic greenhouse system diagram">
</p>

## Status and comparison

- **Status:** Working Raspberry Pi CSV data-logging prototype; not deployed as a public web service.
- **Collaboration:** Collaboration is invited — open an issue or pull request, or reach out via my [GitHub profile](https://github.com/Oliul-Taj).
- **Comparison:** Compared to full-stack environmental platforms like [Mycodo](https://github.com/kizniche/Mycodo) or automated gantry systems like [FarmBot](https://github.com/FarmBot/Farmbot-Web-App), this project is a lightweight Python logger (`src/greenhouse_logger.py`) that writes air temperature/humidity, water temperature, pH, and EC directly to local CSV files with minimal setup overhead.

## Sensors
| Sensor | Measurement | Interface / notes |
|---|---|---|
| DHT22 | Air temperature & humidity | GPIO 4 (`Adafruit_DHT`) |
| DS18B20 | Nutrient solution temperature | 1-Wire |
| Analog pH probe | Solution acidity | ADC with two-point calibration constants in code |
| Analog EC probe | Electrical conductivity | ADC with two-point calibration constants in code |

## Running it
```bash
sudo pip3 install Adafruit_DHT
python3 src/greenhouse_logger.py   # writes to /home/pi/*.csv
```

## Repository structure
```text
├── docs/
│   ├── AutoHydro-parts-list.pdf # Parts list with links to sensors, pumps, and relay board
│   └── GreenHouse.drawio        # Wiring and system diagram source
├── images/
│   └── greenhouse-diagram.png   # Rendered system diagram
├── scripts/
│   └── initialize.sh            # Installs pip and Adafruit_DHT on Raspberry Pi
├── src/
│   └── greenhouse_logger.py     # Main CSV logger (DHT22, EC, pH, DS18B20)
├── LICENSE
└── README.md
```
