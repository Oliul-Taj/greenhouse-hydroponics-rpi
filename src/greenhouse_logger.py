import os
import time
import Adafruit_DHT

DHT_SENSOR = Adafruit_DHT.DHT22
DHT_PIN = 4

# Output file. Defaults to /home/pi/humidity.csv; set GREENHOUSE_CSV to use another path.
CSV_PATH = os.environ.get('GREENHOUSE_CSV', '/home/pi/humidity.csv')

try:
    f = open(CSV_PATH, 'a+')
    if os.stat(CSV_PATH).st_size == 0:
            f.write('Date,Time,Temperature,Humidity\r\n')
except OSError:
    pass

while True:
    humidity, temperature = Adafruit_DHT.read_retry(DHT_SENSOR, DHT_PIN)

    if humidity is not None and temperature is not None:
        f.write('{0},{1},{2:0.1f}*C,{3:0.1f}%\r\n'.format(time.strftime('%m/%d/%y'), time.strftime('%H:%M'), temperature, humidity))
    else:
        print("Failed to retrieve data from humidity sensor")

    time.sleep(30)
    #/////////////////////////////////////////////////////////
    #EC_Py
    import time
    import sys
    _kvalue = 10.0
    _kvalueLow =10.0
    _KvalueHigh =10.0
    _cmdReceivedBufferIndex = 0
    _voltage =0.0