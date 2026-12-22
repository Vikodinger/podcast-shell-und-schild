# Folge 12 – Der Mann, der WannaCry stoppte – und was danach kam

**Thema:** Karriere, Verantwortung und ein 12-Monats-Plan  
**Echter Fall:** Marcus Hutchins („MalwareTech“) und WannaCry, 2017–2019  
**Praxisaufgabe:** Einen 12-Monats-Lernplan und ein Lernportfolio in Git anlegen  
**Audio:** ca. 6 Minuten

---

## Audio-Skript

Zum Schluss erzähle ich dir eine Geschichte, die sich anfühlt wie ein Film – und die gleichzeitig die wichtigste Lektion dieses Podcasts enthält. Sie handelt von einem jungen Briten namens Marcus Hutchins, der unter dem Namen MalwareTech bekannt wurde. Im Mai 2017 war er einer der Menschen, die dabei halfen, eine der schlimmsten Ransomware-Attacken der Geschichte zu stoppen. Und trotzdem stand er nur wenige Monate später vor einem US-Gericht.

Am 12. Mai 2017 begann WannaCry, sich wie ein Lauffeuer zu verbreiten. Die Schadsoftware nutzte eine Sicherheitslücke in Windows aus, die als EternalBlue bekannt wurde. Innerhalb weniger Stunden befielen die Angreifer nach Schätzungen rund 200.000 Computer in etwa 150 Ländern. Besonders hart traf es das britische Gesundheitssystem NHS: Krankenhäuser mussten Operationen verschieben, weil Computer und Termine nicht mehr erreichbar waren. Auch in Deutschland, Russland, China und vielen anderen Ländern waren Firmen und Behörden betroffen.

Hutchins war damals Sicherheitsforscher und analysierte eine Probe der Schadsoftware. Dabei fiel ihm etwas auf: WannaCry enthielt eine fest eingebaute Internetadresse. Der Code versuchte, eine Verbindung zu dieser Domain herzustellen. War die Domain erreichbar, beendete sich die Schadsoftware offenbar selbst – wie ein Schalter, den die Angreifer eingebaut hatten, um die Ausbreitung notfalls stoppen zu können. Die Domain war damals aber nicht registriert. Hutchins registrierte sie kurzerhand für ein paar Dollar. Plötzlich war der Schalter aktiv, und die weitere Ausbreitung von WannaCry wurde deutlich gebremst. Diese Adresse wurde als „Kill Switch“ bekannt.

Für viele war Hutchins damit ein Held. Doch im August 2017 wurde er am Flughafen von Las Vegas vom FBI verhaftet, kurz nach der Sicherheitskonferenz Def Con. Der Vorwurf: Er hatte Jahre zuvor Malware geschrieben und verbreitet – genauer gesagt den Banking-Trojaner Kronos und ein weiteres Schadprogramm namens UPAS Kit. Im April 2019 bekannte er sich in zwei Anklagepunkten schuldig. Im Juli 2019 verurteilte ihn ein US-Gericht zu einer bereits verbüßten Haftstrafe und einem Jahr Bewährung unter Aufsicht. Ein Gefängnisaufenthalt darüber hinaus blieb ihm erspart.

Was soll man aus dieser Geschichte mitnehmen? Ich sehe drei Dinge. Erstens: Fähigkeiten sind neutral, aber Taten haben Folgen. Hutchins konnte Malware analysieren, weil er zuvor genau verstanden hatte, wie Malware gebaut wird. Diese Fähigkeit hat 2017 geholfen, großen Schaden zu begrenzen. Aber dieselben Fähigkeiten hatten ihn Jahre zuvor auf die falsche Seite gebracht. Der Unterschied lag nicht im Können, sondern in der Entscheidung, wofür er sie einsetzte.

Zweitens: Ein späterer guter Beitrag löscht frühere Taten nicht aus. Hutchins wurde nicht dafür bestraft, dass er WannaCry gestoppt hat. Er wurde für das bestraft, was er vorher getan hatte. Das ist wichtig: Es gibt keine „Helden-Bonuskarte“, die dich von Verantwortung befreit. Umgekehrt gilt aber auch: Ein Fehler in der Vergangenheit bedeutet nicht, dass dein Leben vorbei ist. Hutchins hat seine Verantwortung anerkannt, und das Gericht hat das berücksichtigt. Menschen können sich ändern. Systeme auch.

Drittens: Die Welt braucht Menschen wie dich, die verstehen, wie Angriffe funktionieren – aber auf der richtigen Seite. Der Fachkräftemangel in der Cybersecurity ist riesig. Unternehmen suchen händeringend Leute, die Systeme absichern, Angriffe erkennen und Incident Response machen können. Du musst kein Wunderkind sein. Du musst nicht mit 15 Jahren ein Netzwerk gekapert haben. Du brauchst Neugier, Ausdauer, Grundlagen und die Bereitschaft, immer weiterzulernen.

Und genau dafür ist dieser Podcast da. Wir haben in zwölf Folgen eine Reise gemacht: von Kevin Mitnick und der Frage, wem du vertraust, über DNS und den Morris Worm, Log4Shell und Equifax, bis zu Colonial Pipeline, NotPetya, Heartbleed, Conti, SolarWinds und schließlich WannaCry. Du hast echte Fälle gesehen und jedes Mal eine kleine Übung gemacht. Wenn du bis hierhin durchgehalten hast, hast du mehr praktische Berührungspunkte mit Sicherheit als viele, die nur darüber reden.

Kommen wir zur letzten Praxisaufgabe. Deine Aufgabe: Lege dir einen 12-Monats-Lernplan und ein Lernportfolio an. Erstelle ein Git-Repository mit dem Namen `security-journey`. Darin legst du Ordner an für Notizen, Labs und Write-ups. Du schreibst auf, wo du in zwölf Monaten sein willst, und brichst das in vier Quartale herunter: Grundlagen, Web und Netzwerke, praktische Labs, Zertifikat oder eigenes Projekt. Dazu legst du eine wöchentliche Routine fest: eine Stunde Theorie, drei Stunden Praxis, dreißig Minuten Dokumentation. Jeden Lab-Erfolg hältst du als kurzen Write-up fest. Die genaue Anleitung steht in den Shownotes.

Drei Merksätze für den Abschluss: Können ist neutral – die Entscheidung macht den Unterschied. Verantwortung übernehmen ist keine Schwäche, sondern der Anfang von Veränderung. Und der beste Zeitpunkt, anzufangen, ist jetzt.

Wenn dir dieser Podcast gefallen hat, erzähl es jemandem weiter, der im Büro sitzt und denkt: „Ich bin doch kein Hacker.“ Genau die Menschen brauchen wir. Bleib neugierig, bleib legal, und pass auf dich auf.

---

## Shownotes & How-to: 12-Monats-Plan und Lernportfolio

**Ziel:** Du hast einen konkreten Lernplan, eine wöchentliche Routine und ein Repository, in dem deine Fortschritte sichtbar werden.

**Voraussetzungen:** Git (auf Kali/Ubuntu vorinstalliert; auf Windows: <https://git-scm.com/downloads>), ein GitHub- oder GitLab-Konto (optional, für Veröffentlichung), 30–45 Minuten.

**Zeit:** 30–45 Minuten für die Einrichtung, danach wöchentlich 30 Minuten Pflege.

### Schritt 1: Repository anlegen

```bash
mkdir security-journey
cd security-journey
git init
mkdir -p notes labs writeups
```

Lege eine `.gitignore` an, damit keine sensiblen Daten aus Versehen hochgeladen werden:

```text
*.key
*.pem
*.ovpn
passwords*
.env
```

### Schritt 2: README mit Plan schreiben

Lege `README.md` an und übernimm diese Vorlage:

```markdown
# Meine Security-Journey

## Ziel
In 12 Monaten möchte ich: <ein konkretes Ziel, z. B. eJPT/PNPT bestehen oder drei Web-Security-Labs selbstständig lösen>

## Quartalsplan

### Quartal 1 (Monate 1–3): Grundlagen
- Netzwerke: OSI/TCP-IP, Subnetting, DNS, HTTP
- Linux: Bandit-Level 10–25
- Windows/AD: TryHackMe-Rooms
- Fortschritt: [ ] 

### Quartal 2 (Monate 4–6): Praxis
- Web: PortSwigger Academy (SQLi, XSS, Access Control)
- Network: Nmap, Wireshark, TryHackMe
- Erstes eigenes Lab dokumentiert: [ ]

### Quartal 3 (Monate 7–9): Anwenden
- Geführte Maschinen auf TryHackMe/HTB
- Fünf Write-ups geschrieben
- Wiederholung der Schwachstellen aus dem Podcast

### Quartal 4 (Monate 10–12): Nachweis
- Zertifikat oder eigenes Projekt
- Abschlussbericht: Was kann ich jetzt?
- Nächste Jahresplanung

## Wöchentliche Routine
- 1 h Theorie
- 3 h Praxis
- 0,5 h Dokumentation

## Labs und Write-ups
| Datum | Plattform/Raum | Gelernt | Link |
|---|---|---|---|
| | | | |
```

### Schritt 3: Ersten Eintrag schreiben

Lege `writeups/2026-12-22-bandit.md` an (Datum anpassen):

```markdown
# Bandit Level 0–10

## Was war die Aufgabe?

## Was habe ich benutzt?

## Was habe ich gelernt?

## Was würde ich anders machen?
```

Regeln für Veröffentlichungen:

- Keine erbeuteten Passwörter oder Flag-Werte.
- Keine personenbezogenen Daten aus echten Firmen oder Labs.
- Keine 1:1-Kopien kostenpflichtiger Lösungen.
- Schreibe in eigenen Worten, was du verstanden hast.

### Schritt 4: Wöchentlichen Termin setzen

Trage dir feste Lernzeiten in den Kalender ein. Plane alle vier Wochen eine Rückschau:

- Was habe ich geschafft?
- Was war zu schwer?
- Was ist der nächste konkrete Schritt?
- Was ändere ich im Plan?

### Schritt 5: Ersten Commit machen

Falls Git noch keinen Namen und keine E-Mail-Adresse kennt, setze beides für dieses Repository:

```bash
git config user.name "Dein Name"
git config user.email "deine@adresse.example"
git add .
git commit -m "Start: Lernplan und erste Notizen"
```

Optional: Repository auf GitHub/GitLab anlegen und pushen. Prüfe vor dem Push die `.gitignore` und den Inhalt aller Dateien.

### Beispielhafte Lernquellen für das Jahr

- **TryHackMe:** Pre Security, Junior Penetration Tester, SOC Level 1
- **Hack The Box:** Starting Point, Academy
- **PortSwigger Web Security Academy:** Learning Paths SQL Injection, XSS, Access Control
- **OverTheWire:** Bandit, Natas, Leviathan
- **OWASP:** Top 10, Juice Shop
- **MITRE ATT&CK:** für Blue-Team-Themen
- **BSI:** Publikationen zu IT-Grundschutz und Lageberichte
- **Zertifikate (optional):** CompTIA Network+/Security+, eJPT, PNPT, OSCP

**Erfolgskontrolle:** Das Repository existiert, der README enthält deinen Plan, die wöchentliche Routine steht im Kalender, und der erste Commit ist gemacht.

**Sicherheitsregel:** Veröffentliche nur eigene, bereinigte Notizen und keine Daten aus echten Kunden- oder Firmennetzwerken. Wenn du unsicher bist, lass den Eintrag lieber privat.

---

## Quellen

- U.S. Department of Justice: „Marcus Hutchins Pleads Guilty to Creating and Distributing the Kronos Banking Trojan and UPAS Kit Malware“ (April 2019) – <https://www.justice.gov/usao-edwi/pr/marcus-hutchins-pleads-guilty-creating-and-distributing-kronos-banking-trojan-and-upas>
- The Verge: „WannaCry hero pleads guilty to developing banking malware“ (19. April 2019) – <https://www.theverge.com/2019/4/19/18508215/marcus-hutchins-wannacry-kronos-malware-guilty-plea>
- Vice/Motherboard: „MalwareTech, the Security Researcher Who Stopped WannaCry Ransomware, Gets No Prison Time for Hacking Crimes“ (2019) – <https://www.vice.com/en/article/malwaretech-wannacry-ransomware-sentencing/>
- CISA: „WannaCry Ransomware“ – <https://www.cisa.gov/news-events/alerts/2017/05/12/multiple-ransomware-infections-reported>
- Wikipedia: „Marcus Hutchins“ – <https://en.wikipedia.org/wiki/Marcus_Hutchins>
- Wikipedia: „WannaCry ransomware attack“ – <https://en.wikipedia.org/wiki/WannaCry_ransomware_attack>
