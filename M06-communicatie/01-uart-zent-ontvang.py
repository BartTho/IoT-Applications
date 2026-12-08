from machine import UART, Pin
from time import sleep

uart = UART(0, baudrate=9600, tx=Pin(0), rx=Pin(1))

uart.write("Hello, world!\n")
sleep(0.1)

if uart.any():
    data = uart.read()
    print(data)
