# Folge 10 – Im Chatraum der Erpresser

**Thema:** Anatomie des Blackhat – wie Cyberkriminalität als Geschäft funktioniert  
**Echter Fall:** Die Conti-Leaks 2022  
**Praxisaufgabe:** Einen öffentlich dokumentierten Fall mit MITRE ATT&CK zerlegen  
**Audio:** ca. 6 Minuten

---

## Audio-Skript

Ich muss dir eine Warnung geben: Diese Folge ist anders. Bisher ging es darum, wie Systeme brechen und wie man sie schützt. Jetzt schauen wir uns die andere Seite an: die Leute, die daraus ein Geschäft gemacht haben. Ich erzähle dir das nicht, damit du bewunderst, was sie tun. Ich erzähle es, weil du nur dann wirklich verstehst, wie die Bedrohung funktioniert, wenn du siehst, dass dahinter keine finsteren Genies in Hoodies sitzen, sondern eine Organisation mit Budgets, Zielen und Feierabend.

Im Februar 2022, wenige Tage nach dem russischen Überfall auf die Ukraine, veröffentlichte die Ransomware-Gruppe Conti ein Statement, in dem sie sich auf die Seite Russlands stellte. Das war für viele Beobachter überraschend – und für manche Mitarbeiter in der Gruppe offenbar der Auslöser, auszupacken. Ein ukrainischer Sicherheitsforscher, der Zugang zu internen Systemen hatte, begann, riesige Mengen an Chatprotokollen und Dokumenten zu veröffentlichen. Über 170.000 interne Nachrichten aus einem Jabber-Chat, dazu Dateien, Verträge, Code. Die Sicherheitsfirmen Check Point, Cyberint und andere haben die Leaks ausgewertet.

Was sie fanden, klingt wie ein Bericht aus einem ganz normalen Unternehmen – nur mit dem Unterschied, dass das Produkt Erpressung ist. Conti hatte eine Führungsebene, Teamleiter, Personalverwaltung, Finanzen, Forschung und Entwicklung und einen Vertrieb. Mitarbeiter bekamen Gehälter, teilweise in Bitcoin ausgezahlt. Es gab Leistungsbeurteilungen, Schulungen, Empfehlungsprämien und sogar einen „Mitarbeiter des Monats“. Verhandler bekamen Provisionen von einem halben bis einem Prozent des erpressten Lösegelds. Gleichzeitig gab es Strafen für schlechte Leistungen, Arbeitszeiten am Wochenende, Druck, innerhalb weniger Stunden zu antworten. Manche Mitarbeiter wurden über Headhunter angeworben und glaubten laut den Analysen, sie würden für ein Werbeunternehmen oder für Softwaretests arbeiten. Andere wussten genau, was sie taten. Die Gruppe soll nach Schätzungen von Cyberint rund 350 Mitglieder gehabt haben und in zwei Jahren mehrere Milliarden Dollar in Kryptowährung eingenommen haben. Solche Zahlen sind Schätzungen, keine exakte Buchführung – aber die Größenordnung zeigt: Das ist kein Hobby, das ist eine Industrie.

Ransomware-as-a-Service, kurz RaaS, ist das Geschäftsmodell dahinter. Die einen entwickeln die Schadsoftware und die Infrastruktur. Die anderen, die Affiliates, brechen in Firmen ein, stehlen Daten, verschlüsseln Systeme und verhandeln mit den Opfern. Der Gewinn wird geteilt. Das erklärt, warum so viele unterschiedliche Gruppen dieselben Werkzeuge benutzen und warum nach der Zerschlagung einer Gruppe ihre Leute oft in der nächsten auftauchen. Im Mai und Juni 2022 fuhr Conti seine Infrastruktur herunter. Weg war die Gruppe damit nicht. Ihre Mitglieder verteilten sich auf andere Erpressergruppen.

Jetzt die Übertragung für dich als Büromensch. Erstens: Wenn dir jemand einen gut bezahlten Job anbietet, bei dem du angeblich „anonym für Softwaretests“ arbeitest, dein Gehalt in Kryptowährung bekommst und niemand wissen darf, für wen du arbeitest – dann ist die Wahrscheinlichkeit hoch, dass du Teil einer Straftat wirst. Egal, wie technisch die Aufgabe klingt. Zweitens: Kriminelle sind nicht dumm. Sie nutzen die gleichen Werkzeuge wie normale Firmen: Personalplanung, Projektmanagement, Kundenbetreuung. Der Unterschied ist das Ziel. Drittens: Für Verteidiger sind solche Leaks eine Goldgrube. Wenn man versteht, wie eine Gruppe arbeitet, welche Ziele sie sich aussucht und wie sie verhandelt, kann man sich besser schützen und früher erkennen.

Und hier ist die wichtigste Botschaft dieser Folge: Es gibt keine coole Karriere als Blackhat. Es gibt nur eine Karriere, die früher oder später vor Gericht endet oder in der jemand anderes für deine Taten ins Gefängnis geht. Die Fähigkeiten, die du in diesem Podcast lernst, sind dieselben, die ein Angreifer braucht. Der Unterschied ist nicht das Können. Der Unterschied ist, wofür du sie einsetzt und wer dir dafür die Erlaubnis gegeben hat.

Kommen wir zum Praxisblock. Wir machen heute keine Angriffsübung, sondern eine Analyseübung. Deine Aufgabe: Nimm einen öffentlich dokumentierten Ransomware-Fall – zum Beispiel die Conti-Leaks, Colonial Pipeline oder einen Bericht des BSI – und zerlege ihn mit dem MITRE-ATT&CK-Framework. ATT&CK ist eine Art Landkarte der Angriffstechniken, die von der gemeinnützigen Organisation MITRE gepflegt wird. Du markierst im ATT&CK Navigator, welche Techniken in dem Fall vorkamen: Wie kamen die Angreifer rein? Wie haben sie sich ausgebreitet? Wie haben sie Daten verschlüsselt oder erpresst? Und du leitest drei Erkennungsquellen und drei Schutzmaßnahmen ab. Die Anleitung steht in den Shownotes.

Merksätze: Cybercrime ist ein Geschäft mit Arbeitsteilung und Provisionen. Der Weg in die Kriminalität beginnt oft mit einem verlockenden Angebot. Und wer die Spielregeln der Angreifer versteht, kann sie besser stoppen.

In der nächsten Folge geht es um den vielleicht raffiniertesten Angriff der letzten Jahre: SolarWinds. Eine Firma, die Software für Netzwerkverwaltung herstellt, liefert ein Update aus – und in diesem Update steckt eine Hintertür. Entdeckt wurde das nicht von einer Behörde, sondern von einer Sicherheitsfirma, die bemerkte, dass sie selbst gehackt worden war.

---

## Shownotes & How-to: Einen Fall mit MITRE ATT&CK zerlegen

**Ziel:** Du kannst einen öffentlich dokumentierten Angriff in Etappen zerlegen, Techniken zuordnen und daraus Schutz- und Erkennungsmaßnahmen ableiten.

**Voraussetzungen:** Browser, Internet. Keine Malware, keine Hacking-Tools.

**Zeit:** 45–60 Minuten.

**Sicherheitsregel:** Für diese Übung liest du ausschließlich öffentliche Berichte und Analysen. Lade keine Schadsoftware herunter, öffne keine Links aus Erpresser-Nachrichten und betrete keine Kriminalitäts-Infrastruktur.

### Schritt 1: Fall auswählen

Wähle einen dieser öffentlich dokumentierten Fälle:

- **Conti-Leaks (2022):** Analysen von Check Point Research, Cyberint, CNBC, BleepingComputer
- **Colonial Pipeline (2021):** CISA-Advisory AA21-131A, CEO-Aussage vor dem US-Senat, DOJ-Pressemitteilungen
- **NotPetya (2017):** CISA-Alert TA17-181A, Wired-Recherche, White-House-Erklärung
- **SolarWinds (2020):** CISA Emergency Directive 21-01, SolarWinds-Blog, Mandiant-Analysen

### Schritt 2: Timeline bauen

Lege `labs/fallanalyse.md` an und schreibe eine Tabelle:

| Datum / Phase | Was ist passiert? | Quelle |
|---|---|---|
| z. B. Erstzugriff | … | Link / Bericht |
| Ausbreitung | … | … |
| Auswirkung | … | … |
| Entdeckung | … | … |
| Reaktion | … | … |

### Schritt 3: ATT&CK-Mapping

1. Öffne den MITRE ATT&CK Navigator: <https://mitre-attack.github.io/attack-navigator/>
2. Klicke auf **Create New Layer** → **Enterprise**.
3. Suche Techniken, die zu deinem Fall passen, und markiere sie mit einer Farbe. Beispiele für Ransomware-Fälle:
   - **Initial Access:** T1566 Phishing, T1190 Exploit Public-Facing Application, T1078 Valid Accounts
   - **Execution / Persistence:** T1059 Command and Scripting Interpreter, T1053 Scheduled Task/Job
   - **Privilege Escalation / Lateral Movement:** T1068 Exploitation for Privilege Escalation, T1021 Remote Services, T1550 Use Alternate Authentication Material
   - **Credential Access:** T1003 OS Credential Dumping, T1110 Brute Force
   - **Impact:** T1486 Data Encrypted for Impact, T1490 Inhibit System Recovery, T1491 Defacement (falls zutreffend)
   - **Exfiltration:** T1567 Exfiltration Over Web Service, T1041 Exfiltration Over C2 Channel
4. Speichere deine Layer als JSON oder exportiere ein Bild.

Hinweis: Du musst nicht jede Technik korrekt benennen. Wichtig ist, dass du deine Zuordnung mit einer Stelle im Bericht begründest.

### Schritt 4: Erkennung und Schutz ableiten

Ergänze in deiner Datei:

**Drei Erkennungsquellen** – Wo hätte man den Angriff sehen können?

- z. B. E-Mail-Gateway-Logs, EDR-/Antivirus-Warnungen, DNS-Logs, VPN-Logs, Authentifizierungsprotokolle, Datei-Integritätsmonitoring

**Drei Schutzmaßnahmen** – Was hätte den Angriff verhindert oder begrenzt?

- z. B. Mehrfaktor-Authentifizierung, Patchen, Netzsegmentierung, Least Privilege, Offline-Backups, Überwachung von Update-Systemen

**Eine Frage an die Geschäftsführung** – z. B. „Welche unserer KRITIS-Anlagen würden bei einem Ausfall der IT den Betrieb stoppen?“

### Schritt 5: Einseitige Zusammenfassung schreiben

Schreibe max. eine Seite mit den Überschriften:

1. **Was ist passiert?** (3–4 Sätze)
2. **Wie gingen die Täter vor?** (3–5 Stichpunkte mit ATT&CK-IDs)
3. **Warum war es so schlimm?**
4. **Was lernen wir daraus?** (3 konkrete Maßnahmen)

**Erfolgskontrolle:** Deine Fallanalyse enthält eine Timeline mit Quellen, mindestens fünf markierte ATT&CK-Techniken, drei Erkennungsquellen und drei Schutzmaßnahmen.

---

## Quellen

- CNBC: „Leaked documents show notorious ransomware group has an HR department, performance reviews and an ‘employee of the month’“ (13. April 2022) – <https://www.cnbc.com/2022/04/14/conti-ransomware-leak-shows-group-operates-like-normal-tech-company.html>
- Check Point Research: „Leaks of Conti Ransomware Group Paint Picture of a Surprisingly Normal Tech Start-Up, Sort Of“ – <https://research.checkpoint.com/2022/leaks-of-conti-ransomware-group-paint-picture-of-a-surprisingly-normal-tech-start-up-sort-of/>
- BleepingComputer: „Conti ransomware finally shuts down data leak, negotiation sites“ – <https://www.bleepingcomputer.com/news/security/conti-ransomware-finally-shuts-down-data-leak-negotiation-sites/>
- The Record: „Notorious cybercrime gang Conti ‘shuts down,’ but its influence and talent are still out there“ – <https://therecord.media/conti-ransomware-gang-digital-infrastructure-shut-down>
- MITRE ATT&CK: <https://attack.mitre.org/>
- MITRE ATT&CK Navigator: <https://mitre-attack.github.io/attack-navigator/>
- CISA: „DarkSide Ransomware“ (AA21-131A) – <https://www.cisa.gov/news-events/cybersecurity-advisories/aa21-131a>
