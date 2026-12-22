# Folge 02 – Als das Telefonbuch des Internets ausfiel

**Thema:** Netzwerke von null – DNS, IP-Adressen, Ports und Pakete  
**Echter Fall:** Der DDoS-Angriff auf Dyn am 21. Oktober 2016 (Mirai-Botnetz)  
**Praxisaufgabe:** Eigenen Netzwerkverkehr mit Wireshark mitschneiden und erklären  
**Audio:** ca. 5–6 Minuten

---

## Audio-Skript

Stell dir vor, du willst morgens um acht bei deiner Bank anrufen. Du hast die Nummer, du hast ein Telefon, du hast Geld auf dem Konto. Aber die Auskunft sagt: „Diese Nummer existiert nicht.“ Du rufst die Auskunft nochmal an. Wieder nichts. Nach zehn Minuten stellst du fest: Nicht dein Telefon ist kaputt, nicht die Bank ist weg. Die Auskunft selbst liegt flach.

Genau das ist am 21. Oktober 2016 im Internet passiert. Und zwar nicht bei einer kleinen Klitsche, sondern beim DNS-Anbieter Dyn. DNS – Domain Name System – ist das Telefonbuch des Internets. Wenn du in deinen Browser „twitter.com“ tippst, fragt dein Rechner beim DNS nach: „Welche IP-Adresse gehört zu diesem Namen?“ Erst dann kann er die Seite erreichen. Menschen merken sich Namen, Computer brauchen Nummern. DNS übersetzt dazwischen.

An diesem Oktobertag griffen Unbekannte Dyn mit mehreren aufeinanderfolgenden Distributed-Denial-of-Service-Angriffen an. Bei einem DDoS wird nicht ein einzelner Rechner gekapert, sondern eine riesige Menge von Rechnern schickt gleichzeitig sinnlose Anfragen, bis der Dienst unter der Last zusammenbricht. Die Angreifer hatten sich dafür eine Armee aus dem Internet der Dinge gebaut: Überwachungskameras, digitale Videorekorder, Router, Drucker, Babyfone. Viele davon liefen mit Standardpasswörtern wie „admin“ oder „1234“ und waren nie aktualisiert worden.

Diese Geräte wurden von der Schadsoftware Mirai befallen. Mirai ist berühmt dafür, dass sie nicht besonders clever war, sondern einfach riesig. Die Botnetz-Betreiber haben die Geräte ferngesteuert und auf Dyns DNS-Server gerichtet. Das Ergebnis: Für Stunden waren Dienste wie Twitter, Netflix, Spotify, Reddit, GitHub und viele andere in Teilen der USA und Europas nicht erreichbar. Nicht weil diese Firmen gehackt wurden, sondern weil niemand mehr ihre Adresse finden konnte.

Und hier kommt der Bürovergleich: Stell dir vor, euer Firmengebäude steht noch, alle Kollegen sind da, die Kaffeemaschine läuft. Aber die interne Telefonanlage ist tot. Niemand erreicht mehr die Buchhaltung, den IT-Support oder den Chef. Die Firma ist nicht zerstört – sie ist nur nicht mehr auffindbar. Genau so fühlte sich das Internet an diesem Tag an.

Was lernt man daraus? Erstens: Netzwerke sind keine Magie, sondern eine Kette von Übersetzungen. Name, Adresse, Port, Dienst. Wenn du diese Kette verstehst, verstehst du, warum ein Angriff auf eine einzige Stelle riesige Folgen haben kann. Zweitens: Alles, was im Netz hängt, ist ein möglicher Angriffspunkt. Auch die Kamera über der Bürotür, der Drucker im Flur oder der Router im Besprechungsraum. Drittens: Standardpasswörter sind wie ein Schlüssel, der unter der Fußmatte liegt. Man muss nicht einbrechen, man muss nur hinlangen.

Für dich als Büromensch heißt das nicht, dass du sofort alle Geräte wegwerfen musst. Aber du kannst drei Dinge tun: Geräte kaufen, die Updates bekommen. Standardpasswörter ändern. Und unnötige Geräte aus dem Gäste-WLAN oder aus dem Internet nehmen. Das ist keine Panikmache, das ist Handwerk.

Jetzt zum Praxisblock. Deine Aufgabe: Schneide deinen eigenen Netzwerkverkehr mit und erkläre, was du siehst. Du öffnest Wireshark in deiner Linux-VM, lässt dir deine IP-Adresse und dein Gateway anzeigen, rufst eine DNS-Abfrage für example.com auf und schaust im Mitschnitt nach, wie aus dem Namen eine IP-Adresse wird. Danach schickst du ein Ping-Paket los und guckst dir die ICMP-Pakete an. Und schließlich öffnest du eine HTTPS-Seite und beobachtest den TLS-Handshake. Du wirst sehen: Der Name der Seite ist noch sichtbar, aber der Inhalt ist verschlüsselt. Genau wie ein Briefumschlag, auf dem die Adresse steht, während der Brief drinnen geschützt ist. Die genaue Anleitung steht in den Shownotes.

Drei Merksätze für diese Folge: DNS ist das Telefonbuch des Internets. Ports sind die Türen eines Computers – und jede offene Tür ist eine Frage, ob sie wirklich offen sein muss. Und ein Botnetz braucht keine High-Tech-Waffen, sondern nur viele schlecht gesicherte Geräte.

In der nächsten Folge reisen wir zurück in das Jahr 1988. Ein Student namens Robert Tappan Morris programmiert einen kleinen Wurm, der sich selbst weiterverbreitet. Eigentlich eine harmlose Idee. Tatsächlich legt er damit einen großen Teil des damaligen Internets lahm – und wird zum ersten Menschen, der nach dem Computer Fraud and Abuse Act verurteilt wird. Es ist die Geschichte von einem Programm, das genau das getan hat, was man ihm gesagt hat. Nur leider nicht das, was gemeint war.

---

## Shownotes & How-to: Deinen Netzwerkverkehr lesen

**Ziel:** Du kannst DNS-, ICMP- und TLS-Pakete im Mitschnitt finden und erklären, was auf welcher Netzwerkschicht passiert.

**Voraussetzungen:** Deine Linux-VM aus Folge 1, ca. 1 GB freier Speicher.

**Zeit:** 30–45 Minuten.

### Schritt 1: Netzkonfiguration notieren

Öffne ein Terminal und führe aus:

```bash
ip -br addr
ip route
```

Notiere in deinem Lernprotokoll:

- Name des Interfaces (z. B. `eth0` oder `enp0s3`)
- Deine IP-Adresse mit Präfix (z. B. `10.0.2.15/24`)
- Das Standard-Gateway (z. B. `10.0.2.2`)
- Den DNS-Server (z. B. `10.0.2.3`; steht oft in `/etc/resolv.conf`)

### Schritt 2: Wireshark installieren und starten

```bash
sudo apt update
sudo apt install -y wireshark dnsutils
sudo wireshark
```

Wähle das Interface aus Schritt 1 aus und starte mit dem blauen Hai-Symbol die Aufzeichnung.

### Schritt 3: DNS-Abfrage beobachten

1. In einem zweiten Terminal:

```bash
dig example.com
```

2. In Wireshark oben in die Filterleiste `dns` eingeben und Enter drücken.
3. Klicke eine `Standard query A example.com` an. Klappe in der Detailansicht „Domain Name System (query)“ auf.
4. Suche die passende Antwort (`Standard query response A example.com`) und notiere die IP-Adresse, die für `example.com` zurückkommt.
5. Stoppe die Aufzeichnung über das rote Quadrat.

**Frage an dich:** Welche IP-Adresse hätte dein Browser ohne DNS nicht gefunden?

### Schritt 4: ICMP (Ping) sichtbar machen

1. Neue Aufzeichnung starten.
2. Im zweiten Terminal:

```bash
ping -c 4 example.com
```

3. In Wireshark `icmp` filtern. Du siehst je vier Echo Requests und Echo Replies.
4. Notiere: Was ist der Unterschied zwischen dem DNS-Paket und dem Ping-Paket? (Antwort: DNS fragt einen Server nach einem Namen; Ping testet mit zwei IP-Adressen, ob sie erreichbar sind.)

### Schritt 5: TLS-Handshake ansehen

1. Neue Aufzeichnung starten.
2. Im Terminal:

```bash
curl -I https://example.com
```

3. Stoppe die Aufzeichnung und filtere:

```
tls.handshake.type == 1
```

Das sind Client-Hello-Pakete: Der Browser beziehungsweise `curl` sagt dem Server, welche TLS-Versionen und Verschlüsselungsverfahren er unterstützt. Bei modernen Verbindungen ist der Inhalt der Website danach für dich als Mitschneider nicht mehr lesbar.

4. Filtere zusätzlich `tcp.port == 443` und vergleiche die Paketgrößen mit einem HTTP-Aufruf. Was fällt auf?

**Erfolgskontrolle:** In deinem Protokoll stehen für alle drei Beobachtungen die Pakettypen, die beteiligten Ports und eine Erklärung in einem Satz.

**Sicherheitsregel:** Mitschneiden darfst du nur in deinem eigenen Labor oder in Netzen, in denen du dazu berechtigt bist. Wireshark auf dem eigenen virtuellen Adapter ist ein sicherer Start.

---

## Quellen

- The Verge: „How an army of vulnerable gadgets took down the web today“ (21. Oktober 2016) – <https://www.theverge.com/2016/10/21/13362354/dyn-dns-ddos-attack->
- Wikipedia: „2016 Dyn cyberattack“ – <https://en.wikipedia.org/wiki/2016_Dyn_cyberattack>
- Krebs on Security: „Who is Anna-Senpai, the Mirai Worm Author?“ (Januar 2017) – <https://krebsonsecurity.com/2017/01/who-is-anna-senpai-the-mirai-worm-author/>
- Cloudflare: „Inside Mirai the infamous IoT botnet: A retrospective analysis“ – <https://blog.cloudflare.com/inside-mirai-the-infamous-iot-botnet-a-retrospective-analysis/>
- Krebs on Security: „Hacked Cameras, DVRs Powered Today’s Massive Internet Outage“ (2016) – <https://krebsonsecurity.com/2016/10/hacked-cameras-dvrs-powered-todays-massive-internet-outage/>
