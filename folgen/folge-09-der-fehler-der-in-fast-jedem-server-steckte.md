# Folge 09 – Der Fehler, der in fast jedem Server steckte

**Thema:** Vom Fund zum Report – Schwachstellen verstehen, dokumentieren und erklären  
**Echter Fall:** Heartbleed (CVE-2014-0160), April 2014  
**Praxisaufgabe:** Eine geführte Übungsmaschine abschließen und einen Kurzreport schreiben  
**Audio:** ca. 6 Minuten

---

## Audio-Skript

Stell dir vor, du arbeitest in einem Büro mit einem großen Kopierer. Du legst ein Blatt Papier auf, drückst „Kopie“, und der Kopierer macht brav eine Kopie. So weit, so normal. Jetzt stell dir vor, der Kopierer hat einen Fehler: Wenn du eine bestimmte Taste drückst, kopiert er nicht nur dein Blatt, sondern auch die letzten 50 Blätter, die andere Kollegen vor dir kopiert haben. Gehaltsabrechnungen, Kundenverträge, Passwörter, alles liegt plötzlich in deinem Ausgabefach. Und der Kopierer meldet keinen Fehler. Er macht einfach weiter.

Genau so ähnlich war Heartbleed. Heartbleed ist eine Schwachstelle in OpenSSL, einer weit verbreiteten Open-Source-Bibliothek für verschlüsselte Verbindungen. OpenSSL ist so etwas wie das Schloss an fast jeder Tür im Internet: Wenn dein Browser eine HTTPS-Adresse aufruft, wenn ein Server mit einem anderen spricht, wenn eine App eine verschlüsselte Verbindung aufbaut – sehr oft steckt OpenSSL oder eine verwandte Bibliothek dahinter.

Der Fehler steckte in einer Funktion namens Heartbeat. Bei TLS, dem Protokoll hinter HTTPS, können Client und Server sich gegenseitig kleine „Lebenszeichen“ schicken, um zu prüfen, ob die Verbindung noch steht. Der eine sagt: „Hier sind 16 Bytes Text, schick sie mir bitte zurück.“ Der Server prüft normalerweise, ob wirklich 16 Bytes ankommen. Bei der verwundbaren Version von OpenSSL fehlte diese Prüfung. Ein Angreifer konnte sagen: „Schick mir bitte 64 Kilobyte zurück“, obwohl er nur ein paar Bytes geschickt hatte. Der Server nahm dann einfach den Speicherinhalt, der zufällig daneben lag – und schickte ihn zurück. Diesen Vorgang konnte man wiederholen, so oft man wollte. In den Speicherresten konnten private Schlüssel, Sitzungscookies, Passwörter oder andere vertrauliche Daten stecken.

Entdeckt wurde die Lücke unabhängig voneinander von Neel Mehta von Google Security und einem Team von Codenomicon. Mehta meldete sie am 1. April 2014 an das OpenSSL-Team; das Codenomicon-Team stieß unabhängig davon auf denselben Fehler. Am 7. April 2014 wurde die Öffentlichkeit informiert, zusammen mit dem Patch in OpenSSL 1.0.1g. Betroffen waren Versionen von OpenSSL 1.0.1 bis 1.0.1f. Das klingt nach einer kleinen Versionsspanne, aber diese Bibliothek steckte damals in einem großen Teil der verschlüsselten Webseiten. Über Nacht mussten Administratoren auf der ganzen Welt prüfen, ob ihre Server betroffen waren, sie patchen und – ganz wichtig – ihre privaten Schlüssel und Zertifikate austauschen, weil man nicht sicher sein konnte, ob sie nicht bereits ausgelesen worden waren.

Warum ist das für dich als Büromensch interessant? Nicht weil du OpenSSL administrieren musst. Sondern weil Heartbleed zeigt, wie wichtig saubere Fehlerberichte und verständliche Kommunikation sind. Stell dir vor, ein Sicherheitsforscher hätte einfach geschrieben: „Euer Server ist kaputt, viel Spaß.“ Das hätte niemandem geholfen. Stattdessen gab es eine klare Beschreibung: Welche Versionen sind betroffen? Was kann ein Angreifer? Was muss ich tun? Patch installieren, Schlüssel erneuern, Passwörter ändern. Diese Art von Bericht ist Gold wert.

Und genau das ist die Fähigkeit, die wir in dieser Folge üben: einen Fund so aufschreiben, dass andere ihn verstehen und handeln können. Ob du später im Sicherheitsteam arbeitest, einen Penetrationstest beauftragst oder einfach deiner IT eine verdächtige Beobachtung meldest – immer kommt es darauf an, klar zu sagen: Was habe ich gesehen? Wo? Wie lässt es sich nachvollziehen? Wie schlimm ist es? Und was schlage ich vor?

Der Bürovergleich: Ein guter Report ist wie eine gute Meldung an den Hausmeister. Nicht „Irgendwo tropft es“, sondern „Im dritten Stock, vor dem Besprechungsraum 3.2, tropft Wasser aus der Decke, seit heute Morgen, ein Eimer steht drunter, die Elektroleitung darüber sollte geprüft werden.“ Der Hausmeister weiß dann sofort, was zu tun ist.

Kommen wir zum Praxisblock. Deine Aufgabe: Wähle eine geführte Übungsmaschine, zum Beispiel den TryHackMe-Raum „Basic Pentesting“ oder die Hack-The-Box-Starting-Point-Maschine „Meow“. Beide sind so aufgebaut, dass sie dich Schritt für Schritt durch die ersten Phasen eines Tests führen: Ziel finden, Ports scannen, Dienste erkennen, erste Schwachstelle entdecken. Du musst kein Profi sein; die Plattformen geben dir Hinweise. Nachdem du die Maschine abgeschlossen hast, schreibst du einen Kurzreport über maximal zwei Seiten: Zusammenfassung, Ziel und Umfang, offene Ports und Dienste, gefundene Schwachstelle mit Nachweis, Auswirkung und Empfehlung zur Behebung. Die Vorlage und die Anleitung findest du in den Shownotes.

Drei Merksätze: Erstens, ein Fehler in einer Bibliothek kann tausende Systeme gleichzeitig betreffen. Zweitens, ein Patch allein reicht manchmal nicht – wenn Geheimnisse abgeflossen sein könnten, müssen sie ausgetauscht werden. Drittens, ein guter Bericht ist genauso wichtig wie der Fund selbst.

In der nächsten Folge wird es dunkel. Wir schauen uns die Conti-Ransomware-Gruppe an – und was passiert ist, als ein ukrainischer Forscher im Jahr 2022 die internen Chats der Erpresser veröffentlichte. Plötzlich konnte man lesen, wie ein Verbrechen wie ein Unternehmen organisiert wird: mit Abteilungen, Gehältern, Urlaub und Betriebsausflügen. Es ist die Anatomie des Blackhat.

---

## Shownotes & How-to: Geführte Übungsmaschine und Kurzreport

**Ziel:** Du durchläufst einen kleinen, geführten Sicherheitscheck und schreibst einen verständlichen Bericht über deine Erkenntnisse.

**Voraussetzungen:** Kostenloses Konto bei TryHackMe oder Hack The Box, Browser. Ein eigenes Betriebssystem ist nicht nötig, wenn du die webbasierte Angreifer-Umgebung (TryHackMe AttackBox bzw. HTB Pwnbox) nutzt.

**Zeit:** 60–120 Minuten.

**Sicherheitsregel:** Greife ausschließlich die Übungsmaschine an, die dir in der Plattform für deinen Raum zugewiesen wurde. Verwende keine echten Zugangsdaten und veröffentliche keine Flag-Werte.

### Schritt 1: Übungsmaschine starten

Variante A – TryHackMe:

1. Auf <https://tryhackme.com> anmelden.
2. Den Raum **Basic Pentesting** öffnen.
3. Die **AttackBox** starten (kostenlos, zeitlich begrenzt) oder die eigene VM über das TryHackMe-VPN verbinden.
4. Die IP-Adresse der Zielmaschine aus der Raumansicht notieren.

Variante B – Hack The Box:

1. Auf <https://www.hackthebox.com> anmelden.
2. **Starting Point** öffnen und die Maschine **Meow** starten.
3. Die bereitgestellte Pwnbox oder deine eigene VM mit VPN nutzen.

### Schritt 2: Mit Notizen arbeiten

Lege eine Datei `labs/guided-box-report.md` an. Notiere bei jedem Schritt:

```text
Datum:
Ziel-IP:
Scope: nur diese Übungsmaschine

1. Erkundung
   - Befehl:
   - Beobachtung:

2. Offene Ports und Dienste
   - Port:
   - Dienst/Version:
   - Wie erkannt? (z. B. nmap -sV)

3. Gefundene Schwachstelle
   - Was ist verwundbar?
   - Nachweis (Screenshot, Konsolenausgabe, kurze Beschreibung)

4. Auswirkung
   - Was könnte ein Angreifer damit tun?

5. Empfehlung
   - Wie behebt man es?
```

Die Plattform führt dich mit Aufgaben und Hinweisen. Wenn du einen Schritt nicht verstehst, lies die Hinweise oder schau dir eine Erklärung an – aber übernimm keine Lösung, die du nicht erklären kannst.

### Schritt 3: Report schreiben

Schreibe am Ende einen Bericht von maximal zwei Seiten. Verwende diese Struktur:

```markdown
# Kurzbericht: <Name der Übungsmaschine>

## 1. Zusammenfassung
In 3–5 Sätzen: Was wurde geprüft, was war das wichtigste Ergebnis?

## 2. Auftrag und Umfang
- Ziel: <IP / Maschinenname>
- Zeitraum:
- Erlaubnis: Übungsplattform, Raum <Name>

## 3. Befunde
### 3.1 <Titel des Befunds, z. B. „Veralteter Dienst auf Port 21“>
- Schweregrad: niedrig / mittel / hoch / kritisch (kurze Begründung)
- Beobachtung:
- Nachweis:
- Auswirkung:
- Empfehlung:

## 4. Empfehlungen auf einen Blick
1.
2.
3.

## 5. Anhang
Verwendete Befehle, Screenshots, Quellen
```

### Schritt 4: Gegenlesen

Lies deinen Bericht so, als wärst du ein Kollege aus der Buchhaltung, der keine Hacker-Ausbildung hat. Verstehst du jedes Wort? Sind die Empfehlungen konkret? Was würdest du als Erstes tun?

**Erfolgskontrolle:** Die Maschine ist abgeschlossen, dein Bericht hat alle fünf Abschnitte, und jemand ohne Vorwissen kann verstehen, was zu tun ist. Die Flag-Werte selbst gehören nicht in den Bericht.

**Hinweis:** Auf TryHackMe und Hack The Box gibt es offizielle oder von der Community erstellte Write-ups. Lies sie erst nach deinem eigenen Versuch und vergleiche deine Notizen.

---

## Quellen

- CISA: „OpenSSL ‘Heartbleed’ vulnerability (CVE-2014-0160)“ (Alert TA14-098A) – <https://www.cisa.gov/news-events/alerts/2014/04/08/openssl-heartbleed-vulnerability-cve-2014-0160>
- OpenSSL: Security Advisory vom 7. April 2014 – <https://www.openssl.org/news/secadv/20140407.txt>
- Heartbleed.com – <https://heartbleed.com>
- Wikipedia: „Heartbleed“ – <https://en.wikipedia.org/wiki/Heartbleed>
- CERT/CC: Vulnerability Note VU#720951 – <https://www.kb.cert.org/vuls/id/720951>
- TryHackMe: Raum „Basic Pentesting“ – <https://tryhackme.com/>
- Hack The Box: Starting Point „Meow“ – <https://www.hackthebox.com/>
