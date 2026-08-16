import time
import board
import displayio
import fourwire
import adafruit_ssd1681
import os

displayio.release_displays()

# implemented chunking system
def load_book_at_point(filename, page):
    path = 'books/{filename}_{page}.txt'
    text = open(filename, 'r')
    return text

