import time
import board
import displayio
import fourwire
import adafruit_ssd1681
import os
import alarm
import digitalio

from adafruit_display_text import label
import terminalio
from adafruit_mcp230xx.mcp23008 import MCP23017
#https://learn.adafruit.com/circuitpython-display-support-using-displayio/text
#https://learn.adafruit.com/circuitpython-display-text-library/overview
# review later

displayio.release_displays()

# implemented chunking system
def load_book_at_point(filename, page):
    path = 'books/{filename}_{page}.txt'
    text = open(filename, 'r')
    return text

# This pinout works on a Feather M4, will be adapted for esp32-c6 pcb, but functionally will work fine
spi = board.SPI()  # Uses SCK and MOSI
epd_cs = board.D8
epd_dc = board.D4
epd_reset = board.D7
epd_busy = board.D2

display_bus = fourwire.FourWire(
    spi, command=epd_dc, chip_select=epd_cs, reset=epd_reset, baudrate=1000000
)

# for the mcp23017 in circuitpython pins A0-A7 map to 0-7, but B0-B7 map to 8-15 😷
i2c = busio.I2C(board.D6, board.D5)
mcp = MCP23017(i2c)

left_button_switch = mcp.get_pin(1)
left_button_switch.direction = Direction.OUTPUT
right_button_switch = mcp.get_pin(2)
right_button_switch.direction = Direction.OUTPUT
ok_button_switch = mcp.get_pin(3)
ok_button_switch.direction = Direction.OUTPUT
home_button_switch = mcp.get_pin(4)
home_button_switch.direction = Direction.OUTPUT

# use this pin to wake the board up from deep sleep, otherwise it'd run 24/7 since we have a battery attached
wake_up_alarm = alarm.pin.PinAlarm(pin=board.D2, value=False, pull=True)



time.sleep(1)

