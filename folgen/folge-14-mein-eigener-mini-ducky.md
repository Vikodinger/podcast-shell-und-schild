# Folge 14 – Mein eigener Mini-Ducky

**Thema:** Physical Pentest – DIY-BadUSB mit CircuitPython  
**Echter Fall:** BadUSB – „On accessories that turn evil“ (SRLabs, Black Hat 2014)  
**Praxisaufgabe:** Einen Raspberry Pi Pico als USB-Tastatur programmieren und harmlose Payloads testen  
**Audio:** ca. 6 Minuten

---

## Audio-Skript

Im August 2014 standen auf der Black-Hat-Konferenz in Las Vegas zwei Sicherheitsforscher aus Berlin auf der Bühne: Karsten Nohl und Jakob Lell von SRLabs. Ihr Vortrag hieß: BadUSB – On Accessories that Turn Evil, zu Deutsch: von Zubehör, das Böse wird. Die Arbeit dahinter hatten sie gemeinsam mit Sascha Krißler geschrieben. Sie zeigten etwas, das vielen im Publikum die Sprache verschlug. Sie hatten die Firmware ganz normaler USB-Geräte verändert. Ein USB-Stick konnte plötzlich eine Tastatur sein. Ein anderer gab sich als Netzwerkkarte aus und leitete den Internetverkehr um. Sogar Webcams und Android-Handys ließen sich so umprogrammieren. Die Botschaft war: Wir haben USB immer als harmlose Steckdose für Daten gesehen. In Wahrheit ist jedes USB-Gerät ein kleiner Computer, dem der Rechner blind vertraut. Nohl sagte damals einen Satz, der hängen bleibt: Es gibt keinen Weg, an die Firmware zu kommen, ohne die Firmware zu fragen. Und wenn du die infizierte Firmware fragst, wird sie dich anlügen. Virenscanner fanden damals nichts, denn der Code steckt nicht auf dem Speicher, sondern in der Steuerung des Geräts.

Was ist seit 2014 passiert? Aus der Forschung wurde Werkzeug. Der USB Rubber Ducky von Hak5 macht daraus ein fertiges Produkt mit eigener Script-Sprache. Kriminelle haben BadUSB in echten Kampagnen benutzt, wie wir in der letzten Folge am Beispiel der Gruppe FIN7 gehört haben. Und gleichzeitig ist die Technik so günstig geworden, dass man sie mit einem Mikrocontroller für ein paar Euro selbst nachbauen kann. Genau das machen wir jetzt.

Kommen wir zum Praxisblock: Du baust dir deinen eigenen Mini-Ducky. Die Hardware ist ein Raspberry Pi Pico. Das ist ein winziger Mikrocontroller für ein paar Euro, mit einem USB-Anschluss und genug Speicher für ein kleines Python-Programm. Du brauchst kein Löten und keine Spezialhardware. Du verbindest ihn mit einem normalen Micro-USB-Datenkabel mit deinem Rechner. Mit einem kleinen Adapter kannst du ihn später wie einen USB-Stick einstecken. Auf den Pico spielst du CircuitPython, eine Python-Variante für Mikrocontroller. Die erkennst du an einem Laufwerk namens CIRCUITPY. In den Ordner lib kopierst du die Adafruit-HID-Bibliothek. Und dann schreibst du deine erste eigene Datei code.py.

Der Code ist erstaunlich kurz. Du lädst die Tastatur-Klasse, öffnest mit Windows und R den Ausführen-Dialog, tippst notepad und drückst Enter. Danach schreibst du mit einer Zeile Text deinen Gruß hinein. Das ist dein erster eigener BadUSB. Für die fünfundzwanzig Tabs nimmst du einfach eine Schleife über eine Liste von Webseiten. Für den Neustart tippst du denselben Befehl wie beim Ducky. Und ja, auch hier gilt: Beim Speichern von code.py läuft das Programm sofort auf dem Rechner los, an dem der Pico gerade hängt. Programmieren und Testen deshalb bitte immer am eigenen Rechner oder in der eigenen VM.

Eine wichtige Lektion steckt in der Tastaturlayoutsache. Ein USB-Gerät sendet keine Buchstaben, sondern Tastenpositionen. Erst dein Betriebssystem macht daraus Zeichen. Auf einer deutschen QWERTZ-Tastatur landen die Positionen von Y und Z woanders als auf einer US-Tastatur. Deshalb haben unsere Demos nur Zeichen benutzt, die auf beiden Layouts gleich ankommen, und den Schrägstrich so gewählt, dass Windows mit Bindestrich genauso klarkommt. Das ist kein Zufall, sondern genau die Denkweise, die du beim Testen brauchst: Was passiert auf dem Zielsystem wirklich?

Apropos Zielsystem. Die Verteidigung lernt aus genau diesen Experimenten. Bildschirm sperren. Unbekannte USB-Sticks nicht einstecken, auch keine geschenkten. In Firmen: USB-Geräte freigeben oder blockieren, etwa über Geräteinstallation-Richtlinien in Windows, Device Control oder unter Linux mit USBGuard. Und aufmerksam werden, wenn plötzlich eine neue Tastatur auftaucht, die niemand eingesteckt hat.

Und noch einmal deutlich: Steck deinen Pico nur an deine eigenen Geräte oder an Geräte, deren Besitzer ausdrücklich zugestimmt haben. Ohne Erlaubnis auf einem fremden Rechner herumzutippen ist nicht nur ein schlechter Scherz, sondern kann eine Straftat sein.

Drei Merksätze für deinen eigenen Mini-Ducky: Erstens, ein Gerät ist, was es dem Computer über sich erzählt. Zweitens, Firmware ist Software, und Software kann man umprogrammieren. Drittens, selbst bauen heißt nicht angreifen – es heißt verstehen, warum ein gesperrter Bildschirm so wichtig ist und warum ein fremder USB-Stick ein Risiko bleibt. Sei neugierig, bleib legal, und pass auf dich auf.

---

## Shownotes & How-to: Raspberry Pi Pico als USB-Tastatur

**Ziel:** Du richtest einen Raspberry Pi Pico mit CircuitPython ein und bringst ihm bei, als USB-Tastatur harmlose Demo-Payloads zu tippen: einen Notepad-Gruß, 25 Tabs und einen Neustart mit Countdown.

**Voraussetzungen:** Raspberry Pi Pico (RP2040) oder Pico 2, Micro-USB-Datenkabel (kein reines Ladekabel), PC mit USB-A (für den Stick-Betrieb später ggf. ein USB-A-auf-Micro-USB-Adapter), Internet, eigener Test-PC oder eigene VM, 45–60 Minuten. Kein Löten nötig.

**Zeit:** 45–60 Minuten.

**Sicherheitsregel:** Der Pico tippt auf dem Rechner, an dem er hängt – auch beim Programmieren. Nutze deinen eigenen Test-PC oder deine eigene VM und teste an fremden Geräten nur mit ausdrücklicher Erlaubnis. Den Neustart-Payload testest du ausschließlich in deiner eigenen VM oder auf deinem eigenen Rechner; speichere vorher alles.

### Schritt 1: CircuitPython auf den Pico bringen

1. Halte die **BOOTSEL-Taste** auf dem Pico gedrückt, während du ihn mit dem Micro-USB-Datenkabel an deinen Rechner anschließt. Lass die Taste erst los, wenn der Pico angeschlossen ist. Es erscheint ein Laufwerk namens **RPI-RP2**.
2. Öffne <https://circuitpython.org/board/raspberry_pi_pico/> und lade die aktuelle stabile **`.uf2`-Datei** für deinen Pico herunter. (Für Pico 2, Pico W oder Pico 2 W nimm die passende Board-Seite auf circuitpython.org.)
3. Ziehe die `.uf2`-Datei auf das Laufwerk **RPI-RP2**. Der Pico startet neu. Danach erscheint ein neues Laufwerk **CIRCUITPY**.
4. **Falls RPI-RP2 nicht erscheint:** Prüfe, ob du wirklich ein Datenkabel benutzt, halte BOOTSEL beim Einstecken gedrückt und probiere einen anderen USB-Port. **Falls CIRCUITPY nicht erscheint:** Warte einen Moment und wiederhole Schritt 2 mit der richtigen Board-Datei.

### Schritt 2: Die HID-Bibliothek kopieren

1. Öffne <https://circuitpython.org/libraries> und lade das **Library Bundle** für die CircuitPython-Hauptversion herunter, die auf deinem Pico läuft (z. B. `11.x`). Die Version steht in der Datei `boot_out.txt` auf dem Laufwerk CIRCUITPY.
2. Entpacke das ZIP auf deinem PC. Du brauchst nur den Ordner **`adafruit_hid`** aus dem Unterordner `lib`.
3. Kopiere `adafruit_hid` nach **`CIRCUITPY/lib/`**. Falls der Ordner `lib` noch nicht existiert, lege ihn an. Im Zielordner sollten jetzt Dateien wie `keyboard.py` und `keycode.py` liegen.
4. Alternative für Fortgeschrittene: mit `circup install adafruit_hid` installieren. Für diese Übung reicht Kopieren per Dateimanager.

### Schritt 3: Dein erstes eigenes Programm

1. Öffne `material/rubberducky/pico/code-hallo.py`. Der Code:

```python
import time
import usb_hid
from adafruit_hid.keyboard import Keyboard
from adafruit_hid.keyboard_layout_us import KeyboardLayoutUS
from adafruit_hid.keycode import Keycode

kbd = Keyboard(usb_hid.devices)
layout = KeyboardLayoutUS(kbd)

time.sleep(2.5)                      # warten, bis Windows die Tastatur erkannt hat

kbd.send(Keycode.WINDOWS, Keycode.R) # Windows + R: Ausfuehren-Dialog
time.sleep(0.8)

layout.write("notepad")              # Programmnamen eintippen
time.sleep(0.1)
kbd.send(Keycode.ENTER)              # starten
time.sleep(1.5)

layout.write("Hallo, ich bin ein Raspberry Pi Pico.")
time.sleep(0.5)
```

   Was passiert hier? `Keyboard` und `KeyboardLayoutUS` aus der `adafruit_hid`-Bibliothek melden dem PC eine USB-Tastatur an. `kbd.send(...)` drückt Tastenkombinationen, `layout.write(...)` tippt Texte. `time.sleep(...)` sind die Pausen aus dem Ducky-Script, nur in Sekunden statt Millisekunden.
2. Kopiere die Datei in das Wurzelverzeichnis von **CIRCUITPY**, lösche eine dort vorhandene `code.py` und benenne die kopierte Datei in **`code.py`** um. **Achtung:** In dem Moment, in dem die Datei `code.py` heißt, startet das Programm sofort auf dem Rechner, an dem der Pico hängt.
3. Beobachte deinen eigenen Testrechner: Nach etwa vier Sekunden öffnet sich Notepad und der Pico tippt den Gruß. Ziehe den Pico danach ab.
4. **Falls nichts passiert:** Prüfe, ob die Datei genau `code.py` heißt und im Wurzelverzeichnis von CIRCUITPY liegt; ob `CIRCUITPY/lib/adafruit_hid/` existiert; ob der Desktop entsperrt ist. Erhöhe notfalls den ersten `time.sleep` auf `4`. Fehlermeldungen von CircuitPython siehst du in Thonny (kostenlos, <https://thonny.org>) oder in einem seriellen Terminal.

**Tipp zum Bearbeiten:** Lege neue oder geänderte Programme zuerst als `.txt`-Datei auf CIRCUITPY ab (z. B. `mein-payload.txt`). Erst wenn du fertig bist, benennst du sie in `code.py` um – erst dann läuft sie los. Zum Abschalten reicht es, `code.py` wieder in `code.py.aus` umzubenennen.

### Schritt 4: 25 Tabs mit einer Schleife

1. Öffne `material/rubberducky/pico/code-25-tabs.py`. Der entscheidende Teil:

```python
DOMAINS = [
    "example.com", "example.org", "example.net", "iana.org",
    # ... insgesamt 25 harmlose Domains, vollstaendig in der Datei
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
```

   Die vollständige Liste in der Datei: `example.com`, `example.org`, `example.net`, `iana.org`, `icann.org`, `wikipedia.org`, `wikimedia.org`, `wikisource.org`, `wikibooks.org`, `archive.org`, `gutenberg.org`, `openstreetmap.org`, `debian.org`, `ubuntu.com`, `archlinux.org`, `kernel.org`, `arduino.cc`, `github.com`, `stackoverflow.com`, `askubuntu.com`, `duckduckgo.com`, `ecosia.org`, `bsi.bund.de`, `bundestag.de`, `tagesschau.de`.
2. Kopiere die Datei als `mein-25-tabs.txt` auf CIRCUITPY, lösche die alte `code.py` und benenne `mein-25-tabs.txt` in `code.py` um. Der Pico öffnet nun nacheinander den Ausführen-Dialog, tippt eine Domain, drückt Enter und wartet 1,3 Sekunden. Nach etwa einer Minute sind 25 Tabs offen.
3. Schließe die Tabs danach wieder.

### Schritt 5: Neustart mit Countdown

1. Öffne `material/rubberducky/pico/code-neustart.py`. Der Kern:

```python
kbd = Keyboard(usb_hid.devices)
layout = KeyboardLayoutUS(kbd)

time.sleep(2.5)
kbd.send(Keycode.WINDOWS, Keycode.R)
time.sleep(0.8)
layout.write("shutdown /r /t 30\n")
```

2. Kopiere die Datei auf den Pico, lösche die vorherige `code.py` und benenne die neue Datei in `code.py` um – **nur auf einem eigenen Testrechner oder in deiner eigenen VM**.
3. Der Befehl plant einen Neustart in 30 Sekunden. Abbrechen kannst du ihn mit `Windows + R`, `shutdown /a`, Enter. Wie beim Ducky gilt: Bei `/t` größer 0 schließt Windows Anwendungen ohne Rückfrage – ungespeicherte Arbeit kann verloren gehen. `shutdown /r /t 0` wäre ein sofortiger Neustart und ist als Scherz tabu.
4. **Warum funktioniert der Befehl auf Deutsch und Englisch?** `KeyboardLayoutUS` sendet US-Tastenpositionen. Aus `/` wird auf einer deutschen Tastatur `-`. Windows akzeptiert sowohl `shutdown /r /t 30` als auch `shutdown -r -t 30`.

### Schritt 6: Eigenen Payload bauen und wieder abschalten

- **Text ändern:** Ersetze den Gruß in `code-hallo.py` durch deinen eigenen Text. Für deutsche Umlaute und Zeichen wie `ß` reicht `KeyboardLayoutUS` nicht aus – dafür gibt es die Community-Bibliothek `Circuitpython_Keyboard_Layouts` mit `keyboard_layout_win_de` und `keycode_win_de` (siehe Quellen).
- **Schleife ändern:** Kürze die Domain-Liste auf deine Lieblingsseiten oder erhöhe die Pausen, wenn dein Rechner langsam ist.
- **Harmlose Ideen:** Notepad mit einem eigenen Spruch, Taschenrechner über `calc` öffnen, eine kurze Liste von Lieblingsseiten öffnen, eine Begrüßung in ein leeres Editor-Fenster tippen.
- **Bewusst nicht:** Dateien löschen, Passwörter auslesen, Einstellungen verändern, Sicherheitssoftware abschalten oder sofortige Neustarts. Das ist kein Spaß, sondern Schaden – und auf fremden Geräten ohne Erlaubnis strafbar.
- **Abschalten:** Benenne `code.py` auf dem Laufwerk in `code.py.aus` um. Der Pico führt dann nichts mehr aus. Alternativ einfach abziehen.

### Schritt 7: Gegenprobe und Schutz

1. Sperre deinen Testrechner mit `Windows + L`.
2. Stecke den Pico mit einem beliebigen Payload ein und warte 15 Sekunden. Es passiert nichts – die Tastatureingaben landen nicht in deiner entsperrten Sitzung.
3. Entsperre den Rechner und ziehe den Pico ab.

Daraus folgen die wichtigsten Schutzmaßnahmen:

- **Bildschirm sperren**, sobald du den Platz verlässt – auch für kurze Zeit.
- **Unbekannte USB-Geräte nicht einstecken** – weder gefundene noch geschenkte Sticks. Im Zweifel der IT-Abteilung geben.
- **In Firmen:** Tastaturen und USB-Geräte per Whitelist zulassen (Hardware-IDs), Geräteinstallation einschränken, Device Control von Microsoft Defender nutzen, nicht benötigte Ports deaktivieren oder blockieren.
- **Unter Linux:** USBGuard einsetzen.
- **Aufmerksam sein:** Wenn plötzlich eine neue Tastatur erscheint oder ein Rechner Befehle ausführt, die niemand eingegeben hat, Gerät abziehen und IT/Security informieren.

**Erfolgskontrolle:** CIRCUITPY läuft, `adafruit_hid` ist installiert, der Notepad-Gruß wird getippt, 25 Tabs öffnen sich, der Countdown-Neustart funktioniert in deiner VM und der Sperrbildschirm blockiert den Payload. Du hast mindestens einen eigenen Text oder eine eigene Domain-Liste ausprobiert und kannst `code.py` durch Umbenennen wieder abschalten.

**Sicherheitsregel:** Dein Pico ist ein Lernwerkzeug für dein eigenes Labor. Zeig ihn Freunden nur an deinem eigenen Gerät oder nach ausdrücklicher Zustimmung an deren Gerät – und niemals an Arbeits- oder Schulrechnern. Ohne Erlaubnis auf fremden Systemen Tastatureingaben zu simulieren, kann nach §§ 202a–202c, 303a, 303b StGB strafbar sein.

---

## Quellen

- Ars Technica: „This thumbdrive hacks computers. ‚BadUSB‘ exploit makes devices turn ‚evil‘“ (Dan Goodin, 31. Juli 2014) – <https://arstechnica.com/information-technology/2014/07/this-thumbdrive-hacks-computers-badusb-exploit-makes-devices-turn-evil/>
- Wired: „Why the Security of USB Is Fundamentally Broken“ (Andy Greenberg, 31. Juli 2014) – <https://www.wired.com/2014/07/usb-security/>
- Black Hat USA 2014: „BadUSB – On Accessories that Turn Evil“ (Briefing von Karsten Nohl und Jakob Lell, 7. August 2014) – <https://www.blackhat.com/us-14/briefings.html#badusb-on-accessories-that-turn-evil>
- SRLabs: „USB peripherals can turn against their users“ (31. Juli 2014) – <https://srlabs.de/blog/usb-peripherals-turn>
- Wikipedia: „BadUSB“ – <https://en.wikipedia.org/wiki/BadUSB>
- Hak5: „USB Rubber Ducky“ (Offizielle Dokumentation) – <https://docs.hak5.org/hak5-usb-rubber-ducky/>
- CircuitPython: „Pico by Raspberry Pi“ (Board-Seite mit UF2-Download) – <https://circuitpython.org/board/raspberry_pi_pico/>
- Adafruit Learn: „Getting Started with Raspberry Pi Pico and CircuitPython“ – <https://learn.adafruit.com/getting-started-with-raspberry-pi-pico-circuitpython>
- CircuitPython: „Libraries“ (Library Bundle) – <https://circuitpython.org/libraries>
- Adafruit: „CircuitPython HID“ (Dokumentation) – <https://docs.circuitpython.org/projects/hid/en/latest/>
- Adafruit: „Adafruit CircuitPython HID“ (GitHub) – <https://github.com/adafruit/Adafruit_CircuitPython_HID>
- Neradoc: „Circuitpython_Keyboard_Layouts“ (weitere Tastaturlayouts) – <https://github.com/Neradoc/Circuitpython_Keyboard_Layouts>
- FBI FLASH: „FIN7 Cyber Actors Target US Businesses Through USB Keystroke Injection Attacks“ (6. Januar 2022, via WaterISAC) – <https://www.waterisac.org/wp-content/uploads/2022/01/MU-000160-MW-1-b5c.pdf>
- BSI: „IT-Sicherheit am Arbeitsplatz“ – <https://www.bsi.bund.de/DE/Themen/Verbraucherinnen-und-Verbraucher/Cyber-Sicherheitslage/Methoden-der-Cyber-Kriminalitaet/Social-Engineering/IT-Sicherheit-am-Arbeitsplatz/it-sicherheit-am-arbeitsplatz.html>
- Microsoft Learn: „Device control policies in Microsoft Defender for Endpoint“ – <https://learn.microsoft.com/en-us/defender-endpoint/device-control-policies>
- USBGuard – <https://usbguard.github.io/>
- Strafgesetzbuch, insbesondere §§ 202a–202c, 303a, 303b – <https://www.gesetze-im-internet.de/stgb/>
