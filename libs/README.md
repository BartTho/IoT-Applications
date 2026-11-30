# Ahoy!
Ahoy there Makers! This repository is for Part 2 of the Code to [Creation MicroPython video series](https://www.kevsrobots.com/blog/from-code-to-creation.html)

There is also a YouTube Video covering how to use this project: <https://www.youtube.com/watch?v=K0X4W09tiEA>

# OLED Sensor (MicroPython)

Reads temperature, pressure, and humidity from a **BME280** and shows the values on an OLED display.

This project includes two display setups:
- **SH1107 128x128** (Adafruit 1.12" OLED) via `main.py`
- **SSD1306 128x64** via `main_ssd1306.py`

## Features

- BME280 sensor reading (temperature, pressure, humidity)
- I2C OLED rendering with simple layout and separators
- Humidity bar graph in SH1107 version
- Custom SH1107 and SSD1306 drivers included in this folder

## Project files

- `main.py` — SH1107 128x128 app (default)
- `main_ssd1306.py` — SSD1306 128x64 app
- `bme280_float.py` — BME280 driver used by both apps
- `bme280.py` — alternate BME280 driver copy
- `sh1107.py` — SH1107 MicroPython display driver
- `ssd1306.py` — SSD1306 MicroPython display driver

## Hardware

- MicroPython-capable board (project comments reference Pimoroni Tiny 2350 / RP2350)
- BME280 sensor module (I2C, address usually `0x76`)
- OLED display:
  - SH1107 128x128 at `0x3D`, or
  - SSD1306 128x64 at `0x3C`
- Jumper wires / Qwiic/STEMMA-QT as appropriate

## Wiring

### Option A: SH1107 (default `main.py`)

Single shared I2C bus:
- SDA: `GP12`
- SCL: `GP13`
- BME280 address: `0x76`
- SH1107 address: `0x3D`

Notes:
- Uses `SoftI2C` at 400kHz.
- Display is rotated 90° in code.

### Option B: SSD1306 (`main_ssd1306.py`)

Two I2C buses:
- **OLED (SoftI2C):** SDA `GP0`, SCL `GP1`, address `0x3C`
- **BME280 (hardware I2C1):** SDA `GP2`, SCL `GP3`, address `0x76`

Notes:
- This split is used to avoid platform-specific I2C/display quirks mentioned in the source comments.

## Setup

1. Flash MicroPython firmware to your board.
2. Copy all files in this folder to the board filesystem.
3. Choose your entry script:
   - SH1107: keep `main.py` as-is.
   - SSD1306: replace `main.py` with `main_ssd1306.py` (or copy its contents into `main.py`).
4. Reset the board.

## Runtime behavior

- Sensor is read every ~2 seconds.
- Temperature is shown in °C.
- Pressure is shown in hPa (`Pa / 100`).
- Humidity is shown as percentage (or bar on SH1107 layout).

## Troubleshooting

- **No sensor data:** verify BME280 address (`0x76` vs `0x77`) and bus pins.
- **Blank display:** verify OLED address (`0x3D` SH1107, `0x3C` SSD1306).
- **Garbled orientation:** check/remove `oled.rotate(90)` in `main.py`.
- **I2C issues on RP2350 boards:** use the bus layout exactly as shown in the selected script.

## License / attribution

`bme280.py` and `bme280_float.py` include their own attribution and permission notice in-file.
