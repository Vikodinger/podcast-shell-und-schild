# code-hallo.py - oeffnet Notepad und tippt einen Gruss (harmlos)
# Auf dem CIRCUITPY-Laufwerk als "code.py" speichern.
import time
import usb_hid
from adafruit_hid.keyboard import Keyboard
from adafruit_hid.keyboard_layout_us import KeyboardLayoutUS
from adafruit_hid.keycode import Keycode

kbd = Keyboard(usb_hid.devices)
layout = KeyboardLayoutUS(kbd)

# Warten, bis Windows den Pico als Tastatur erkannt hat
time.sleep(2.5)

# Windows + R oeffnet den Ausfuehren-Dialog
kbd.send(Keycode.WINDOWS, Keycode.R)
time.sleep(0.8)

# "notepad" eintippen und starten
layout.write("notepad")
time.sleep(0.1)
kbd.send(Keycode.ENTER)
time.sleep(1.5)

# Begruessung in das Notepad-Fenster tippen
layout.write("Hallo, ich bin ein Raspberry Pi Pico.")
time.sleep(0.5)
