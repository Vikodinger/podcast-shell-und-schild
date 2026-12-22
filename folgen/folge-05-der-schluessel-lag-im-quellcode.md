# Folge 05 – Der Schlüssel lag im Quellcode

**Thema:** Recon, OSINT und was öffentlich zugängliche Informationen verraten  
**Echter Fall:** Das Uber-Datenleck von 2016  
**Praxisaufgabe:** Zwei eigene Labor-VMs im Host-only-Netz mit Nmap aufklären  
**Audio:** ca. 5 Minuten

---

## Audio-Skript

Stell dir vor, du verlässt abends das Büro und lässt deinen Schlüsselbund auf dem Parkplatz liegen. Am nächsten Morgen ist er weg. Aber nicht nur das: Jemand hat mit dem Generalschlüssel die Firma betreten, die Personalakten fotografiert und die Kopien mitgenommen. Und als die Geschäftsführung davon erfährt, beschließt sie, es niemandem zu erzählen, sondern dem Dieb 100.000 Euro zu zahlen, damit er die Kopien löscht und schweigt.

Klingt nach einem schlechten Krimi? Bei Uber ist es ungefähr so passiert. Im Oktober 2016 haben zwei Personen Daten von Uber erbeutet. Sie haben dafür nicht die Firewall durchbrochen und keinen Zero-Day ausgenutzt. Sie haben sich Zugang zu einem privaten GitHub-Repository von Uber verschafft. GitHub ist eine Plattform, auf der Entwickler ihren Code ablegen und gemeinsam daran arbeiten. In diesem internen Repository lagen Zugangsdaten für die Amazon-Cloud, genauer gesagt für einen Speicherbereich. Mit diesen Zugangsdaten luden die beiden Datenbank-Backups herunter.

Was war betroffen? Rund 57 Millionen Nutzerinnen und Nutzer weltweit, darunter Fahrgäste und Fahrer. Bei den Fahrern waren unter anderem Führerscheinnummern dabei, bei den Fahrgästen Namen, E-Mail-Adressen und Telefonnummern. Uber zahlte den Angreifern 100.000 Dollar, angeblich im Rahmen eines Bug-Bounty-Programms, und ließ sie die Daten löschen. Öffentlich bekannt wurde der Vorfall erst im November 2017, unter dem neuen CEO Dara Khosrowshahi. Der frühere Sicherheitschef Joe Sullivan verlor seinen Job und wurde später von einem US-Gericht wegen Behinderung der Justiz und Verschleierung verurteilt. Uber selbst zahlte 148 Millionen Dollar an die US-Bundesstaaten und den District of Columbia.

Jetzt fragst du dich vielleicht: Warum erzählt mir der Hacker von nebenan eine Geschichte über GitHub? Ganz einfach: Weil Aufklärung – auf Englisch Reconnaissance, kurz Recon – meistens nicht mit einem lauten Werkzeug beginnt, sondern mit offenen Augen. Angreifer fragen sich: Was verrät die Firma über sich? Welche Technik nutzt sie? Welche E-Mail-Adressen findet man? Welche Code-Schnipsel, Dokumente oder Testkonten liegen offen herum? Das ist kein Hexenwerk. Das ist Recherche. So wie du vor einem Bewerbungsgespräch die Firma googelst, nur mit einem anderen Ziel.

Und hier ist der Bürovergleich: Der Schlüsselbund auf dem Parkplatz ist ein Passwort im Quellcode. Der Zugangsausweis, der an der Rezeption offen herumliegt, ist eine interne Dokumentation im Netz. Das offene Fenster im Erdgeschoss ist ein Testserver, der noch die Standard-Seite zeigt. Angreifer brechen nicht immer ein. Oft genügt es, dass jemand anderes die Tür offen gelassen hat.

Was heißt das für dich? Erstens: Öffentlich ist nicht gleich harmlos. Wer im Internet sucht, findet mehr, als viele Firmen denken. Zweitens: Geheimnisse gehören nicht in Code, nicht in Screenshots und nicht in eine Chat-Nachricht an alle. Drittens: Wenn du in deiner Firma etwas entdeckst, das nach offenen Zugangsdaten aussieht, melde es deiner IT oder dem Sicherheitsteam. Nicht ausprobieren, nicht herumstöbern, nicht weiterleiten. Einfach melden und die Verantwortung abgeben.

Für den Praxisblock bleiben wir schön brav im eigenen Labor. Deine Aufgabe: Baue zwei virtuelle Maschinen auf, die nur miteinander sprechen können – ein Host-only-Netz. Die eine VM ist dein Ziel, auf dem du einen Webserver und einen SSH-Server startest. Die andere ist dein Angreifer. Von dort aus scannst du das Ziel mit Nmap: Welche Ports sind offen? Welche Dienste und Versionen laufen dort? Der wichtige Unterschied: Du siehst nur, was ein Angreifer auch sehen würde, wenn er in eurem Netz wäre. Und du lernst, wie man Ports, Dienste und Versionen auseinanderhält. Die genaue Anleitung steht in den Shownotes.

Drei Merksätze: Erstens, Recon beginnt mit öffentlich verfügbaren Informationen. Zweitens, Geheimnisse in Code oder auf GitHub sind wie Schlüssel auf dem Parkplatz. Drittens, melden statt herumstochern – neugierige Menschen, die Bescheid sagen, sind wertvoller als solche, die es für sich behalten.

In der nächsten Folge geht es um Equifax und eine der größten Datenschutzkatastrophen der Geschichte. 147 Millionen Menschen, eine bekannte Sicherheitslücke, ein Patch, der seit Monaten verfügbar war – und trotzdem nicht eingespielt wurde. Es ist die Geschichte von einem offenen Fenster mit einem Schild daneben: „Bitte nicht einsteigen.“

---

## Shownotes & How-to: Zwei Labor-VMs mit Nmap aufklären

**Ziel:** Du kannst in einem isolierten Netz herausfinden, welche Ports und Dienste auf einem Rechner erreichbar sind, und die Ergebnisse einordnen.

**Voraussetzungen:** VirtualBox, ca. 8 GB RAM für zwei VMs, deine Kali-VM aus Folge 1. Als Ziel reicht eine zweite kleine Ubuntu-VM. Wenn dein Rechner nicht genug RAM hat, nutze die kostenlose Nmap-Übungsmaschine in TryHackMe (Room „Nmap“).

**Zeit:** 45–60 Minuten.

**Sicherheitsregel:** Der Scan läuft ausschließlich gegen die Host-only-IP deiner eigenen Ziel-VM. Scanne niemals öffentliche IP-Adressen, Firmennetze oder Geräte anderer Personen. Ein Portscan ist ein aktiver Eingriff und ohne Erlaubnis in Deutschland nicht erlaubt.

### Schritt 1: Ziel-VM vorbereiten

1. Erstelle in VirtualBox eine Ubuntu-VM (oder klone deine vorhandene VM).
2. Installiere im laufenden System die Dienste:

```bash
sudo apt update
sudo apt install -y openssh-server nginx nmap
```

3. Prüfe, ob sie laufen:

```bash
systemctl status ssh --no-pager
systemctl status nginx --no-pager
```

### Schritt 2: Host-only-Netz einrichten

1. Schalte beide VMs aus.
2. Gib bei beiden VMs unter **Netzwerk** zusätzlich zu Adapter 1 (NAT) einen **Adapter 2** mit **Host-only Adapter** hinzu. VirtualBox legt automatisch ein Netz wie `192.168.56.0/24` an.
3. Starte beide VMs.
4. Auf der Ziel-VM:

```bash
hostname -I
```

Notiere die IP, die mit `192.168.56.` beginnt. Sie ist die Ziel-IP für den Scan.

### Schritt 3: Vom Angreifer scannen

Auf der Kali-VM (Angreifer):

```bash
sudo apt update
sudo apt install -y nmap
ip -4 addr show
```

Prüfe, dass deine Kali-VM ebenfalls eine Adresse im `192.168.56.0/24`-Netz hat. Dann:

```bash
nmap -sV -p- 192.168.56.XXX
```

Ersetze `192.168.56.XXX` durch die IP der Ziel-VM. Der Scan aller 65.535 Ports kann ein bis zwei Minuten dauern. Du solltest unter anderem sehen:

- Port 22/tcp – SSH
- Port 80/tcp – HTTP (nginx)

Danach ein gezielterer Scan:

```bash
sudo nmap -sS -sV -p 22,80,443 192.168.56.XXX
```

Vergleiche die Ausgaben: `-sT` beziehungsweise `-sV` und `-sS` verhalten sich unterschiedlich; `-sS` ist ein SYN-Scan und braucht Root-Rechte.

### Schritt 4: Dokumentieren

Erstelle `labs/nmap-lab.md`:

1. Ziel-IP und Netz
2. Offene Ports mit Dienst und Version
3. Welche Ports waren geschlossen?
4. Was könnte ein Angreifer mit diesen Informationen anfangen?
5. Welche drei Maßnahmen würdest du empfehlen? (z. B. unnötige Dienste abschalten, Firewall, starke Authentifizierung)

### Vertiefung

Bearbeite den TryHackMe-Room „Nmap“ oder „Network Security“ und vergleiche deine Notizen.

**Erfolgskontrolle:** Dein Dokument listet die offenen Ports 22 und 80 korrekt auf und enthält eine sinnvolle Empfehlung.

---

## Quellen

- The Verge: „Former Uber security chief convicted on charges of covering up a hack in 2016“ (5. Oktober 2022) – <https://www.theverge.com/2022/10/5/23390063/uber-security-chief-convicted-hack-cover-up-bounty-payment>
- U.S. Department of Justice: „Uber Enters Non-Prosecution Agreement Related to 2016 Data Breach“ – <https://www.justice.gov/usao-ndca/pr/uber-enters-non-prosecution-agreement>
- BankInfoSecurity: „Uber Reaches $148 Million Breach Settlement With States“ – <https://www.bankinfosecurity.com/uber-reaches-148-million-breach-settlement-states-a-11560>
- TechCrunch: „Uber data breach from 2016 affected 57 million riders and drivers“ (21. November 2017) – <https://techcrunch.com/2017/11/21/uber-data-breach-from-2016-affected-57-million-riders-and-drivers/>
- Wikipedia: „Uber“ (Abschnitt zu Datenlecks und Sicherheitsvorfällen) – <https://en.wikipedia.org/wiki/Uber>
- TryHackMe: Room „Nmap“ – <https://tryhackme.com/>
