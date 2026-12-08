from machine import UART, Pin
from time import sleep
uart = UART(0, baudrate=9600, tx=Pin(0), rx=Pin(1))

while True:
  uart.write("Hello, world!\n")
  time.sleep(1000)
