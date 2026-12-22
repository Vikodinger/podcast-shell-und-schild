# Folge 01 – Der Hacker, der aus dem Gefängnis kam

**Thema:** Mindset, Ethik und Recht  
**Echter Fall:** Kevin Mitnick – vom gejagten Hacker zum Sicherheitsberater  
**Praxisaufgabe:** Dein erstes isoliertes Hacking-Labor einrichten und den TryHackMe-Pfad „Pre Security“ starten  
**Audio:** ca. 6 Minuten

---

## Audio-Skript

Stell dir vor, du kommst morgens ins Büro. Der Kaffeeautomat blinkt, der Drucker spuckt brav seine Seiten aus, und im Postfach liegt eine Nachricht von der IT: „Wir wurden angegriffen.“ Kein zerbrochenes Fenster, keine Alarmanlage, keine Masken. Nur ein Telefonat, das ein Kollege gestern mit einer freundlichen Stimme geführt hat. Die Stimme sagte, sie sei von der Technik, und brauche nur kurz den Zugangscode für das neue System.

Genau so fängt Sicherheit an – nicht mit Code, sondern mit Menschen. Und genau darum geht es in der ersten Folge von Shell und Schild.

Ich bin dein Erzähler, der Hacker von nebenan. Ich habe Jahre in dieser Welt verbracht: in kleinen dunklen Laboren, auf Konferenzen, in Besprechungsräumen, in denen jemand gerade gemerkt hat, dass sein Passwort seit drei Jahren dasselbe ist. In diesem Podcast erzähle ich dir echte, öffentlich dokumentierte Geschichten. Keine Heldensagen, keine erfundenen Details. Und ich zeige dir, was du als Büromensch daraus mitnehmen kannst.

Die erste Geschichte handelt von Kevin Mitnick. Wenn du in den Neunzigern oder Nullern etwas über Hacker gelesen hast, ist dir sein Name wahrscheinlich begegnet. Mitnick wurde in den Achtzigern und Neunzigern weltweit bekannt, weil er in Computersysteme und Telefonnetze eindrang. Das Besondere daran: Sein wichtigstes Werkzeug war oft nicht ein ausgeklügelter technischer Trick. Es war das Telefon.

Er rief bei Unternehmen an, gab sich als Mitarbeiter, Techniker oder Lieferant aus, baute Vertrauen auf und bekam so Informationen, die eigentlich niemand herausgeben sollte. Man nennt das Social Engineering. Im Grunde ist es nichts anderes als die Kunst, Menschen dazu zu bringen, freiwillig die Tür zu öffnen. Du kennst das aus dem Büro: Der freundliche Mann vom Getränkedienst kommt hinten rein, weil er so überzeugend sagt, dass er schon immer hier hinliefert.

1995 wurde Mitnick vom FBI verhaftet. Er verbrachte danach rund fünf Jahre im Gefängnis. Später arbeitete er als Sicherheitsberater, schrieb Bücher und wurde zu einer der bekanntesten Stimmen für Sicherheitsbewusstsein. Er starb 2023. Sein Leben ist eine einzige große Ermahnung: Neugier ist eine Superkraft, aber ohne Grenzen wird sie zur Gefahr.

Was ich daran so spannend finde: Die Geschichte zeigt, dass Sicherheit nicht erst am Server beginnt. Sie beginnt am Empfang, am Telefon, am Passwort, das auf dem Monitor klebt. Wenn du im Büro arbeitest, bist du nicht außerhalb der Sicherheit. Du bist Teil davon. Der Angreifer braucht oft nicht den spektakulären Hack. Er braucht nur eine Person, die höflich ist, unter Zeitdruck steht und nicht nachfragt.

Aber – und das ist mir wichtig – ich erzähle dir das nicht, damit du es nachmachst. Ich erzähle es, weil die Grenze zwischen einem neugierigen Menschen und einem Straftäter hauchdünn ist. In Deutschland stehen zum Beispiel das Ausspähen von Daten, das Abfangen von Daten, das Vorbereiten von Straftaten, die Datenveränderung und die Computersabotage in den §§ 202a bis 202c und 303a, 303b des Strafgesetzbuchs. Dazu kommen je nach Fall weitere Vorschriften wie Computerbetrug, Urheberrecht oder Datenschutz. Ein „ich wollte nur mal schauen“ schützt dich nicht.

Deshalb gilt für diesen Podcast eine eiserne Regel: Wir testen nur Systeme, für die wir eine schriftliche Erlaubnis haben. Und für alles andere bauen wir uns ein eigenes Labor. Das ist wie eine Werkstatt mit Gummizellen: Dort darfst du experimentieren, Fehler machen und Sachen kaputt machen, ohne dass draußen etwas passiert.

Und damit sind wir beim Praxisblock. Deine Aufgabe für diese Folge: Baue dein erstes Labor. Du installierst auf deinem eigenen Rechner eine virtuelle Maschine mit Kali Linux oder Ubuntu, richtest sie ein und machst einen Snapshot. Das ist wie ein Foto vom aktuellen Zustand: Wenn du später etwas zerschießt, klickst du auf „Zurück zum Snapshot“ und alles ist wieder heil. Danach legst du dir ein Konto bei TryHackMe an und startest den Pfad „Pre Security“. Dort lernst du in kleinen, geführten Übungen, wie Netzwerke, Webseiten und Angriffe funktionieren. Die Schritt-für-Schritt-Anleitung mit allen Befehlen steht in den Shownotes.

Merke dir für diese Folge drei Dinge. Erstens: Die meisten Angriffe beginnen beim Menschen, nicht bei der Technik. Zweitens: Legalität ist keine Formsache, sondern die Grenze, die dich vor Gefängnis schützt. Drittens: Ein eigenes Labor ist deine wichtigste Investition – noch wichtiger als jedes Tool.

In der nächsten Folge geht es um den Tag, an dem das Telefonbuch des Internets ausfiel. Eine Armee aus gekaperten Überwachungskameras, Druckern und Routern hat dafür gesorgt, dass plötzlich Twitter, Netflix und Spotify nicht mehr erreichbar waren. Und nein, die Angreifer haben nicht diese Seiten gehackt. Sie haben etwas viel Einfacheres getan. Hör rein.

---

## Shownotes & How-to: Dein erstes Hacking-Labor

**Ziel:** Du hast eine isolierte Linux-VM, kennst die wichtigsten Grundbegriffe und einen Snapshot, auf den du jederzeit zurückkehren kannst.

**Voraussetzungen:** Rechner mit mindestens 8 GB RAM (4 GB reichen für die VM), Internet, ca. 15 GB freier Speicher.

**Zeit:** 30–60 Minuten.

### Schritt 1: VirtualBox installieren

1. Öffne <https://www.virtualbox.org/wiki/Downloads> und installiere VirtualBox für dein Betriebssystem.
2. Starte VirtualBox nach der Installation.

### Schritt 2: Kali-Linux-VM importieren

1. Gehe auf <https://www.kali.org/get-kali/#kali-virtual-machines> und lade das VirtualBox-Image herunter (ca. 10 GB).
2. Entpacke die heruntergeladene Datei und öffne die `.vbox`-Datei per Doppelklick – die VM wird in VirtualBox automatisch registriert.
3. Gehe in den VM-Einstellungen auf **System** und gib mindestens 4096 MB RAM und 2 CPU-Kerne.
4. Stelle unter **Netzwerk** den Adapter auf **NAT**.
5. Starte die VM. Der Standardzugang steht bei Kali auf der Downloadseite (üblicherweise Benutzer `kali`, Passwort `kali`). Ändere das Passwort sofort nach dem ersten Login:

```bash
passwd
```

### Schritt 3: System aktualisieren

Öffne ein Terminal und führe aus:

```bash
sudo apt update && sudo apt full-upgrade -y
```

### Schritt 4: Snapshot anlegen

1. In VirtualBox die VM auswählen.
2. Rechtsklick oder Menü **Sicherungspunkte** → **Sicherungspunkt erzeugen** (Snapshot).
3. Name: `Frisch installiert – Grundlage`.

Wenn du später etwas zerschießt, markierst du den Snapshot und klickst auf **Wiederherstellen**.

### Schritt 5: Erste Übungsplattform

1. Lege ein Konto auf <https://tryhackme.com> an.
2. Starte den Lernpfad **Pre Security** und schließe den ersten Raum ab.
3. Notiere in einer Textdatei: Was war neu? Welche drei Begriffe musst du nochmal nachlesen?

**Erfolgskontrolle:** Die VM startet, `sudo apt update` läuft durch, der Snapshot existiert, der erste Raum ist abgeschlossen.

**Sicherheitsregel:** Das gilt für alle Folgen: Übe nur in deiner VM oder auf Plattformen, deren Labs ausdrücklich zum Üben gedacht sind. Scanne oder teste niemals fremde Geräte, Firmennetze oder Websites ohne schriftliche Erlaubnis.

---

## Quellen

- FBI Vault: Unterlagen zum Fall Kevin Mitnick – <https://vault.fbi.gov/kevin-mitnick/kevin-mitnick-part-01-final/view>
- Wikipedia: „Kevin Mitnick“ – <https://en.wikipedia.org/wiki/Kevin_Mitnick>
- AP/Newscast: „Pioneering hacker Kevin Mitnick, FBI-wanted felon turned security guru, dead at 59“ (2023) – <https://www.wcia.com/technology/ap-technology/ap-pioneering-hacker-kevin-mitnick-fbi-wanted-felon-turned-security-guru-dead-at-59/>
- Kevin Mitnick, *Ghost in the Wires* (2011) – Buch über seine Sicht auf die Ereignisse
- Bundestag: Strafgesetzbuch, insbesondere §§ 202a–202c, 303a, 303b – <https://www.gesetze-im-internet.de/stgb/>
- TryHackMe: Pfad „Pre Security“ – <https://tryhackme.com/paths>
