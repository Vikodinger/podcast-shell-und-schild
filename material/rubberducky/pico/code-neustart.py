# code-neustart.py - Neustart mit 30 Sekunden Vorwarnung (nur eigene VM / eigener PC!)
# Auf dem CIRCUITPY-Laufwerk als "code.py" speichern.
import time
import usb_hid
from adafruit_hid.keyboard import Keyboard
from adafruit_hid.keyboard_layout_us import KeyboardLayoutUS
from adafruit_hid.keycode import Keycode

kbd = Keyboard(usb_hid.devices)
layout = KeyboardLayoutUS(kbd)

time.sleep(2.5)
kbd.send(Keycode.WINDOWS, Keycode.R)
time.sleep(0.8)

# KeyboardLayoutUS sendet US-Tastenpositionen: "/" kommt auf deutscher Tastatur
# als "-" an. Windows akzeptiert "shutdown /r /t 30" und "shutdown -r -t 30".
layout.write("shutdown /r /t 30\n")
