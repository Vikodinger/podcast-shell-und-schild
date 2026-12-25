# Folge 13 – Der USB-Stick, der tippt

**Thema:** Physical Pentest – Keystroke Injection mit dem Rubber Ducky  
**Echter Fall:** FIN7-BadUSB-Briefe (FBI-Warnungen 2020 und 2022)  
**Praxisaufgabe:** Drei harmlose Ducky-Scripts schreiben und im eigenen Labor testen  
**Audio:** ca. 6 Minuten

---

## Audio-Skript

Stell dir vor, du kommst ins Büro, und auf deinem Schreibtisch liegt ein Paket. Darin: ein Teddybär, eine Geschenkkarte und ein USB-Stick. Vielleicht noch ein Brief, der aussieht, als käme er von Amazon. Was würdest du tun? Genau darauf setzen Kriminelle. Denn dieser unscheinbare Stick ist kein Speichermedium. Er ist eine Tastatur. Und er tippt schneller, als du schauen kannst.

Genau das ist bei einer echten Kampagne passiert, die das FBI seit 2020 mehrfach gemeldet hat. Die Tätergruppe heißt FIN7. Sie verschickte Pakete an Unternehmen in den USA, zunächst an Hotels, Restaurants und Einzelhändler, später an Firmen aus Transport, Versicherung und Verteidigung. Die Pakete sahen aus wie Werbegeschenke: ein angeblicher Gutschein von Amazon, ein Dankesbrief, manchmal ein Teddybär. Oder ein Brief im Namen des Gesundheitsministeriums mit angeblichen Corona-Hinweisen. Und immer dabei: ein USB-Gerät. Sobald jemand es ansteckte, meldete sich das Gerät beim Computer nicht als Speicherstick, sondern als Tastatur. Es öffnete über die Tastenkombination Windows und R den Ausführen-Dialog, tippte einen PowerShell-Befehl und lud Schadsoftware nach. Später wurde daraus Ransomware. Das FBI betonte ausdrücklich: Selbst wenn Unternehmen die Nutzung von USB-Speichermedien gesperrt hatten, funktionierte der Angriff, weil das Gerät sich als Tastatur ausgab.

Wie kann ein Stick tippen? Die Idee ist so einfach wie wirkungsvoll. Jede USB-Tastatur ist ein kleiner Computer. Sie sagt dem Betriebssystem: Ich bin ein Eingabegerät der Klasse Tastatur. Und dann sendet sie Tastendrücke. Das Betriebssystem prüft nicht, ob da wirklich ein Mensch sitzt. Es fragt auch nicht, ob der Absender ein Stick ist. Es macht einfach, was die Tastatur sagt. Ein Rubber Ducky, wie der bekannteste Vertreter dieser Werkzeuge heißt, ist ein USB-Stick mit einem Mikrocontroller, der genau das tut. Hak5 hat die Technik im Jahr 2010 vorgestellt. Statt Speicher zu simulieren, spielt er vorprogrammierte Tastendrücke ab. Die Sprache dafür heißt Ducky Script. Sie ist überraschend simpel: Delay pausiert, String tippt einen Text, Enter drückt die Eingabetaste.

Und jetzt kommt der Punkt, der es für Sicherheitsexperten so spannend und für Angreifer so gefährlich macht: Es gibt keine Schadsoftware, die man scannen könnte. Aus Sicht des Rechners sitzt einfach jemand an der Tastatur, der sehr schnell tippt. Virenschutz, der Dateien untersucht, sieht hier oft nichts. Der Angriff lebt von einer uralten Annahme: Was eingesteckt wird, ist harmlos. Und er braucht nur eine offene Sitzung. Ist der Bildschirm gesperrt, kommen die Tastendrücke nicht im Desktop an – jedenfalls nicht in der normalen Angriffsform. Deshalb ist die wichtigste Gegenmaßnahme so banal wie wirksam: Bildschirm sperren, sobald du weggehst.

Kommen wir zum Praxisblock. Und weil wir hier nichts Illegales wollen, bauen wir uns harmlose Streiche, die sich super als Demo eignen. Unsere drei Payloads: Erstens ein Gruß in Notepad. Zweitens fünfundzwanzig harmlose Webseiten in fünfundzwanzig Tabs. Und drittens ein Neustart mit dreißig Sekunden Vorwarnung. Alles drei ist kein Hacking im Hollywood-Sinn, und genau das ist der Aha-Effekt: Es ist einfach eine Tastatur, die tippt. Du brauchst dafür einen Rubber Ducky, einen Windows-Testrechner oder eine eigene VM und die Dateien aus dem Materialordner. In Payload Studio stellst du die Sprache auf Deutsch, damit Sonderzeichen passen. Dann kopierst du den ersten Payload, klickst auf Generate Payload, lädst die Datei als inject.bin auf den Ducky und steckst ihn an deinen Testrechner. Innerhalb weniger Sekunden öffnet sich Notepad und tippt einen Gruß. Danach nimmst du den Payload mit den fünfundzwanzig Tabs. Und den Neustart testest du natürlich nur in deiner eigenen VM und mit einem Neustartbefehl, der dir Zeit zum Abbrechen lässt.

Die genaue Schritt-für-Schritt-Anleitung steht wie immer in den Shownotes, inklusive der Stolperfallen mit Tastaturlayout und Dateinamen.

Drei Merksätze. Erstens: Ein USB-Stick ist nicht immer ein Speichermedium. Er kann eine Tastatur sein. Zweitens: Der Sperrbildschirm ist deine erste Firewall gegen physische Angriffe. Drittens: Ein Trick, der beeindruckt, ist noch lange keine Erlaubnis. Steck solche Geräte nur an deine eigenen Geräte oder an Geräte, deren Besitzer ausdrücklich zugestimmt haben. Auf dem Rechner eines anderen ohne Erlaubnis herumzutippen, kann nach Paragraf 303a Strafgesetzbuch eine Datenveränderung sein – und ein erzwungener Neustart kann ungespeicherte Arbeit vernichten. Auch bei Freunden gilt: erst fragen, dann staunen lassen.

In der nächsten Bonusfolge zeigen wir dir, wie du dir deinen eigenen kleinen Rubber Ducky baust: mit einem Raspberry Pi Pico für ein paar Euro, CircuitPython und ein paar Zeilen Code. Bis dahin: Sperrbildschirm an, Staunen erlaubt.

---

## Shownotes & How-to: Drei harmlose Ducky-Scripts mit dem Rubber Ducky

**Ziel:** Du schreibst drei Ducky-Scripts, kompilierst sie in Payload Studio und testest sie im eigenen Labor: einen Gruß in Notepad, 25 harmlose Browser-Tabs und einen Neustart mit 30 Sekunden Vorwarnung.

**Voraussetzungen:** USB Rubber Ducky (Mark II von 2022 oder neuer; bei älteren Modellen funktioniert das Aufspielen über microSD), Windows-Testrechner oder eigene Windows-VM (z. B. aus Folge 01), Browser mit Internetzugang, 45–60 Minuten.

**Zeit:** 45–60 Minuten.

**Sicherheitsregel:** Teste ausschließlich an deinen eigenen Geräten oder mit ausdrücklicher Erlaubnis des Besitzers – niemals an Arbeits-, Schul- oder fremden Rechnern. Den Neustart-Payload testest du nur in deiner eigenen VM oder auf deinem eigenen Testrechner und speicherst vorher alles. Ein erzwungener Neustart kann ungespeicherte Daten vernichten.

### Schritt 1: Testrechner und Payload Studio vorbereiten

1. Nimm deinen eigenen Windows-PC oder besser eine eigene Windows-VM (VirtualBox aus Folge 01). Auf dem Testrechner muss ein Browser als Standardbrowser eingerichtet sein, damit die Tabs später aufgehen.
2. Öffne <https://payloadstudio.hak5.org> in Chrome oder Edge. Die kostenlose Community Edition reicht für diese Übung.
3. Stelle die Tastatursprache ein: **Settings → Compiler Settings → DUCKY_LANG → Language → German (de)**. Der Standard ist US-Englisch. Die Sprachdatei bestimmt, welche Tastendrücke der Ducky für Zeichen wie `/`, `:` oder `"` sendet.
4. Lege ein neues leeres Projekt an. Alle drei Payloads liegen auch als Dateien unter `material/rubberducky/`.

### Schritt 2: Payload 1 – Hallo aus Notepad

1. Öffne `material/rubberducky/01-hallo-notepad.txt` und kopiere den Inhalt in den Editor von Payload Studio:

```text
REM 01 - Hallo aus Notepad (harmlos)
REM Nur auf eigenen Geraeten oder mit ausdruecklicher Erlaubnis.
DELAY 2000
WINDOWS r
DELAY 800
STRING notepad
ENTER
DELAY 1500
STRING Hallo, ich bin ein kleiner USB Stift.
```

   So funktioniert es: `DELAY 2000` wartet zwei Sekunden. `WINDOWS r` öffnet den Ausführen-Dialog. `STRING notepad` tippt `notepad`, `ENTER` startet das Programm. Nach eineinhalb Sekunden tippt `STRING` den Gruß in das Notepad-Fenster.

2. Klicke auf **Generate Payload**. In der Konsole sollte kein Fehler stehen. Lade die erzeugte Datei herunter und nenne sie **`inject.bin`** – genau so. Wenn Windows Dateiendungen ausblendet, hänge nicht noch einmal `.bin` an, sonst heißt die Datei `inject.bin.bin`.
3. **Ducky armieren:** Stecke den Ducky an deinen Testrechner. Ist noch kein Payload installiert, erscheint er als USB-Laufwerk **DUCKY**. Steckt schon ein Payload darauf, läuft es beim Einstecken kurz an; drücke dann nach dem Einstecken einmal die Taste am Ducky, um es abzubrechen und in den Arming-Modus zu wechseln. **Nicht beim Einstecken halten** – das bringt den Ducky in den DFU-Modus statt in den Arming-Modus. Bei älteren Modellen kopierst du die `inject.bin` über einen Kartenleser auf die microSD-Karte.
4. Kopiere `inject.bin` in das Wurzelverzeichnis von **DUCKY** und ersetze die vorhandene Datei. Entferne das Laufwerk sicher und ziehe den Ducky ab.
5. **Testen:** Achte darauf, dass der Desktop deines Testrechners entsperrt ist. Stecke den Ducky ein und warte. Nach wenigen Sekunden öffnet sich Notepad und der Gruß wird getippt. Ziehe den Ducky danach wieder ab.
6. **Falls nichts passiert:** Erhöhe den ersten `DELAY` auf `3000` oder `4000` (langsame Rechner brauchen länger für die Geräteerkennung). Prüfe, ob die Datei wirklich `inject.bin` heißt, im Wurzelverzeichnis liegt und `DUCKY_LANG` auf `de` steht.

### Schritt 3: Payload 2 – 25 Tabs, 25 harmlose Seiten

1. Öffne `material/rubberducky/02-25-tabs.txt`. Der Payload wiederholt 25-mal denselben Block, jeweils mit einer anderen harmlosen Domain:

```text
DELAY 2000
WINDOWS r
DELAY 800
STRING example.com
ENTER
DELAY 1300
```

   Die vollständige Liste in der Datei: `example.com`, `example.org`, `example.net`, `iana.org`, `icann.org`, `wikipedia.org`, `wikimedia.org`, `wikisource.org`, `wikibooks.org`, `archive.org`, `gutenberg.org`, `openstreetmap.org`, `debian.org`, `ubuntu.com`, `archlinux.org`, `kernel.org`, `arduino.cc`, `github.com`, `stackoverflow.com`, `askubuntu.com`, `duckduckgo.com`, `ecosia.org`, `bsi.bund.de`, `bundestag.de`, `tagesschau.de`.

2. Kopiere den gesamten Dateiinhalt in ein neues Projekt in Payload Studio, klicke auf **Generate Payload** und lade `inject.bin` herunter. Kopiere die Datei wie in Schritt 2 auf den Ducky.
3. Stecke den Ducky an deinen entsperrten Testrechner. Jetzt passiert Folgendes: Windows + R öffnet den Ausführen-Dialog, der Ducky tippt die Domain und drückt Enter. Der Standardbrowser öffnet die Seite in einem Tab. Danach beginnt der nächste Block. Nach etwa einer Minute sollten 25 Tabs offen sein – je nach Browser und Einstellungen in einem oder mehreren Fenstern. Die letzte Seite ist `tagesschau.de`.
4. Schließe die Tabs danach wieder. Tipp: Wenn du erst einmal klein testen willst, nimm nur die ersten drei Blöcke in dein Projekt und erhöhe die Anzahl danach.

**Warum das so gebaut ist:** Die Domains bestehen nur aus Buchstaben und Punkten. Diese Zeichen liegen auf deutscher und US-Tastatur an derselben Stelle. So funktioniert der Payload unabhängig von der Sprachdatei. Zeichen wie `:` oder `/` in einer langen PowerShell-Zeile wären auf einer deutschen Tastatur mit US-Sprachdatei dagegen schnell vertippt.

### Schritt 4: Payload 3 – Neustart mit 30 Sekunden Vorwarnung

1. Öffne `material/rubberducky/03-neustart-countdown.txt`:

```text
REM 03 - Neustart mit 30 Sekunden Vorwarnung (nur eigene VM / eigener PC!)
DELAY 2000
WINDOWS r
DELAY 800
STRING shutdown /r /t 30
ENTER
```

2. Kompiliere den Payload, kopiere `inject.bin` auf den Ducky und teste ihn **nur in deiner eigenen VM oder auf deinem eigenen Testrechner**. Speichere vorher alles.
3. Beim Einstecken öffnet sich der Ausführen-Dialog und Windows führt `shutdown /r /t 30` aus: Der Rechner startet in 30 Sekunden neu. Du hast also Zeit, den Neustart abzubrechen: Drücke `Windows + R`, tippe `shutdown /a` und drücke Enter.
4. **Wichtig:** Sobald `/t` größer als 0 ist, schließt Windows Anwendungen ohne Rückfrage – ungespeicherte Arbeit kann verloren gehen. Deshalb ist das ein reiner Demo-Payload für deine VM. `shutdown /r /t 0` würde sofort neu starten; das ist als Scherz auf fremden Geräten komplett tabu. `shutdown -r -t 30` mit Bindestrichen funktioniert übrigens genauso.

### Schritt 5: Dein erster eigener Payload

Ändere den Gruß in `01-hallo-notepad.txt` oder baue dir eine eigene Variante:

- Eigenen Text statt des Grußes einsetzen (Buchstaben, Ziffern, Leerzeichen, Komma und Punkt funktionieren auf beiden Layouts; bei Umlauten muss `DUCKY_LANG` auf `de` stehen).
- Die Wartezeiten anpassen: `DELAY 500` heißt eine halbe Sekunde.
- Eine eigene Liste mit 5 oder 10 Lieblingsseiten bauen – nur Domains aus Buchstaben und Punkten, keine Sonderzeichen.
- Andere harmlose Apps über den Ausführen-Dialog öffnen, zum Beispiel `calc` für den Taschenrechner.
- Eine kleine Pause am Ende einbauen, bevor der nächste Block beginnt.

Die vollständige Befehlssammlung findest du in der Hak5-DuckyScript-Referenz (siehe Quellen). Halte dich an harmlose Demos: keine Löschbefehle, keine Passwortabfragen, keine Änderungen an fremden Einstellungen.

### Schritt 6: Gegenprobe – der Sperrbildschirm

1. Sperre deinen Testrechner mit `Windows + L` (oder in der VM über das Startmenü).
2. Stecke einen beliebigen der drei Ducky-Payloads ein und warte 15 Sekunden.
3. Ergebnis: Es passiert nichts – kein Notepad, keine neuen Tabs, kein Neustart. Die Tastendrücke kommen nicht in deiner entsperrten Desktop-Sitzung an. Ziehe den Ducky ab und entsperre den Rechner wieder.

Das ist die wichtigste Lektion dieser Folge: **Ein gesperrter Bildschirm schützt vor HID-Tastatur-Angriffen.** Weitere Schutzmaßnahmen:

- Rechner beim Verlassen immer sperren – auch für kurze Wege im Büro.
- Keine gefundenen oder geschenkten USB-Sticks an eigene oder Firmenrechner stecken, sondern im Zweifel der IT geben.
- In Unternehmen: nur bekannte USB-Geräte zulassen (Whitelisting von Hardware-IDs für Tastaturen und Wechselmedien), Device Control von Microsoft Defender, Gruppenrichtlinien zur Geräteinstallation, nicht benötigte USB-Ports deaktivieren oder physisch blockieren.
- Unter Linux: USBGuard einsetzen.
- Den Gerätetyp beachten: Schon das Sperren von USB-Speicher reicht nicht, weil der Ducky als Tastatur erkannt wird.
- Aufmerksam werden, wenn plötzlich eine neue Tastatur auftaucht oder ein Rechner Befehle ausführt, die niemand eingegeben hat. Dann sofort informieren und das Gerät abziehen.

**Erfolgskontrolle:** Alle drei Payloads sind kompiliert und getestet: Notepad öffnet sich und tippt den Gruß, 25 Tabs gehen auf (die letzte Seite ist `tagesschau.de`), der Countdown erscheint und lässt sich mit `shutdown /a` abbrechen. Ein gesperrter Bildschirm blockiert den Payload. Du hast außerdem einen eigenen Text oder eine eigene Domain-Liste ausprobiert.

**Sicherheitsregel:** Bleib bei harmlosen Demos auf eigenen Geräten. Zeigst du den Trick Freunden, frag vorher ausdrücklich und tippe nicht heimlich auf deren Rechnern: Ein Streich mit 25 Tabs ist schnell verziehen, ein unangekündigter Neustart kann echte Arbeit zerstören, und ohne Erlaubnis hört der Spaß strafrechtlich auf.

---

## Quellen

- FBI FLASH: „FIN7 Cyber Actors Target US Businesses Through USB Keystroke Injection Attacks“ (6. Januar 2022, via WaterISAC) – <https://www.waterisac.org/wp-content/uploads/2022/01/MU-000160-MW-1-b5c.pdf>
- BleepingComputer: „FBI: Hackers use BadUSB to target defense firms with ransomware“ (7. Januar 2022) – <https://www.bleepingcomputer.com/news/security/fbi-hackers-use-badusb-to-target-defense-firms-with-ransomware/>
- BleepingComputer: „FBI: Hackers Sending Malicious USB Drives & Teddy Bears via USPS“ (27. März 2020) – <https://www.bleepingcomputer.com/news/security/fbi-hackers-sending-malicious-usb-drives-and-teddy-bears-via-usps/>
- Hak5: „USB Rubber Ducky“ (Offizielle Dokumentation) – <https://docs.hak5.org/hak5-usb-rubber-ducky/>
- Hak5: „DuckyScript™ Quick Reference“ – <https://documentation.hak5.org/hak5-usb-rubber-ducky/duckyscript-tm-quick-reference>
- Hak5: „Payload Studio“ – <https://payloadstudio.hak5.org/>
- Hak5: „Payload Studio – Getting Started“ – <https://documentation.hak5.org/payload-studio/getting-started/getting-started>
- Wikipedia: „BadUSB“ – <https://en.wikipedia.org/wiki/BadUSB>
- Ars Technica: „This thumbdrive hacks computers. ‚BadUSB‘ exploit makes devices turn ‚evil‘“ (31. Juli 2014) – <https://arstechnica.com/information-technology/2014/07/this-thumbdrive-hacks-computers-badusb-exploit-makes-devices-turn-evil/>
- Microsoft Learn: „shutdown“ (Windows-Befehl) – <https://learn.microsoft.com/en-us/windows-server/administration/windows-commands/shutdown>
- Microsoft Learn: „Device control policies in Microsoft Defender for Endpoint“ – <https://learn.microsoft.com/en-us/defender-endpoint/device-control-policies>
- BSI: „IT-Sicherheit am Arbeitsplatz“ – <https://www.bsi.bund.de/DE/Themen/Verbraucherinnen-und-Verbraucher/Cyber-Sicherheitslage/Methoden-der-Cyber-Kriminalitaet/Social-Engineering/IT-Sicherheit-am-Arbeitsplatz/it-sicherheit-am-arbeitsplatz.html>
- USBGuard: „USBGuard – Software framework for implementing USB device authorization policies“ – <https://usbguard.github.io/>
- Strafgesetzbuch, insbesondere §§ 202a–202c, 303a, 303b – <https://www.gesetze-im-internet.de/stgb/>
