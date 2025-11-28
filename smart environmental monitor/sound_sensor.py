import RPi.GPIO as GPIO

SOUND_PIN = 5
GPIO.setmode(GPIO.BCM)
GPIO.setup(SOUND_PIN, GPIO.IN)

def read_sound():
    return GPIO.input(SOUND_PIN)
