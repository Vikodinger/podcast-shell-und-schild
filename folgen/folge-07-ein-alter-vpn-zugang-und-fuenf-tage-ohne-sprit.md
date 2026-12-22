# Folge 07 – Ein alter VPN-Zugang und fünf Tage ohne Sprit

**Thema:** Netzwerk- und Systemangriffe verstehen – VPN, MFA, Segmentierung und ARP  
**Echter Fall:** Der Ransomware-Angriff auf Colonial Pipeline im Mai 2021  
**Praxisaufgabe:** Einen ARP-Spoofing-Angriff in einer Übungs-Capture erkennen  
**Audio:** ca. 6 Minuten

---

## Audio-Skript

Stell dir vor, du arbeitest in einem großen Bürogebäude. Irgendwann vor Jahren gab es einen Hintereingang für Lieferanten. Den Schlüssel dafür hat mal ein Mitarbeiter bekommen, der längst in Rente ist. Die Tür wurde nie zugemauert, das Schloss nie gewechselt. Eines Nachts steht jemand an dieser Tür, schließt auf und geht durchs Gebäude, als wäre er hier zu Hause.

Bei Colonial Pipeline war es im Mai 2021 so ähnlich – nur mit einem VPN-Zugang. Colonial betreibt eine der größten Benzin- und Kerosinpipelines der USA, rund 8.850 Kilometer lang, von Texas bis in den Südosten des Landes. Am 7. Mai 2021 stellte die Firma fest, dass ein Angreifer in ihr Computersystem eingedrungen war. Der Zugang führte über ein altes VPN-Konto, das laut Aussage des damaligen CEO vor dem US-Senat nur mit einem Passwort geschützt war – ohne Mehrfaktor-Authentifizierung. Das Konto war eigentlich nicht mehr für den normalen Betrieb gedacht, aber es war noch aktiv.

Hinter dem Angriff steckte die Ransomware-Gruppe DarkSide. Die Angreifer stahlen rund 100 Gigabyte Daten und verschlüsselten Systeme. Colonial schloss die Pipeline vorsorglich komplett ab, weil man nicht sicher sagen konnte, wie weit der Angriff reichte. Das hatte massive Folgen: Tankstellen im Südosten der USA gingen leer aus, Menschen hamsterten Benzin, die Preise stiegen, und die US-Regierung rief den Notstand aus. Colonial zahlte schließlich 75 Bitcoin, damals etwa 4,4 Millionen Dollar, an die Erpresser. Einen Monat später gelang es dem US-Justizministerium, einen Teil davon wieder einzufangen: rund 2,3 Millionen Dollar.

Jetzt nimm das nicht als Hollywood-Geschichte, sondern als Handwerksunterricht. Drei Dinge sind hier schiefgelaufen. Erstens: Ein alter Zugang war noch aktiv. Zweitens: Dieser Zugang hatte keine Mehrfaktor-Authentifizierung. Drittens: Ein kompromittiertes IT-System konnte offenbar weitreichende Auswirkungen auf den Betrieb haben. Wenn ein einziger gestohlener Passwort-Login genügt, um ein ganzes Land in Schwierigkeiten zu bringen, dann ist das keine Frage von Pech. Das ist eine Frage von Architektur.

Und hier kommt der ARP-Teil, den wir uns heute ansehen. ARP ist ein Protokoll, das in jedem lokalen Netzwerk läuft. Stell dir vor, in einem Büro hängt an der Wand eine Liste: „Zimmer 1 gehört Frau Müller, Zimmer 2 gehört Herrn Meyer.“ Wenn du jemanden im Flur suchst, fragst du: „Wer hat Zimmer 2?“ Und jemand antwortet: „Ich! Meine Tür ist die mit der Nummer 2.“ Dein Gehirn merkt sich: Zimmer 2 = diese Tür. Genau das macht ein Computer mit ARP: Er ruft in die Runde: „Wer hat die IP-Adresse 192.168.56.1?“ Und die zugehörige Netzwerkkarte antwortet mit ihrer MAC-Adresse. Diese Zuordnung merkt sich der Computer in seiner ARP-Tabelle.

Das Problem: ARP hat kein Vertrauen und keine Prüfung. Jeder kann antworten. Ein Angreifer im selben Netzwerk kann also sagen: „Hallo Opfer, ich bin der Router, meine MAC-Adresse ist die und die.“ Wenn das Opfer das glaubt, schickt es seinen gesamten Verkehr zuerst an den Angreifer. Der kann ihn weiterleiten und dabei mitlesen. Das nennt man ARP-Spoofing oder Man-in-the-Middle. Und genau deshalb ist es so wichtig, dass ein Netzwerk nicht darin besteht, dass alle mit allen reden und jeder jedem glaubt.

Für dich im Büro heißt das: Wenn du im Homeoffice oder im Gäste-WLAN sitzt, bist du in einem gemeinsamen Netz. Wenn deine Firma ein internes WLAN für alle Geräte hat, in dem auch der Drucker, die Überwachungskamera und der Laptop des Praktikanten hängen, dann ist das wie ein Großraumbüro ohne Trennwände. Netzsegmentierung ist nichts anderes als der gesunde Menschenverstand für Netzwerke: Gäste getrennt von internen Systemen, Produktion getrennt von Verwaltung, kritische Anlagen getrennt vom Internetzugang.

Kommen wir zum Praxisblock. Wir bauen heute nichts nach, was du gegen fremde Netze einsetzen könntest. Stattdessen lernst du, einen Angriff zu erkennen. Im Materialordner liegt eine kleine, künstlich erzeugte Wireshark-Capture namens `folge-07-arp-spoofing.pcap`. Sie zeigt den ARP-Verkehr in einem Labor mit der IP 192.168.56.1 als Router. Am Anfang antwortet der Router mit einer bestimmten MAC-Adresse. Später taucht plötzlich eine andere MAC-Adresse für dieselbe IP auf. Deine Aufgabe: Öffne die Datei in Wireshark, filtere nach ARP und finde heraus, welche IP-Adresse von zwei verschiedenen MAC-Adressen beansprucht wird. Schau dir danach an, wohin das Opfer seinen Datenverkehr schickt. Und überlege, welche zwei Schutzmaßnahmen du in einem Firmennetz einbauen würdest. Die Anleitung steht in den Shownotes.

Drei Merksätze für heute: Alte Konten sind wie alte Hintertüren – sie müssen geschlossen werden. Ein Passwort allein ist keine starke Tür, erst Mehrfaktor-Authentifizierung macht sie stabil. Und im Netzwerk gilt: Nicht jeder darf jedem glauben.

In der nächsten Folge geht es um NotPetya, den zerstörerischsten Cyberangriff der Geschichte. Eine ukrainische Steuersoftware bekommt ein Update – und plötzlich stehen bei Maersk 45.000 Computer still. Wir schauen uns an, warum ein einziger Domänen-Administrator-Zugang eine ganze Firma lahmlegen kann.

---

## Shownotes & How-to: ARP-Spoofing in einer Capture erkennen

**Ziel:** Du verstehst, wie ARP funktioniert, wie ein ARP-Spoofing-Angriff im Mitschnitt aussieht und wie man sich dagegen schützt.

**Voraussetzungen:** Wireshark in deiner Linux-VM, die Datei `material/folge-07-arp-spoofing.pcap` aus diesem Podcast-Ordner.

**Zeit:** 25–40 Minuten.

**Sicherheitsregel:** Die Capture ist künstlich und für Übungszwecke erstellt. Die IP-Adressen und MAC-Adressen sind erfunden. Du brauchst und sollst keine Spoofing-Werkzeuge gegen fremde Netze einsetzen.

### Hintergrund in 30 Sekunden

- **IP-Adresse:** logische Adresse eines Rechners, z. B. `192.168.56.101`.
- **MAC-Adresse:** physische Adresse der Netzwerkkarte, z. B. `02:00:00:00:00:01`.
- **ARP:** Protokoll, mit dem ein Rechner die MAC-Adresse zu einer bekannten IP-Adresse im lokalen Netz findet.
- **ARP-Cache:** Tabelle, in der diese Zuordnung kurz gespeichert wird.

### Schritt 1: Datei öffnen

In der Linux-VM, im Podcast-Ordner:

```bash
wireshark material/folge-07-arp-spoofing.pcap
```

Alternativ kannst du die Datei auf deinen normalen Rechner kopieren und dort mit Wireshark öffnen.

### Schritt 2: ARP-Pakete ansehen

1. Gib oben in die Filterleiste ein:

```
arp
```

2. Du siehst ARP-Requests (`Opcode 1`, „Who has …?“) und ARP-Replies (`Opcode 2`, „… is at …“).
3. Klicke ein Paket an und klappe in der Detailansicht „Address Resolution Protocol“ auf. Notiere die Felder:
   - `Sender IP address`
   - `Sender MAC address`
   - `Target IP address`
   - `Target MAC address`
   - Bei manchen Wireshark-Versionen heißen die Felder `arp.src.proto_ipv4`, `arp.src.hw_mac` usw.

### Schritt 3: Die Auffälligkeit finden

Filtere nur die ARP-Antworten:

```
arp.opcode == 2
```

Beantworte:

1. Welche MAC-Adresse wird für die IP `192.168.56.1` zuerst genannt?
2. Welche andere MAC-Adresse wird später für dieselbe IP genannt?
3. Welcher Rechner hat die zweite Antwort geschickt? Ist er der rechtmäßige Besitzer der IP?
4. Filtere zusätzlich nach dem Opfer und schau dir das ICMP-Paket an:

```
icmp
```

Prüfe bei dem Paket, welche **Ethernet-Zieladresse** (`Ethernet II → Destination`) verwendet wird. Ist das die MAC des Routers oder die des Angreifers?

**Auflösung:** In der Capture antwortet der echte Router `192.168.56.1` zunächst mit der MAC `02:00:00:00:00:fe`. Später schickt der Angreifer mit der MAC `02:00:00:00:00:66` eine ARP-Antwort, in der er behauptet, `192.168.56.1` zu sein. Das Opfer `192.168.56.101` übernimmt diese falsche Zuordnung und schickt sein ICMP-Paket an die MAC des Angreifers.

### Schritt 4: Schutzmaßnahmen notieren

Schreibe in dein Lernprotokoll:

- **Dynamic ARP Inspection (DAI):** Switches prüfen ARP-Pakete gegen eine vertrauenswürdige Zuordnung (DHCP Snooping).
- **Netzsegmentierung:** VLANs, getrennte Netze für Gäste, Büro, Produktion.
- **Port-Security / 802.1X:** Nur bekannte Geräte an Switch-Ports zulassen.
- **Monitoring:** Werkzeuge wie Zeek, IDS oder Wireshark-Regeln können doppelte ARP-Zuordnungen melden.
- **Endgeräte-Schutz:** ARP-Firewalls oder statische Einträge sind in großen Netzen aufwendig, in kritischen kleinen Netzen aber eine Option.

**Erfolgskontrolle:** Du nennst die IP, die von zwei MAC-Adressen beansprucht wird, und erklärst, warum das Opfer seinen Verkehr an den Angreifer schickt.

---

## Quellen

- Reuters: „One password allowed hackers to disrupt Colonial Pipeline, CEO tells senators“ (8. Juni 2021) – <https://www.reuters.com/business/colonial-pipeline-ceo-tells-senate-cyber-defenses-were-compromised-ahead-hack-2021-06-08/>
- The Hill: „Colonial Pipeline CEO grilled over ransomware attack“ (Juni 2021) – <https://thehill.com/policy/energy-environment/557381-colonial-pipeline-ceo-grilled-over-ransomware-attack/>
- U.S. Department of Justice: „Department of Justice Seizes $2.3 Million in Cryptocurrency Paid to the Ransomware Extortionists Darkside“ (7. Juni 2021) – <https://www.justice.gov/usao-ndca/pr/department-justice-seizes-23-million-cryptocurrency-paid-ransomware-extortionists>
- CISA: „DarkSide Ransomware: Best Practices for Preventing Business Disruption from Ransomware Attacks“ (AA21-131A) – <https://www.cisa.gov/news-events/cybersecurity-advisories/aa21-131a>
- Wikipedia: „Colonial Pipeline ransomware attack“ – <https://en.wikipedia.org/wiki/Colonial_Pipeline_ransomware_attack>
