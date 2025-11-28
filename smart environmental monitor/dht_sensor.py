import Adafruit_DHT

DHT = Adafruit_DHT.DHT11
PIN = 4

def read_dht():
    humidity, temp = Adafruit_DHT.read(DHT, PIN)
    return temp, humidity
