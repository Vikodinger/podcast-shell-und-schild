# Shell & Schild – Hacking von Grund auf

Ein Lern-Podcast für Menschen mit Bürojob, die verstehen wollen, wie Hacker wirklich denken – und wie man sich mit einfachen Mitteln schützt.

**Erzählerstimme:** „Der Hacker von nebenan“ – eine Stilfigur, die aus Sicht eines langjährigen Sicherheitspraktikers spricht. Die Figur ist fiktiv; alle Fallgeschichten sind reale, öffentlich dokumentierte Vorfälle und unten verlinkt. Es werden keine illegalen Handlungen angeleitet. Alle praktischen Übungen finden ausschließlich im eigenen Labor oder auf ausdrücklich dafür vorgesehenen Übungsplattformen statt.

## Was ist drin?

- **12 Folgen** mit echtem Fall, Übertragung in den Büroalltag, Merksätzen und je einem Praxisblock.
- **Audiofassung** jeder Folge als MP3 in `audio/` (deutsche Männerstimme, ca. 5–6 Minuten pro Folge, insgesamt ca. 70 Minuten).
- **Offline-Player:** `index.html` im Browser öffnen – alle Folgen mit Audio, Shownotes und How-to an einem Ort. Zusätzlich `playlist.m3u` für Musikplayer.
- **Shownotes mit How-to** in jeder Folgendatei: Aufgabe, Voraussetzungen, Schritt-für-Schritt-Anleitung, Erfolgskontrolle und Sicherheitsregel.
- **Quellen** pro Folge und gesammelt in [quellen.md](quellen.md).
- **Material** für die Übungen in `material/`.

## Folgenübersicht

| Folge | Titel | Echter Fall | Praxisaufgabe |
|---|---|---|---|
| 01 | Der Hacker, der aus dem Gefängnis kam | Kevin Mitnick | Erstes Hacking-Labor einrichten |
| 02 | Als das Telefonbuch des Internets ausfiel | Dyn/Mirai, 2016 | Eigenen Netzwerkverkehr mit Wireshark lesen |
| 03 | Der Student, der das Internet lahmlegte | Morris Worm, 1988 | OverTheWire Bandit, Level 0–10 |
| 04 | Eine Zeile Code und die Welt brennt | Log4Shell, 2021 | Mini-Portscanner und Log-Analyse in Python |
| 05 | Der Schlüssel lag im Quellcode | Uber-Datenleck, 2016 | Zwei Labor-VMs mit Nmap aufklären |
| 06 | Der Patch, der nicht installiert wurde | Equifax, 2017 | Zwei PortSwigger-Labs lösen |
| 07 | Ein alter VPN-Zugang und fünf Tage ohne Sprit | Colonial Pipeline, 2021 | ARP-Spoofing in einer Capture erkennen |
| 08 | Das Steuerprogramm-Update, das Firmen löschte | NotPetya, 2017 | Kleine Active-Directory-Domäne aufbauen |
| 09 | Der Fehler, der in fast jedem Server steckte | Heartbleed, 2014 | Geführte Übungsmaschine + Kurzreport schreiben |
| 10 | Im Chatraum der Erpresser | Conti-Leaks, 2022 | Vorfall mit MITRE ATT&CK zerlegen |
| 11 | Der Angriff, den der Angegriffene selbst entdeckte | SolarWinds, 2020 | Debian-Server härten und SSH-Log auswerten |
| 12 | Der Mann, der WannaCry stoppte – und was danach kam | Marcus Hutchins | 12-Monats-Lernplan und Portfolio anlegen |

## Ordnerstruktur

```
podcast-shell-und-schild/
├─ README.md
├─ quellen.md
├─ index.html              ← Offline-Player (Audio, Shownotes, How-to)
├─ playlist.m3u
├─ folgen/
│  ├─ folge-01-...md
│  └─ ...
├─ audio/
│  ├─ folge-01.mp3
│  └─ ...
├─ material/
│  ├─ folge-04-access.log
│  └─ folge-07-arp-spoofing.pcap
└─ werkzeuge/
   ├─ erzeuge_audio.py     ← MP3s aus den Audio-Skripten erzeugen
   ├─ erstelle_arp_pcap.py ← Übungs-Capture reproduzierbar erzeugen
   └─ baue_player.py       ← index.html neu bauen
```

Jede Folgendatei hat denselben Aufbau:

1. **Kopfzeile** mit Thema, echtem Fall, Praxisaufgabe und geschätzter Audiolänge
2. **Audio-Skript** – genau der Text, der gesprochen wird
3. **Shownotes & How-to** – die ausführliche Schritt-für-Schritt-Anleitung
4. **Quellen** – Links zu den verwendeten Veröffentlichungen

## Audio neu erzeugen

Voraussetzung: Python und `edge-tts` (`python -m pip install --user edge-tts`). Das Skript liest aus jeder Folgendatei den Abschnitt `## Audio-Skript` und erzeugt eine MP3:

```powershell
python werkzeuge/erzeuge_audio.py
```

Die Stimme lässt sich in `werkzeuge/erzeuge_audio.py` ändern (Standard: `de-DE-ChristophNeural`, Rate `-5%`, Pitch `-2Hz`). Einzelne Folgen erzeugst du mit `python werkzeuge/erzeuge_audio.py --nur 05`. Nach Änderungen an Folgen oder Audio baust du den Offline-Player neu:

```powershell
python -m pip install --user markdown mutagen
python werkzeuge/baue_player.py
```

## Wichtig für alle Übungen

- **Nur eigene Systeme oder ausdrücklich freigegebene Übungsziele testen.** Der Bundestag, die Firma nebenan oder der Nachbar sind keine Übungsziele.
- In Deutschland sind unter anderem §§ 202a–202c, 303a und 303b StGB sowie weitere Vorschriften einschlägig. Ein „nur mal schauen“ kann strafbar sein.
- Übungsplattformen wie TryHackMe, Hack The Box und PortSwigger Web Security Academy sind rechtlich dafür vorgesehen, dass du ihre Labore angreifst. Alles andere braucht eine schriftliche Erlaubnis.
- In den Labs keine echten Zugangsdaten, keine fremden Daten und keine Flag-Werte veröffentlichen.
- Die Fallsammlung dient dem Verständnis und der Verteidigung. Für die Angriffstechniken werden keine Schadwerkzeuge oder Exploit-Rezepte bereitgestellt.

## Hinweis zu echtem Audio

Die MP3s werden per Text-to-Speech erzeugt. Für eine professionell produzierte Folge kann derselbe Text als Sprechvorlage dienen; die Skripte sind bewusst in natürlicher Sprache geschrieben.
