import RPi.GPIO as GPIO

RAIN_PIN = 6
GPIO.setmode(GPIO.BCM)
GPIO.setup(RAIN_PIN, GPIO.IN)

def read_rain():
    return not GPIO.input(RAIN_PIN)   # True = rain detected
