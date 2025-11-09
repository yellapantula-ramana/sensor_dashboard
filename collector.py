import random
import time

def get_sensor_data():
    """Simulate temperature and humidity sensor readings."""
    temp = round(random.uniform(20.0, 35.0), 2)      # °C
    hum = round(random.uniform(30.0, 80.0), 2)       # %
    timestamp = time.time()
    return {"temperature": temp, "humidity": hum, "timestamp": timestamp}

if __name__ == "__main__":
    while True:
        print(get_sensor_data())
        time.sleep(2)
