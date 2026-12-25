# code-25-tabs.py - oeffnet 25 harmlose Webseiten in Tabs (harmlos)
# Auf dem CIRCUITPY-Laufwerk als "code.py" speichern.
import time
import usb_hid
from adafruit_hid.keyboard import Keyboard
from adafruit_hid.keyboard_layout_us import KeyboardLayoutUS
from adafruit_hid.keycode import Keycode

DOMAINS = [
    "example.com", "example.org", "example.net", "iana.org",
    "icann.org", "wikipedia.org", "wikimedia.org", "wikisource.org",
    "wikibooks.org", "archive.org", "gutenberg.org", "openstreetmap.org",
    "debian.org", "ubuntu.com", "archlinux.org", "kernel.org",
    "arduino.cc", "github.com", "stackoverflow.com", "askubuntu.com",
    "duckduckgo.com", "ecosia.org", "bsi.bund.de", "bundestag.de",
    "tagesschau.de",
]

kbd = Keyboard(usb_hid.devices)
layout = KeyboardLayoutUS(kbd)

time.sleep(2.5)

for domain in DOMAINS:
    kbd.send(Keycode.WINDOWS, Keycode.R)
    time.sleep(0.8)
    layout.write(domain)
    time.sleep(0.1)
    kbd.send(Keycode.ENTER)
    time.sleep(1.3)
