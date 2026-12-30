# Greenhouse Hydroponics Logger (Raspberry Pi)

![Platform](https://img.shields.io/badge/Platform-Raspberry%20Pi-A22846?logo=raspberrypi&logoColor=white)
![Python](https://img.shields.io/badge/Python-3-3776AB?logo=python&logoColor=white)
![Sensors](https://img.shields.io/badge/Sensors-DHT22%20%7C%20DS18B20%20%7C%20pH%20%7C%20EC-2e7d32)

A Raspberry Pi script for monitoring a small hydroponic greenhouse. The design covers air temperature and humidity (DHT22), water temperature (DS18B20), and the pH and EC of the nutrient solution. The script in this repository is a partial example: it logs only the DHT22 air temperature and humidity to a CSV file. The EC section at the end of the script only sets a few variables and does not read a sensor, and there is no code for the DS18B20 or the pH probe. Built after the aquarium project, reusing the same water-quality sensing approach for plants.

Built in May 2021.

<p align="center">
  <img src="images/greenhouse-diagram.png" width="760" alt="Hydroponic greenhouse system diagram">
</p>

## Status and comparison

- **Status:** Working Raspberry Pi CSV data-logging prototype; not deployed as a public web service.
- **Collaboration:** Collaboration is invited — open an issue or pull request, or reach out via my [GitHub profile](https://github.com/Oliul-Taj).
- **Comparison:** Compared to full-stack environmental platforms like [Mycodo](https://github.com/kizniche/Mycodo) or automated gantry systems like [FarmBot](https://github.com/FarmBot/Farmbot-Web-App), this project is a lightweight Python logger (`src/greenhouse_logger.py`). As committed, it writes air temperature and humidity to a local CSV file; water temperature, pH and EC logging are not implemented in the script.

## Sensors
| Sensor | Measurement | Interface / notes |
|---|---|---|
| DHT22 | Air temperature & humidity | GPIO 4 (`Adafruit_DHT`) |
| DS18B20 | Nutrient solution temperature | 1-Wire |
| Analog pH probe | Solution acidity | ADC with two-point calibration constants in code |
| Analog EC probe | Electrical conductivity | ADC with two-point calibration constants in code |

## Running it
```bash
python3 -m venv .venv
.venv/bin/pip install -r requirements.txt
.venv/bin/python src/greenhouse_logger.py          # appends to /home/pi/humidity.csv
GREENHOUSE_CSV=./humidity.csv .venv/bin/python src/greenhouse_logger.py   # or choose the output file
```

`scripts/initialize.sh` installs pip and `Adafruit_DHT` system-wide on a Raspberry Pi instead. Stop the logger with Ctrl+C.

## Tests

```bash
python3 -m unittest discover -s tests -v
```

The tests replace `Adafruit_DHT` with a stub, so they run on any computer.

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
│   └── greenhouse_logger.py     # CSV logger for DHT22 air temperature and humidity
├── tests/
│   └── test_logger.py           # Logger tests with a stubbed sensor
├── requirements.txt             # Python dependency
├── LICENSE
└── README.md
```
