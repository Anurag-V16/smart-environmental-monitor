import time
from sensors.dht_sensor import read_dht
from sensors.ultrasonic import read_distance
from sensors.sound_sensor import read_sound
from sensors.rain_sensor import read_rain
from data_logger import log_data

print("Starting Smart Environment Monitoring System...")

while True:
    temp, hum = read_dht()
    dist = read_distance()
    sound = read_sound()
    rain = read_rain()

    data = {
        "temperature": temp,
        "humidity": hum,
        "distance": dist,
        "soundLevel": sound,
        "rainDetected": rain
    }

    print(data)
    log_data(data)

    time.sleep(2)
