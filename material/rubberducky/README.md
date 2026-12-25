# Rubber-Ducky-Werkstatt – harmlose Demo-Payloads

Diese Sammlung gehört zu den Bonusfolgen 13 und 14 von *Shell & Schild*. Alle Beispiele sind absichtlich harmlos: Notepad öffnen und einen Gruß tippen, 25 Webseiten in Tabs öffnen oder einen Neustart mit 30 Sekunden Vorwarnung starten.

**Sicherheitsregel:** Teste ausschließlich auf deinen eigenen Geräten oder einer eigenen VM. Auf Geräten anderer Personen – auch von Freunden – nur mit vorheriger, ausdrücklicher Erlaubnis. Niemals an Arbeits-, Schul- oder fremden Rechnern. Ein Neustart kann ungespeicherte Arbeit vernichten; der Neustart-Payload gehört deshalb nur in deine eigene VM oder auf deinen eigenen Testrechner. Auf fremden Rechnern ohne Erlaubnis herumzutippen kann strafbar sein.

## Dateien

| Datei | Wofür? | Läuft auf |
|---|---|---|
| `01-hallo-notepad.txt` | Öffnet Notepad und tippt einen Gruß | Rubber Ducky (DuckyScript) |
| `02-25-tabs.txt` | Öffnet 25 harmlose Webseiten nacheinander über „Ausführen“ | Rubber Ducky (DuckyScript) |
| `03-neustart-countdown.txt` | Neustart mit 30 Sekunden Vorwarnung | Rubber Ducky (DuckyScript) |
| `pico/code-hallo.py` | Dasselbe Hallo mit einem Raspberry Pi Pico | CircuitPython |
| `pico/code-25-tabs.py` | 25 Tabs mit einer Schleife | CircuitPython |
| `pico/code-neustart.py` | Neustart mit 30 Sekunden Vorwarnung | CircuitPython |

## Für den Rubber Ducky (Folge 13)

1. Öffne <https://payloadstudio.hak5.org> und lege ein neues Projekt an.
2. Stelle unter **Settings → Compiler Settings → DUCKY_LANG** die Sprache **German (de)** ein. Standard ist US-Englisch; die Sprachdatei legt fest, welche Tastendrücke der Ducky für Zeichen wie `/` oder `:` sendet.
3. Kopiere den Inhalt einer `.txt`-Datei in den Editor und klicke auf **Generate Payload**, dann auf **Download Payload**.
4. Speichere die Datei unter dem Namen **`inject.bin`** – genau so, nicht `inject (2).bin` oder `inject.bin.bin`.
5. Ducky an den eigenen Rechner stecken. Ist noch kein Payload installiert, erscheint er als Laufwerk **DUCKY**. Steckt schon ein Payload drauf, läuft es beim Einstecken kurz an; drücke dann nach dem Einstecken einmal die Taste am Ducky (nicht beim Einstecken halten), um es abzubrechen und in den Arming-Modus zu wechseln. Bei älteren Modellen kommt die `inject.bin` auf die microSD-Karte.
6. `inject.bin` in das Wurzelverzeichnis von **DUCKY** kopieren und die vorhandene Datei ersetzen. Laufwerk sicher entfernen, Ducky abziehen.
7. Zielrechner (eigene VM oder eigener PC) muss entsperrt sein. Ducky einstecken und warten. Der erste `DELAY` wartet 2 Sekunden, damit Windows das Gerät erkannt hat.

**Stolperfallen:**

- Passiert nichts: ersten `DELAY` auf `3000` oder `4000` erhöhen; prüfen, ob die Datei wirklich `inject.bin` heißt und im Wurzelverzeichnis liegt; prüfen, ob der Desktop entsperrt ist.
- Zeichen kommen falsch an: `DUCKY_LANG` auf `de` stellen.
- Die Tabs kommen in mehreren Fenstern statt in einem: Das hängt vom Standardbrowser und dessen Einstellungen ab – für den Lerneffekt egal.
- Nach dem Test den Ducky wieder abziehen. Die 25 Tabs schließt du, indem du das letzte Tab anklickst und so oft `Strg+W` drückst, bis alle weg sind.

**Warum die Beispiele auch ohne deutsche Spracheinstellung funktionieren:** `02-25-tabs.txt` tippt nur Domainnamen aus Buchstaben und Punkten, die auf US- und deutscher Tastatur an derselben Stelle liegen. `03-neustart-countdown.txt` nutzt `/`; auf deutscher Tastatur mit US-Sprachdatei kommt `-` an. Windows akzeptiert `shutdown /r /t 30` und `shutdown -r -t 30` gleichermaßen. Ein Neustart-Befehl zum Abbrechen: `Windows + R`, `shutdown /a`, Enter.

## Für den Raspberry Pi Pico (Folge 14)

Ausführlich in den Shownotes der Folge 14. Kurzfassung:

1. **CircuitPython installieren:** BOOTSEL-Taste halten, Pico per Micro-USB-Datenkabel anstecken, Taste loslassen. Das Laufwerk `RPI-RP2` erscheint. Die passende aktuelle UF2-Datei von <https://circuitpython.org/board/raspberry_pi_pico/> (bei Pico 2 oder Pico W die passende Board-Seite) herunterladen und auf `RPI-RP2` kopieren. Danach erscheint das Laufwerk `CIRCUITPY`.
2. **Bibliothek kopieren:** Auf <https://circuitpython.org/libraries> das Library Bundle für die passende CircuitPython-Hauptversion herunterladen, entpacken und den Ordner `adafruit_hid` aus `lib/` nach `CIRCUITPY/lib/` kopieren (Ordner `lib` notfalls anlegen).
3. **Payload wählen:** Eine Datei aus `pico/` auf das Laufwerk `CIRCUITPY` kopieren, eine vorhandene `code.py` löschen und die kopierte Datei in **`code.py`** umbenennen. Die Datei läuft sofort auf dem Rechner, an dem der Pico gerade hängt – also nur am eigenen Testrechner oder in der eigenen VM speichern.
4. **Abklemmen:** Möchtest du den Payload dauerhaft deaktivieren, benenne `code.py` auf dem Laufwerk in `code.py.aus` um (oder ziehe den Pico ab). Unmittelbar vor dem Umbenennen läuft `code.py` nicht erneut; der Pico startet aber neu und findet dann keine `code.py` mehr.

**Layout-Hinweis:** `adafruit_hid` sendet US-Tastenpositionen. Auf einer deutschen QWERTZ-Tastatur sind Y und Z vertauscht; Umlaute und Sonderzeichen weichen ebenfalls ab. Unsere Beispiele benutzen deshalb nur Buchstaben, Ziffern, Leerzeichen, Komma und Punkt. Für beliebige deutsche Texte gibt es die Community-Bibliothek `Circuitpython_Keyboard_Layouts` (Module `keyboard_layout_win_de` und `keycode_win_de`).

## Quellen

Siehe `quellen.md` im Projektordner sowie die Shownotes der Folgen 13 und 14.
