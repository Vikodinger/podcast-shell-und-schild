# Folge 04 – Eine Zeile Code und die Welt brennt

**Thema:** Programmieren, Automatisieren und Abhängigkeiten  
**Echter Fall:** Log4Shell (CVE-2021-44228), Dezember 2021  
**Praxisaufgabe:** Einen Mini-Portscanner und einen einfachen Log-Analysator in Python schreiben  
**Audio:** ca. 5–6 Minuten

---

## Audio-Skript

Stell dir vor, in eurem Büro gibt es einen Kaffeeautomaten. Nicht irgendeinen, sondern ein Modell, das in fast jedem Bürogebäude der Welt steht. Eines Morgens stellt sich heraus: In der Steuerung dieses Automaten ist ein Fehler. Jemand kann von außen eine Nachricht schicken, die den Automaten dazu bringt, alles zu tun, was der Absender will. Kaffee kochen, Türen öffnen, die Kasse leeren. Und jetzt das Schlimme: Niemand in deiner Firma weiß, dass der Automat in eurem System hängt. Du hast ihn nicht gekauft. Du hast ein anderes Gerät gekauft, in dem zufällig dieselbe Steuerung verbaut ist.

Genau so ähnlich war es im Dezember 2021 mit Log4Shell. Log4j ist eine sogenannte Bibliothek für Java-Programme. Eine Bibliothek ist wie ein fertiges Bauteil: Du musst nicht selbst schreiben, wie man eine Nachricht protokolliert, du nimmst einfach ein fertiges Stück Code. Log4j war extrem verbreitet. Große Unternehmen, Behörden, Spiele wie Minecraft, Clouds, Anwendungen – überall steckte dieses Stück Code drin.

Die Schwachstelle heißt CVE-2021-44228 und bekam die höchste Schwerebewertung: CVSS 10 von 10. Im Kern ging es darum, dass Log4j bestimmte Zeichenfolgen in protokollierten Texten als besondere Anweisung interpretiert hat. Ein Angreifer konnte über eine Eingabe, die irgendwo geloggt wurde – etwa einen Benutzernamen, einen Suchbegriff oder einen HTTP-Header – Code auf dem Server ausführen lassen. Das ist so, als würdest du in ein Gästebuch schreiben: „Bitte lösche sofort alle Akten“ – und der Hausmeister liest das und macht es. Nur eben mit Programmcode.

Entdeckt wurde das Problem nicht von einem großen Konzern, sondern von Chen Zhaojun von Alibaba Cloud, der es im November 2021 vertraulich an das Apache-Projekt meldete. Am 9. und 10. Dezember wurde die Öffentlichkeit informiert und ein Update veröffentlicht. Was dann passierte, war ein Wettlauf: Innerhalb weniger Tage begannen Angreifer weltweit, nach verwundbaren Servern zu suchen. Sicherheitsforscher beobachteten, wie versucht wurde, Kryptominer, Webshells und andere Schadsoftware zu installieren. Für Verteidiger begann eine der hektischsten Wochen seit Jahren: erst herausfinden, wo Log4j überhaupt eingesetzt wird, dann patchen, dann prüfen, ob man schon angegriffen wurde.

Warum erzähle ich dir das? Weil es zeigt, wie modernes Programmieren funktioniert – und wo die Gefahr liegt. Kaum jemand schreibt heute noch alles selbst. Du baust ein Bürogebäude nicht aus selbst gesägten Ziegeln, sondern kaufst Fenster, Türen, Elektrik und Sanitär von verschiedenen Herstellern. Wenn ein Hersteller bei einem Bauteil einen Fehler macht, steckt der Fehler plötzlich in tausenden Gebäuden. In der Software nennt man das Lieferkette, Supply Chain.

Für dich als Büromensch heißt das: Wenn dein Arbeitgeber eine Software nutzt, ist die Frage „Ist die Software sicher?“ viel zu einfach. Die bessere Frage ist: „Welche Bauteile stecken darin, wer pflegt sie, und wie schnell können wir ein Update einspielen?“ Und für dich persönlich: Wenn du programmieren lernst, lernst du nicht nur, wie man etwas baut. Du lernst, wie man Fehler findet, bevor sie jemand anderes findet.

Damit kommen wir zum Praxisblock. Zwei kleine Aufgaben. Erste Aufgabe: Schreibe in Python einen Mini-Portscanner, der nur deinen eigenen Rechner prüft. Er soll testen, ob auf den Ports 22, 80, 443 und 8080 jemand zuhört. Danach startest du mit einem Einzeiler einen kleinen Webserver auf Port 8080 und schaust, ob dein Scanner ihn findet. Zweite Aufgabe: Schreibe ein kleines Skript, das eine Server-Logdatei liest und zählt, wie oft jede Statusnummer vorkommt – also wie viele Antworten mit 200, 404 oder 500 es gab. Das ist genau die Art von Automatisierung, die dir später bei der Auswertung von Angriffen hilft. Den Code und die Beispiel-Logdatei findest du in den Shownotes und im Materialordner.

Drei Merksätze: Erstens, moderne Software ist zusammengesteckt, nicht selbst gebaut. Zweitens, eine einzelne Schwachstelle in einer weit verbreiteten Bibliothek kann Millionen Systeme betreffen. Drittens, wer programmieren kann, kann wiederkehrende Aufgaben automatisieren – und genau das machen Angreifer auch.

In der nächsten Folge geht es um ein Datenleck bei Uber. Zwei Leute haben im Jahr 2016 nicht die Firewall durchbrochen und kein Passwort geraten. Sie sind an ein internes GitHub-Repository von Uber gelangt, in dem Zugangsdaten für den Amazon-Speicher lagen. Und was dann passierte, ist fast noch unglaublicher als der Einbruch selbst.

---

## Shownotes & How-to: Mini-Portscanner und Log-Analyse in Python

**Ziel:** Du schreibst zwei kleine, nützliche Python-Programme und verstehst die Grundidee von Automatisierung.

**Voraussetzungen:** Deine Linux-VM (oder Python 3 auf jedem System), ein Terminal.

**Zeit:** 30–45 Minuten.

**Sicherheitsregel:** Der Portscanner darf ausschließlich `127.0.0.1` (deinen eigenen Rechner) oder eine eigene Labor-VM scannen. Niemals öffentliche IP-Adressen oder fremde Geräte.

### Aufgabe 1: Mini-Portscanner

Lege die Datei `portscan.py` an:

```python
import socket

# Nur die eigene Loopback-Adresse scannen!
host = "127.0.0.1"
ports = [22, 80, 443, 8080]

for port in ports:
    s = socket.socket(socket.AF_INET, socket.SOCK_STREAM)
    s.settimeout(0.3)
    result = s.connect_ex((host, port))
    if result == 0:
        print(f"Port {port}: offen")
    else:
        print(f"Port {port}: geschlossen oder gefiltert")
    s.close()
```

1. In einem zweiten Terminal einen Testserver starten:

```bash
mkdir -p /tmp/webserver && echo "Hallo aus dem Labor" > /tmp/webserver/index.html
python3 -m http.server 8080 --directory /tmp/webserver
```

2. Im ersten Terminal den Scanner ausführen:

```bash
python3 portscan.py
```

3. Erwartung: Port 8080 wird als offen gemeldet. Die anderen Ports hängen davon ab, ob in deiner VM Dienste wie SSH laufen.

4. Experiment: Beende den Testserver mit `Strg + C` und starte den Scanner erneut. Port 8080 muss jetzt geschlossen sein.

**Was passiert hier?** `socket.connect_ex()` versucht eine TCP-Verbindung aufzubauen. Rückgabewert `0` bedeutet: Jemand hat die Verbindung angenommen. Alles andere heißt: kein Dienst, keine Antwort oder blockiert.

### Aufgabe 2: Log-Analyse

Eine Beispiel-Logdatei liegt im Materialordner unter `material/folge-04-access.log`. Sie enthält sechs Zeilen; du kannst sie auch selbst anlegen:

```text
192.168.56.10 - - [22/Dec/2026:10:00:01 +0100] "GET /index.html HTTP/1.1" 200 512
192.168.56.11 - - [22/Dec/2026:10:00:04 +0100] "GET /admin HTTP/1.1" 404 153
192.168.56.11 - - [22/Dec/2026:10:00:05 +0100] "POST /login HTTP/1.1" 200 1024
192.168.56.12 - - [22/Dec/2026:10:00:09 +0100] "GET /index.html HTTP/1.1" 200 512
192.168.56.13 - - [22/Dec/2026:10:00:15 +0100] "GET /kontakt HTTP/1.1" 404 150
192.168.56.14 - - [22/Dec/2026:10:00:20 +0100] "GET /index.html HTTP/1.1" 200 512
```

Lege `logcount.py` an:

```python
from collections import Counter

status_counts = Counter()

with open("material/folge-04-access.log", encoding="utf-8") as f:
    for line in f:
        teile = line.split()
        if len(teile) >= 9:
            status_counts[teile[8]] += 1

for status, anzahl in sorted(status_counts.items()):
    print(f"Status {status}: {anzahl} Treffer")
```

Lege `logcount.py` im Podcast-Ordner (neben `material/`) ab und starte es von dort:

```bash
python3 logcount.py
```

Erwartete Ausgabe:

```text
Status 200: 4 Treffer
Status 404: 2 Treffer
```

**Erfolgskontrolle:** Der Scanner findet deinen Testserver auf Port 8080, und das Log-Skript zählt die Statusnummern korrekt.

**Weiterdenken:** Überlege, wie ein Angreifer viele fehlgeschlagene Logins in so einem Log erkennen würde (viele `401` oder `403` von derselben IP in kurzer Zeit). Genau darum geht es in Folge 11.

---

## Quellen

- CISA: „Apache Releases Log4j Version 2.15.0 to Address Critical RCE Vulnerability Under Exploitation“ (10. Dezember 2021) – <https://www.cisa.gov/uscert/ncas/current-activity/2021/12/10/apache-releases-log4j-version-2150-address-critical-rce>
- CISA: „Mitigating Log4Shell and Other Log4j-Related Vulnerabilities“ (AA21-356A) – <https://www.cisa.gov/news-events/cybersecurity-advisories/aa21-356a>
- NIST NVD: CVE-2021-44228 – <https://nvd.nist.gov/vuln/detail/CVE-2021-44228>
- Wikipedia: „Log4Shell“ – <https://en.wikipedia.org/wiki/Log4Shell>
- Apache Logging Services: Security-Advisories – <https://logging.apache.org/security.html>
