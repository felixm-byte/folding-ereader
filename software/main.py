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
import supervisor

#https://learn.adafruit.com/circuitpython-display-support-using-displayio/text
#https://learn.adafruit.com/circuitpython-display-text-library/overview
# helpful reference materials
#this runs on microcontroller using circuitpython, install the latest circuitpython and relevant packages

displayio.release_displays()

#This pinout works on a Feather M4, will be adapted for esp32-c6 pcb, but functionally will work fine
spi = board.SPI()  # Uses SCK and MOSI
epd_cs = board.D8
epd_dc = board.D4
epd_reset = board.D7
epd_busy = board.D2

display_bus = fourwire.FourWire(
    spi, command=epd_dc, chip_select=epd_cs, reset=epd_reset, baudrate=1000000
)
display = adafruit_ssd1681.SSD1681(display_bus, width=200, height=200, busy_pin=epd_busy)

# for the mcp23017 in circuitpython pins A0-A7 map to 0-7, but B0-B7 map to 8-15 😷
i2c = busio.I2C(board.D6, board.D5)
mcp = MCP23017(i2c)

left_button_switch = mcp.get_pin(1)
left_button_switch.direction = Direction.INPUT

right_button_switch = mcp.get_pin(2)
right_button_switch.direction = Direction.INPUT

ok_button_switch = mcp.get_pin(3)
ok_button_switch.direction = Direction.INPUT

home_button_switch = mcp.get_pin(4)
home_button_switch.direction = Direction.INPUT

power_button_switch = DigitalInOut(board.D2)
power_button_switch.direction = Direction.INPUT
power_button_switch.pull = digitalio.pull_up

group = displayio.Group()
# implemented chunking system
def load_book_at_point(filename, page):
    path = 'books/{filename}_{page}.txt'
    text = open(filename, 'r')
    return text

def split_text_into_chunks(text, box=50): #text
    list = [[]]
    n = 0
    for char in range(len(text)-1):
        list[n].append(text[char])
        if char % box == 0 and char != 0:
            if text[char+1] != " ":
                list[n].append('-')
            list.append([])
            n += 1
    return list

def display_text(text):
    text_area = label.Label(
    terminalio.FONT, text=text, color=0x000000, x=40, y=100
    )
    group.append(text_area)
    display.root_group = group

# use this pin to wake the board up from deep sleep, otherwise it'd run 24/7 since we have a battery attached
#however we will be active by default until told otherwise
wake_up_alarm = alarm.pin.PinAlarm(power_button_switch, value=False, pull=True)

#book selection miniprogram
book_chosen_name = ""
while book_chosen_name == "":
    for book in os.listdir("books"):
        #if '_1.txt' is not in the book name, it is a secondary chunk. only focusing on the first chunk is better.
        if '_1.txt' in book:
            while ok_button_switch.value and right_button_switch.value:
                pass
            if not ok_button_switch.value: # they have chosen this book
                book_chosen_name = book[0:-6]
                break
            else:
                pass # they have chosen to keep looking
    # this will run forever unless they pick a book

power_button_counter = 0 

position = 0
book = load_book_at_point(book_chosen_name, 0)
content = split_text_into_chunks(book)
currently_displayed = 0
display_text(content[currently_displayed])

while power_button_counter < 10:
    changed = False
    # power button handling
    if power_button_switch.value == False:
        power_button_counter += 1
    elif power_button_counter < 5:
        power_button_counter -= 1

    # home button handling
    # home button is essentially the same as power button but i'll make it instant so users don't realise that
    if home_button_switch.value == False:
        supervisor.reload() #"restarts" back to the previous page, should start up pretty quickly

    if not left_button_switch:
        if currently_displayed != 0:
            currently_displayed -= 1
            changed = True

    if not right_button_switch:
        changed = True
        if currently_displayed == len(content) - 1:
            book = load_book_at_point(book_chosen_name, position)
            content = split_text_into_chunks(book)
            currently_displayed = 0
        else:
            currently_displayed += 1
    
    if changed:
        display_text(content[currently_displayed])
    
    
    time.sleep(0.1) #buttons are going to be super laggy, but it's okay - it'll be ultra-low-power consumption.

alarm.exit_and_deep_sleep_until_alarms(wake_up_alarm)

