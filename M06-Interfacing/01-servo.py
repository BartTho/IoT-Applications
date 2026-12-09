from machine import Pin,PWM,ADC
from time import sleep

servo = PWM(Pin(16))    # De servomotor pin
potentiometer = ADC(28) # De potentiometer pin
servo.freq(50)          # Frequentie instelling

# PWM min en max waarde
in_min = 0
in_max = 65535
# Servomotor min en max graden
out_min = 1000
out_max = 9000

while True:
    #Lees de potmeter waardes
    value = potentiometer.read_u16()
    #Zet de PWM waardes van 0 tot 180
    Servo = (value - in_min) * (out_max - out_min) / (in_max - in_min) + out_min
    #Laat de servomotor draaien
    servo.duty_u16(int(Servo))