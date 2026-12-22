# Folge 08 – Das Steuerprogramm-Update, das Firmen löschte

**Thema:** Active Directory, Windows-Domänen und laterale Bewegung  
**Echter Fall:** NotPetya, 27. Juni 2017  
**Praxisaufgabe:** Eine kleine Active-Directory-Domäne mit Windows Server und Client aufbauen  
**Audio:** ca. 6 Minuten

---

## Audio-Skript

Stell dir vor, in eurem Büro gibt es einen Hausmeister, der für alle Abteilungen einen Generalschlüssel hat. Er kommt in die Buchhaltung, in die IT, in die Chefetage, in jeden Serverraum. Das ist praktisch, weil er überall putzen kann. Aber wenn jemand seinen Schlüssel stiehlt, kann diese Person plötzlich auch überall putzen – oder eben nicht nur putzen.

Genau dieses Prinzip steckt hinter Active Directory, dem zentralen Verzeichnisdienst von Microsoft. In fast jedem größeren Unternehmen hängen die Windows-Rechner an einer Domäne. Ein Benutzer meldet sich einmal an und bekommt je nach Gruppe Rechte: Die Buchhalterin darf auf das Buchhaltungslaufwerk, der IT-Administrator auf die Server. Active Directory verwaltet Benutzer, Gruppen, Computer und Richtlinien. Es ist das Nervensystem eines Windows-Netzwerks.

Und jetzt zur Geschichte. Wir schreiben den 27. Juni 2017. In der Ukraine nutzen fast alle Unternehmen eine Buchhaltungssoftware namens M.E.Doc. Die Entwicklerfirma wird gehackt – nach Erkenntnissen der Ermittler bereits seit April 2017. Die Angreifer schleusen eine manipulierte Version in den Update-Mechanismus ein. Kunden laden also ein offizielles Update herunter, und mit diesem Update kommt eine Schadsoftware auf ihre Rechner. Sie heißt NotPetya.

NotPetya tarnt sich als Ransomware, also als Erpressersoftware, die Daten verschlüsselt und Lösegeld verlangt. Tatsächlich ist es ein Zerstörungswerkzeug: Die Daten sind danach praktisch unwiederbringlich verschlüsselt. Und es verbreitet sich rasant. Innerhalb von Minuten bis Stunden springt es von Rechner zu Rechner. Es nutzt eine bekannte Sicherheitslücke in Windows, EternalBlue, die eigentlich schon im März 2017 gepatcht worden war. Es stiehlt Zugangsdaten mit einer angepassten Version des Tools Mimikatz. Und es nutzt ganz normale Windows-Administrationswerkzeuge wie PsExec und WMI, um sich auf anderen Rechnern auszuführen.

Für viele Unternehmen wurde es eine Katastrophe. Besonders bekannt ist der Fall Maersk, die größte Containerreederei der Welt. Bei Maersk fielen Tausende Systeme aus. Das Unternehmen musste nach eigenen Angaben rund 45.000 Computer, 4.000 Server und 2.500 Anwendungen neu aufsetzen – innerhalb von etwa zehn Tagen. Der Schaden wird auf 250 bis 300 Millionen Dollar geschätzt. Weltweit gehen Schätzungen davon aus, dass NotPetya Schäden in zweistelliger Milliardenhöhe verursacht hat. Im Februar 2018 machte die US-Regierung die russische Armee für den Angriff verantwortlich.

Jetzt die Übertragung in dein Büro. In einer Windows-Domäne ist ein normaler Benutzerkonto nicht dasselbe wie ein Domänen-Administrator. Aber wenn ein Angreifer erst einmal auf einem Rechner ist, sucht er nach Möglichkeiten, sich weiterzubewegen: schwach gespeicherte Passwörter, alte Konten, überall gleiche lokale Administratorpasswörter, zu viele Rechte. Das ist wie ein Dieb, der in einem Bürogebäude nicht nur den Schlüssel für ein Zimmer findet, sondern gleich ein ganzes Schlüsselbrett. NotPetya musste nicht jedes Unternehmen einzeln hacken. Es hat sich durch die vorhandenen Netzwerke und Rechte gefressen.

Was kannst du als Büromensch daraus mitnehmen? Erstens: Updates sind Vertrauenssache. Wenn du ein Update installierst, vertraust du dem Hersteller. Umso wichtiger ist es, dass Hersteller ihre Update-Systeme schützen – und dass Firmen nicht blind alles installieren, was aus einer unbekannten Quelle kommt. Zweitens: Weniger Rechte bedeuten weniger Schaden. Der Praktikant braucht kein Domänen-Administrator-Konto. Der Buchhalter nicht die Rechte des IT-Leiters. Drittens: Netzwerke brauchen Trennwände. Wenn ein infizierter Laptop aus der Buchhaltung die Produktion oder der Serverraum erreicht, ist das wie ein Brand, der durch offene Brandschutztüren läuft.

Kommen wir zum Praxisblock. Diesmal wird es ein bisschen größer: Du baust deine eigene kleine Windows-Domäne. Du installierst Windows Server 2022 als Evaluierungsversion in einer virtuellen Maschine, richtest die Rolle Active Directory-Domänendienste ein und machst den Server zum Domänencontroller mit der Domäne `lab.local`. Dann legst du eine Organisationseinheit, einen Benutzer und eine Gruppe an. Danach installierst du einen Windows-Client, trittst der Domäne bei und meldest dich mit dem Domänenbenutzer an. Zum Schluss schaust du dir an, welche Gruppenmitgliedschaften der Benutzer hat und welche Anmeldungen im Sicherheitsprotokoll stehen. Das klingt nach viel, aber die Schritt-für-Schritt-Anleitung in den Shownotes führt dich durch. Und wenn dir das zu schwer ist, kannst du alternativ den TryHackMe-Room „Active Directory Basics“ machen.

Drei Merksätze für diese Folge: Active Directory ist das Nervensystem vieler Firmennetze – und damit ein Top-Ziel für Angreifer. Ein gestohlener Administratorzugang ist wie ein Generalschlüssel. Und: Wer weniger Rechte hat, kann auch weniger Schaden anrichten.

In der nächsten Folge geht es zurück ins Jahr 2014. Ein Fehler in einer Bibliothek namens OpenSSL steckte in unzähligen Servern im ganzen Internet. Mit ein paar präparierten Paketen konnte man den Speicher von Servern auslesen. Der Name der Lücke: Heartbleed. Und die Geschichte zeigt, warum saubere Fehlerberichte und schnelle Aufklärung so wertvoll sind.

---

## Shownotes & How-to: Eine kleine Active-Directory-Domäne aufbauen

**Ziel:** Du verstehst die Grundbegriffe einer Windows-Domäne und hast selbst einen Domänencontroller, einen Benutzer und einen beigetretenen Client eingerichtet.

**Voraussetzungen:** VirtualBox mit mindestens 8 GB freiem RAM (besser 16 GB), ca. 60 GB freier Festplattenplatz. Windows Server 2022 Evaluierungsversion von der Microsoft-Evaluierungsseite und Windows 10/11 Enterprise Evaluierung als Client. Beides sind zeitlich begrenzte Testversionen für Lernzwecke.

**Zeit:** 90–150 Minuten.

**Sicherheitsregel:** Beide VMs laufen in einem Host-only-Netz und haben keinen Zugriff auf dein echtes Firmennetz. Verwende keine echten Passwörter oder Firmendaten. Ein separates Übungsnetz (`192.168.56.0/24`) ist dein Schutz.

### Schritt 1: Host-only-Netz vorbereiten

1. Lege in VirtualBox unter **Datei → Werkzeuge → Netzwerkmanager → Host-only-Netzwerke** ein Netz an, falls noch keins existiert (typisch `192.168.56.0/24`).
2. Erstelle die Server-VM. Netzwerk: **Host-only Adapter**. 4 GB RAM, 2 CPUs, 40 GB Platte.
3. Installiere Windows Server 2022 (Desktop Experience). Während der Installation vergibst du ein Administratorpasswort, das du dir notierst.

### Schritt 2: Server als Domänencontroller einrichten

1. Melde dich als Administrator an. Öffne die Netzwerkeinstellungen und setze eine statische IP:
   - IP: `192.168.56.10`
   - Subnetz: `255.255.255.0`
   - Gateway: leer lassen (Host-only-Netz)
   - DNS: `127.0.0.1` (nach der Domänenerstellung; vorher `192.168.56.10`)
2. Benenne den Server in `DC01` um und starte neu:

```powershell
Rename-Computer -NewName "DC01" -Restart
```

3. Öffne PowerShell als Administrator und installiere die Rolle:

```powershell
Install-WindowsFeature -Name AD-Domain-Services -IncludeManagementTools
```

4. Erstelle eine neue Gesamtstruktur:

```powershell
Install-ADDSForest -DomainName "lab.local"
```

Das Skript fragt nach einem DSRM-Passwort (ein separates Wiederherstellungskennwort). Danach startet der Server neu. Die Anmeldung erfolgt jetzt als `LAB\Administrator`.

### Schritt 3: Benutzer, Gruppe und OU anlegen

Auf dem Domänencontroller in PowerShell:

```powershell
New-ADOrganizationalUnit -Name "Mitarbeiter" -Path "DC=lab,DC=local"

New-ADUser -Name "Max Muster" `
  -SamAccountName "max.muster" `
  -UserPrincipalName "max.muster@lab.local" `
  -Path "OU=Mitarbeiter,DC=lab,DC=local" `
  -AccountPassword (Read-Host -AsSecureString "Passwort für max.muster") `
  -Enabled $true

New-ADGroup -Name "IT-Admins" `
  -GroupScope Global `
  -Path "OU=Mitarbeiter,DC=lab,DC=local"

Add-ADGroupMember -Identity "IT-Admins" -Members "max.muster"
```

Prüfe das Ergebnis:

```powershell
Get-ADUser -Filter * -SearchBase "OU=Mitarbeiter,DC=lab,DC=local"
Get-ADGroupMember -Identity "IT-Admins"
```

### Schritt 4: Client installieren und beitreten

1. Erstelle eine zweite VM mit Windows 10/11 Enterprise Evaluation. Netzwerk: **Host-only Adapter**, 4 GB RAM, 2 CPUs.
2. Installiere Windows und melde dich lokal als Administrator an.
3. Setze den DNS-Server auf die IP des Domänencontrollers (`192.168.56.10`).
4. Öffne PowerShell als Administrator und prüfe die Verbindung:

```powershell
ping 192.168.56.10
Resolve-DnsName lab.local
```

5. Tritt der Domäne bei und starte neu:

```powershell
Add-Computer -DomainName "lab.local" -Credential "LAB\Administrator" -Restart
```

Gib bei der Aufforderung das Administratorpasswort des Domänencontrollers ein.

### Schritt 5: Domänenbenutzer testen und Logs ansehen

Melde dich am Client als `LAB\max.muster` an. Öffne dann PowerShell und führe aus:

```powershell
whoami
whoami /groups
gpresult /R
klist
```

Beobachte:

- `whoami /groups`: In welchen Gruppen ist der Benutzer? (u. a. „IT-Admins“ und „Domänenbenutzer“)
- `gpresult /R`: Welche Gruppenrichtlinien wurden angewendet?
- `klist`: Welche Kerberos-Tickets besitzt der Benutzer?

Zum Schluss auf dem Domänencontroller die Sicherheitsprotokolle ansehen. In der Ereignisanzeige unter **Windows-Protokolle → Sicherheit** nach den Ereignis-IDs 4624 (erfolgreiche Anmeldung) und 4625 (fehlgeschlagene Anmeldung) suchen. Alternativ in PowerShell:

```powershell
Get-WinEvent -FilterHashtable @{LogName='Security'; Id=4624,4625} -MaxEvents 10 |
  Format-Table TimeCreated, Id, LevelDisplayName -AutoSize
```

### Notieren

Schreibe in `labs/active-directory.md`:

1. Was ist eine Domäne, was ein Domänencontroller?
2. Welche Rechte hat `max.muster` durch die Gruppe `IT-Admins`?
3. Warum ist ein Domänen-Administrator-Konto so gefährlich, wenn es kompromittiert wird?
4. Welche drei Maßnahmen begrenzen die Ausbreitung eines Angreifers in einer Domäne? (z. B. Least Privilege, LAPS für lokale Admin-Passwörter, Segmentierung, tiered administration, MFA)

**Erfolgskontrolle:** Der Client ist Mitglied von `lab.local`, die Anmeldung als `LAB\max.muster` klappt, und im Sicherheitsprotokoll findest du die Anmeldung.

**Alternative bei wenig RAM:** TryHackMe-Room „Active Directory Basics“ – dort wird die Domäne gestellt.

---

## Quellen

- CISA: „Petya Ransomware“ (Alert TA17-181A, aktualisiert 15. Februar 2018) – <https://www.cisa.gov/news-events/alerts/2017/07/01/petya-ransomware>
- Wired: „The Untold Story of NotPetya, the Most Devastating Cyberattack in History“ (2018) – <https://www.wired.com/story/notpetya-cyberattack-ukraine-russia-code-crashed-the-world/>
- White House: Statement on NotPetya attribution (Februar 2018) – <https://trumpwhitehouse.archives.gov/briefings-statements/statement-press-secretary-25/>
- New York Fed: Staff Report „The Economic Impact of NotPetya“ (Schätzungen zu Maersk) – <https://www.newyorkfed.org/medialibrary/media/research/staff_reports/sr937.pdf>
- Cisco Talos: „The MeDoc Connection“ – <https://blog.talosintelligence.com/the-medoc-connection/>
- TryHackMe: Room „Active Directory Basics“ – <https://tryhackme.com/>
