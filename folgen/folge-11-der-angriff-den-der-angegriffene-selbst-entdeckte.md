# Folge 11 – Der Angriff, den der Angegriffene selbst entdeckte

**Thema:** Blau gegen Rot – Erkennung, Härtung und Incident Response  
**Echter Fall:** SolarWinds Supply-Chain-Angriff, 2020  
**Praxisaufgabe:** Einen Debian-Server härten und SSH-Fehlversuche im Log erkennen  
**Audio:** ca. 5–6 Minuten

---

## Audio-Skript

Stell dir vor, du arbeitest als Wachmann in einem Bürogebäude. Eines Morgens stellst du fest, dass jemand in deinem eigenen Spind war. Du bist alarmiert, rufst die Kollegen zusammen und fängst an, die Kameras auszuwerten. Dabei merkst du: Der Einbrecher ist nicht durch deine Tür gekommen. Er war schon drin, bevor du angefangen hast. Und er ist nicht nur bei dir. Er ist bei Hunderten Firmen und Behörden, weil er sich über ein vertrauenswürdiges Update eines großen Softwareherstellers eingeschlichen hat.

So ungefähr lässt sich der SolarWinds-Angriff beschreiben. SolarWinds ist ein US-amerikanischer Hersteller von IT-Verwaltungssoftware. Sein Produkt Orion wird von großen Unternehmen und Behörden genutzt, um Netzwerke, Server und Anwendungen zu überwachen. Im Dezember 2020 entdeckte die Sicherheitsfirma FireEye, dass ihr eigenes Netz angegriffen worden war. Bei der Untersuchung stellte sich heraus, dass die Angreifer über eine manipulierte Version von SolarWinds Orion in die Systeme gelangt waren. SolarWinds bestätigte den Vorfall am 13. Dezember 2020.

Der Trick war perfide: Die Angreifer hatten nicht die Kunden einzeln angegriffen. Sie hatten sich Zugang zu den Build-Systemen von SolarWinds verschafft und dort eine Schadkomponente in bestimmte Orion-Updates eingebaut. Als Kunden das offizielle Update installierten, bekamen sie unbemerkt die Hintertür mitgeliefert. Nach Angaben von SolarWinds könnten bis zu 18.000 Kunden die manipulierte Version heruntergeladen haben. Nur ein kleiner Teil davon wurde anschließend gezielt weiter angegriffen. Die US-Regierung machte später den russischen Auslandsgeheimdienst SVR verantwortlich.

Was ist daran für dich als Büromensch wichtig? Zunächst: FireEye hat nicht einfach gewartet, bis jemand anderes es merkt. Die Firma hat den Einbruch in die eigenen Systeme erkannt, untersucht, Spuren gesichert und daraus den größeren Zusammenhang erkannt. Das ist gelebte Incident Response: nicht die Schuld bei anderen suchen, sondern handeln, analysieren, informieren. Gleichzeitig zeigt SolarWinds die Grenzen des Vertrauens: Selbst ein signiertes Update von einem seriösen Hersteller kann kompromittiert sein. Du kannst nicht alles selbst prüfen. Aber du kannst dafür sorgen, dass du erkennst, wenn etwas nicht stimmt.

Und das ist der Kern der Blue Team-Arbeit. Blue Team, das sind die Verteidiger. Rote Teams greifen an, um Schwächen zu finden. Blaue Teams bauen Schutz, überwachen und reagieren. In einem Büro ist das wie folgt: Die rote Mannschaft ist der Testkunde, der prüft, ob er ohne Ausweis ins Gebäude kommt. Die blaue Mannschaft ist der Empfang, die Alarmanlage, die Kameras und die Feuerwehr, die wissen muss, wen sie wann anruft.

Was kannst du ganz konkret tun? Erstens: Wissen, was im Netz hängt. Welche Dienste sind von außen erreichbar? Welche Benutzerkonten gibt es? Welche Software läuft in welcher Version? Zweitens: Je weniger Angriffsfläche, desto besser. Kein unnötiger Dienst, kein Standardpasswort, keine Fernwartung ohne Mehrfaktor-Authentifizierung. Drittens: Logs lesen. Viele Angriffe hinterlassen Spuren – fehlgeschlagene Anmeldungen, neue Benutzer, ungewöhnliche Verbindungen. Wer nicht hinschaut, sieht sie nicht.

Kommen wir zum Praxisblock. Diesmal arbeitest du direkt an einem Linux-Server – deinem eigenen Debian-Homeserver oder einer frischen Debian-VM. Du installierst und aktivierst die Firewall UFW, stellst SSH auf Schlüssel um, deaktivierst die Passwort-Anmeldung und richtest Fail2ban ein. Fail2ban ist ein Programm, das Logdateien beobachtet und IP-Adressen sperrt, die zu viele fehlgeschlagene Anmeldeversuche machen. Danach versuchst du von einer zweiten VM aus ein paar Mal, dich mit falschem Passwort anzumelden, und schaust auf dem Server im SSH-Log und im Fail2ban-Status nach, ob die Versuche erkannt und gesperrt wurden. Die Anleitung steht in den Shownotes. Wichtig: Teste die neue Verbindung, bevor du die alte schließt, damit du dich nicht selbst aussperrst.

Drei Merksätze: Erstens, Verteidigung beginnt mit Sichtbarkeit – wer nicht überwacht, merkt nichts. Zweitens, Vertrauen ist gut, Überprüfung ist besser, auch bei Updates. Drittens, ein guter Wachmann reagiert nicht nur, sondern lernt aus jedem Vorfall.

In der nächsten und letzten Folge geht es um einen Menschen, dessen Geschichte wie ein Film klingt: Marcus Hutchins, der 2017 half, die WannaCry-Ransomware zu stoppen – und zwei Jahre zuvor selbst Malware geschrieben hatte. Wir reden über Verantwortung, zweite Chancen und darüber, wie du aus deiner Neugier eine legale Karriere machen kannst.

---

## Shownotes & How-to: Debian-Server härten und SSH-Log auswerten

**Ziel:** Du reduzierst die Angriffsfläche eines Linux-Servers, richtest eine automatische Sperre für SSH-Fehlversuche ein und kannst die zugehörigen Logs lesen.

**Voraussetzungen:** Eine Debian- oder Ubuntu-VM im Host-only-Netz, eine zweite VM (z. B. Kali) als Test-Client, ein Benutzerkonto mit `sudo`-Rechten.

**Zeit:** 45–60 Minuten.

**Sicherheitsregel:** Das ist dein eigener Server im eigenen Labor. Ändere SSH-Einstellungen nur auf Systemen, die du selbst verwaltest. Bevor du die Passwort-Anmeldung deaktivierst, richte unbedingt einen SSH-Schlüssel ein und prüfe den Login in einer zweiten Sitzung.

### Schritt 1: Firewall aktivieren

Auf dem Server:

```bash
sudo apt update
sudo apt install -y ufw fail2ban unattended-upgrades
sudo ufw default deny incoming
sudo ufw default allow outgoing
sudo ufw allow OpenSSH
sudo ufw enable
sudo ufw status verbose
```

Wichtig: `allow OpenSSH` muss vor `enable` gesetzt sein, sonst sperrst du dich aus.

### Schritt 2: Lauschende Dienste überprüfen

```bash
sudo ss -tulpn
```

Notiere jeden Dienst, der auf `0.0.0.0` oder `[::]` lauscht. Frage dich: Brauche ich ihn? Alles, was nicht gebraucht wird, kann deinstalliert oder deaktiviert werden.

### Schritt 3: Fail2ban konfigurieren und testen

1. Konfigurationsdatei anlegen:

```bash
sudo tee /etc/fail2ban/jail.local > /dev/null <<'EOF'
[sshd]
enabled = true
port = ssh
backend = systemd
maxretry = 3
findtime = 10m
bantime = 10m
EOF
```

2. Starten und prüfen:

```bash
sudo systemctl enable --now fail2ban
sudo systemctl restart fail2ban
sudo fail2ban-client status sshd
```

3. **Jetzt testen, solange Passwort-Login noch erlaubt ist.** Von der zweiten VM aus (ersetze die IP durch die deines Servers):

```bash
ssh wronguser@192.168.56.20
```

Gib dreimal ein falsches Passwort ein. Auf dem Server dann:

```bash
sudo fail2ban-client status sshd
sudo journalctl -u ssh --since "10 min ago" --no-pager | tail -n 30
```

Du solltest sehen, dass die IP des Test-Clients als „banned“ geführt wird und im SSH-Log fehlgeschlagene Passwortversuche stehen.

4. **Sperre wieder aufheben:** Der Test-Client ist jetzt für 10 Minuten gesperrt. Hebe die Sperre auf dem Server auf, bevor du weitermachst – sonst schlägt später `ssh-copy-id` fehl. Die IP des Clients findest du auf dem Client mit `ip -br addr`:

```bash
sudo fail2ban-client set sshd unbanip 192.168.56.XXX
```

### Schritt 4: SSH-Schlüssel und Passwort-Login abschalten

1. Lege auf dem **Server** einen Benutzer für den Schlüssel-Login an, falls er noch nicht existiert (im Beispiel heißt er `pruefer`):

```bash
sudo adduser pruefer
sudo usermod -aG sudo pruefer
```

2. Auf dem **Client** einen Schlüssel erzeugen, falls noch keiner existiert, und ihn auf den Server kopieren. `ssh-copy-id` fragt einmal nach dem Passwort von `pruefer`:

```bash
ssh-keygen -t ed25519 -C "labor-client"
ssh-copy-id pruefer@192.168.56.20
```

3. Prüfen, ob der Login mit Schlüssel funktioniert (neue Sitzung öffnen, nicht die alte schließen!):

```bash
ssh pruefer@192.168.56.20
```

4. Erst wenn das klappt, auf dem Server eine eigene Konfigurationsdatei anlegen:

```bash
sudo tee /etc/ssh/sshd_config.d/99-hardening.conf > /dev/null <<'EOF'
PasswordAuthentication no
KbdInteractiveAuthentication no
PermitRootLogin no
PubkeyAuthentication yes
EOF
```

5. Konfiguration testen und neu laden:

```bash
sudo sshd -t
sudo systemctl reload ssh
```

6. **Sofort in einer neuen Sitzung prüfen**, ob der Schlüssel-Login noch funktioniert. Schließe die alte Sitzung erst, wenn die neue erfolgreich ist.

### Schritt 5: Updates automatisieren

```bash
sudo dpkg-reconfigure --priority=low unattended-upgrades
```

Wähle „Yes“, damit Sicherheitsupdates automatisch installiert werden.

### Dokumentieren

Schreibe in `labs/hardening.md`:

- Welche Dienste waren vorher offen? Welche sind es jetzt?
- Wie hast du den Fail2ban-Test durchgeführt, und was stand im Log?
- Warum ist `sshd -t` vor dem Reload sinnvoll?
- Welche drei Maßnahmen würdest du als Nächstes umsetzen? (z. B. zentrale Logs, Monitoring, Backups, 2FA)

**Erfolgskontrolle:** `ufw status` zeigt „active“, Fail2ban hat den Fehlversuch erkannt, der SSH-Login per Schlüssel funktioniert und die Passwort-Anmeldung ist deaktiviert.

---

## Quellen

- SolarWinds: „An Investigative Update of the Cyberattack“ – <https://www.solarwinds.com/blog/an-investigative-update-of-the-cyberattack>
- SolarWinds: „New Findings From Our Investigation of SUNBURST“ – <https://www.solarwinds.com/blog/new-findings-from-our-investigation-of-sunburst>
- CISA: Emergency Directive 21-01 „Mitigate SolarWinds Orion Code Compromise“ – <https://www.cisa.gov/news-events/directives/ed-21-01-mitigate-solarwinds-orion-code-compromise-closed>
- CISA: „Advanced Persistent Threat Compromise of Government Agencies, Critical Infrastructure, and Private Sector Organizations“ (AA20-352A) – <https://www.cisa.gov/news-events/cybersecurity-advisories/aa20-352a>
- Wikipedia: „2020 United States federal government data breach“ – <https://en.wikipedia.org/wiki/2020_United_States_federal_government_data_breach>
- FireEye/Mandiant: „Highly Evasive Attacker Leverages SolarWinds Supply Chain to Compromise Multiple Global Victims With SUNBURST Backdoor“ – <https://www.mandiant.com/resources/blog/evasive-attacker-leverages-solarwinds-supply-chain-compromises-with-sunburst-backdoor>
