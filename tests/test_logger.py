"""Checks the logger without a Raspberry Pi: the sensor library is replaced by a stub."""
import os
import runpy
import sys
import tempfile
import types
import unittest

SRC = os.path.join(os.path.dirname(os.path.dirname(os.path.abspath(__file__))), "src", "greenhouse_logger.py")


class StopLoop(Exception):
    pass


def run_logger(csv_path, readings):
    stub = types.ModuleType("Adafruit_DHT")
    stub.DHT22 = 22
    stub.read_retry = lambda sensor, pin: readings
    saved = sys.modules.get("Adafruit_DHT")
    sys.modules["Adafruit_DHT"] = stub
    real_sleep = __import__("time").sleep

    def stop(_seconds):
        raise StopLoop

    __import__("time").sleep = stop
    os.environ["GREENHOUSE_CSV"] = csv_path
    try:
        runpy.run_path(SRC, run_name="__main__")
    except StopLoop:
        pass
    finally:
        __import__("time").sleep = real_sleep
        if saved is None:
            sys.modules.pop("Adafruit_DHT", None)
        else:
            sys.modules["Adafruit_DHT"] = saved


class LoggerTest(unittest.TestCase):
    def test_writes_header_and_reading_to_configured_path(self):
        with tempfile.TemporaryDirectory() as d:
            path = os.path.join(d, "humidity.csv")
            run_logger(path, (55.0, 24.5))
            with open(path, newline="") as f:
                lines = f.read().splitlines()
            self.assertEqual(lines[0], "Date,Time,Temperature,Humidity")
            self.assertTrue(lines[1].endswith(",24.5*C,55.0%"), lines[1])

    def test_failed_reading_writes_no_row(self):
        with tempfile.TemporaryDirectory() as d:
            path = os.path.join(d, "humidity.csv")
            run_logger(path, (None, None))
            with open(path, newline="") as f:
                lines = f.read().splitlines()
            self.assertEqual(len(lines), 1)


if __name__ == "__main__":
    unittest.main()
