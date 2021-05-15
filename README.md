# Greenhouse Hydroponics Logger (Raspberry Pi)

A Raspberry Pi script for keeping an eye on a small hydroponic greenhouse. It reads air temperature and humidity (DHT22), water temperature (DS18B20), and the pH and EC of the nutrient solution, then appends everything to CSV files with the date and time so trends can be checked later. I put it together after the aquarium project, reusing the same water-quality ideas for plants.

Built in May 2021.

![System diagram](images/greenhouse-diagram.png)

## Sensors
- DHT22 for air temperature and humidity (GPIO 4, Adafruit_DHT)
- DS18B20 for solution temperature (1-Wire)
- Analog pH and EC probes through an ADC, with the usual two-point calibration constants in the script

## Files
- `src/greenhouse_logger.py`: the logger. It is a single script that grew in stages (DHT22 first, then EC, pH and DS18B20), so the sections are run one after another rather than as a clean package.
- `docs/GreenHouse.drawio`: wiring and system diagram source.
- `docs/AutoHydro-parts-list.pdf`: parts list with links to the sensors, pumps and relay board.
- `scripts/initialize.sh`: installs pip and the Adafruit_DHT library on the Raspberry Pi.

## Running it
```bash
sudo pip3 install Adafruit_DHT
python3 src/greenhouse_logger.py   # writes to /home/pi/*.csv
```
