import time
import board
import displayio
import fourwire
import adafruit_ssd1681
import os
from adafruit_display_text import label
import terminalio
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
epd_cs = board.D9
epd_dc = board.D10
epd_reset = board.D5
epd_busy = board.D6

display_bus = fourwire.FourWire(
    spi, command=epd_dc, chip_select=epd_cs, reset=epd_reset, baudrate=1000000
)
time.sleep(1)

