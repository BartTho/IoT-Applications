from machine import UART, Pin

uart = UART(0, baudrate=9600, tx=Pin(0), rx=Pin(1))

if uart.any():
    data = uart.read()
    print(data)
