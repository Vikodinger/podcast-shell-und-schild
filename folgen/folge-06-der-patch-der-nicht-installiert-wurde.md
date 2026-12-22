# Folge 06 – Der Patch, der nicht installiert wurde

**Thema:** Web-Security – wie Webseiten funktionieren und wo sie typischerweise brechen  
**Echter Fall:** Der Equifax-Datenleck von 2017  
**Praxisaufgabe:** Zwei Labs in der PortSwigger Web Security Academy lösen  
**Audio:** ca. 6 Minuten

---

## Audio-Skript

Stell dir vor, in deiner Firma gibt es ein Fenster im Erdgeschoss. Vor sechs Monaten hat der Hersteller ein neues Sicherheitsglas herausgebracht und allen Kunden geschrieben: „Bitte tauscht das Glas aus, es gibt da ein Problem.“ Die Bestellung liegt in der Schublade, das Glas steht im Lager, aber eingebaut hat es niemand. Und dann kommt jemand vorbei, drückt gegen das alte Glas, es zerspringt, und er spaziert durchs Büro, als wäre er bei euch angestellt.

Bei Equifax ist genau das passiert – nur digital. Equifax ist eine der größten Wirtschaftsauskunfteien der Welt. Wenn du in den USA einen Kredit beantragst, entscheidet oft auch Equifax mit, wie vertrauenswürdig du bist. Die Firma hatte ein Online-Portal, über das Verbraucher Streitfälle einreichen konnten. Dieses Portal lief auf einem Web-Framework namens Apache Struts.

Im März 2017 wurde eine schwere Sicherheitslücke in Apache Struts bekannt: CVE-2017-5638. Über eine präparierte Anfrage an eine verwundbare Struts-Anwendung konnte ein Angreifer Code auf dem Server ausführen. Der Hersteller veröffentlichte ein Update. Bei Equifax wurde dieses Update jedoch nicht eingespielt. Laut der US-Handelsaufsicht FTC hatte das Sicherheitsteam sogar angeordnet, alle verwundbaren Systeme innerhalb von 48 Stunden zu patchen – aber niemand prüfte, ob das auch wirklich geschah. Zwischen Mai und Juli 2017 nutzten Angreifer die Lücke aus und griffen auf große Mengen personenbezogener Daten zu. Equifax bemerkte den Angriff erst Ende Juli und informierte die Öffentlichkeit am 7. September 2017.

Das Ausmaß war gewaltig: Daten von etwa 147,9 Millionen Amerikanerinnen und Amerikanern, dazu rund 15,2 Millionen Briten und etwa 19.000 Kanadier. Namen, Geburtsdaten, Sozialversicherungsnummern, Adressen, teils Kreditkartendaten. Im Jahr 2019 einigte sich Equifax mit der US-Handelsaufsicht FTC, der Verbraucherschutzbehörde CFPB und den Bundesstaaten auf einen Vergleich von mindestens 575 Millionen Dollar, der auf bis zu 700 Millionen Dollar anwachsen konnte. Es ist bis heute einer der teuersten Datenlecks der Geschichte.

Was mich daran besonders beschäftigt: Es war keine exotische Superwaffe. Es war eine bekannte Schwachstelle, für die es seit Monaten einen Patch gab. Man könnte sagen: Der Fehler war nicht nur technisch. Der Fehler war organisatorisch. Niemand hatte den Überblick, welche Software wo lief, wer für das Patchen zuständig war und wie dringend das war.

Und jetzt der Bürovergleich: Eine Webseite ist wie ein Empfangstresen. Du gibst deinen Namen an, sagst, was du willst, und der Mitarbeiter hinter dem Tresen holt die passende Akte. Aber wenn der Tresen nicht prüft, was du sagst, kann er Dinge tun, die er nie tun sollte. Du sagst nicht „Ich hätte gern meine Akte“, sondern vielleicht „Ich hätte gern alle Akten“ – und wenn die Anwendung nicht sauber ist, bekommst du sie.

Die zwei wichtigsten Fehlerklassen heißen SQL-Injection und Cross-Site Scripting. Bei SQL-Injection baust du in eine Eingabe etwas ein, das die Datenbankabfrage umlenkt. Bei Cross-Site Scripting schmuggelst du Skriptcode in eine Seite, der dann im Browser eines anderen Nutzers läuft. Beide sind seit Jahrzehnten bekannt, beide stehen in den OWASP Top 10, und beide tauchen immer noch regelmäßig auf. Das ist wie mit dem offenen Fenster: Alle wissen, dass man es schließen muss. Getan wird es erst, wenn jemand kommt und es macht.

Was heißt das für dich im Büro? Erstens: Updates sind keine lästige Pflicht, sondern Sicherheitsarbeit. Wenn die IT sagt „Wir müssen patchen“, ist das kein Grund, sich zu beschweren, sondern ein Grund, Danke zu sagen. Zweitens: Wenn du eine Webseite oder ein Formular entwickeln lässt, frage nicht nur, ob es schön aussieht, sondern ob Eingaben geprüft und Ausgaben sicher kodiert werden. Drittens: Je mehr Daten du speicherst, desto größer der Schaden, wenn sie wegkommen. Datensparsamkeit ist keine Bürokratie, sondern Risikomanagement.

Kommen wir zum Praxisblock. Deine Aufgabe: Löse zwei Labs in der PortSwigger Web Security Academy. Das ist eine kostenlose Lernplattform der Firma hinter Burp Suite, und die Labs sind ausdrücklich zum Üben gedacht. Das erste Lab dreht sich um SQL-Injection: Du sollst Produkte sichtbar machen, die eigentlich nicht veröffentlicht sind. Das zweite Lab dreht sich um Reflected Cross-Site Scripting: Du sollst in einer Suchfunktion einen harmlosen Skript-Test unterbringen. Du lernst dabei, mit Burp Suite Anfragen abzufangen und zu verändern. Und du schreibst zu jedem Lab auf, wo die Ursache lag und wie man sie behebt. Die Anleitung steht in den Shownotes.

Drei Merksätze: Ein bekannter Patch, der nicht installiert wird, ist wie ein offenes Fenster mit Warnschild. Webseiten müssen jede Eingabe misstrauisch behandeln. Und: Je länger ein Angriff unentdeckt bleibt, desto größer der Schaden – Equifax brauchte Wochen, um den Einbruch zu bemerken.

In der nächsten Folge geht es um Colonial Pipeline, eine der wichtigsten Benzinpipelines der USA. Im Mai 2021 musste die Firma den Betrieb stoppen, weil ein Angreifer über einen alten VPN-Zugang ins Netz gekommen war. Fünf Tage lang. Und ein einziges Passwort reichte.

---

## Shownotes & How-to: Zwei PortSwigger-Labs lösen

**Ziel:** Du kannst HTTP-Anfragen mit Burp Suite abfangen und verändern, zwei klassische Web-Schwachstellen praktisch erkennen und die passende Behebung erklären.

**Voraussetzungen:** Browser, kostenloses Konto bei PortSwigger, Internet. Burp Suite Community Edition ist in Kali vorinstalliert; alternativ von <https://portswigger.net/burp/communitydownload> herunterladen.

**Zeit:** 45–75 Minuten.

**Sicherheitsregel:** Die Labs sind ausdrücklich zum Üben freigegeben. Wende die Techniken nicht auf echte Webseiten an. Ein SQL-Injection- oder XSS-Test gegen eine fremde Seite ist ein Angriff und kann strafbar sein.

### Schritt 1: Burp Suite vorbereiten

1. Starte Burp Suite Community Edition. Falls gefragt: **Temporary project** und **Use Burp defaults** wählen.
2. Öffne den Reiter **Proxy** → **Intercept** und stelle sicher, dass „Intercept is on“ aktiviert ist.
3. Klicke auf **Open browser**. Burp startet einen eigenen Chromium-Browser, der bereits korrekt über Burp läuft. (Das ist der einfachste Weg, weil Zertifikate und Proxy automatisch passen.)
4. Melde dich im Burp-Browser bei deinem PortSwigger-Konto an.

### Schritt 2: Lab 1 – SQL-Injection

1. Öffne im Burp-Browser: <https://portswigger.net/web-security/sql-injection/lab-retrieve-hidden-data>
2. Klicke auf **Access the lab**. Es öffnet sich ein Shop mit einer Kategorieauswahl.
3. Wähle eine Kategorie, z. B. „Gifts“. In der URL erscheint der Parameter `category=Gifts`.
4. In Burp unter **Proxy → HTTP history** den Request ansehen und mit Rechtsklick an **Repeater** senden.
5. Im Repeater änderst du den Wert von `category` schrittweise. Probiere zuerst ein einfaches Anführungszeichen (`'`) an den Wert anzuhängen und sende die Anfrage mit **Send**. Beobachte die Antwort: Gibt es einen SQL-Fehler? Wie viele Produkte werden angezeigt?
6. Das Ziel des Labs ist, ein nicht veröffentlichtes Produkt anzuzeigen. Nutze die Hinweise und den **Solution**-Button auf der Lab-Seite, wenn du feststeckst. Wichtig ist, dass du den Effekt in der Antwort siehst.
7. Notiere: Welche SQL-Abfrage könnte der Server gebaut haben? Warum hat deine Veränderung sie beeinflusst?

### Schritt 3: Lab 2 – Reflected XSS

1. Öffne: <https://portswigger.net/web-security/cross-site-scripting/reflected/lab-html-context-nothing-encoded>
2. Klicke auf **Access the lab**.
3. Nutze die Suchfunktion des Shops und gib einen harmlosen Test wie `<script>alert(1)</script>` ein. Das Lab ist genau dafür gebaut, dass dieser Test funktioniert.
4. Beobachte, ob der Browser einen Alert zeigt. Wenn nicht, prüfe, ob der Test wirklich in der Antwort der Seite landet, und schaue dir die HTML-Ausgabe an.
5. Notiere: Warum wird der eingegebene Text als Code ausgeführt, obwohl er nur eine Suche sein sollte? Welche zwei Maßnahmen verhindern das? (Ausgabe kodieren; Inhalte nur als Text behandeln.)

### Schritt 4: Kurzbericht schreiben

Lege `labs/web-security.md` an. Für jedes Lab:

- **Symptom:** Was hast du beobachtet?
- **Ursache:** Welche Eingabe wurde wie unsicher verarbeitet?
- **Behebung:** Konkrete Maßnahme (z. B. parametrisierte SQL-Abfragen, Prepared Statements, Kontextabhängiges Output-Encoding, Content Security Policy als zusätzliche Schicht)
- **Merksatz:** Ein Satz, den du dir merkst

**Erfolgskontrolle:** Beide Labs zeigen das geforderte Ergebnis, und dein Bericht nennt zu jedem Lab Ursache und Behebung.

**Weiterführend:** PortSwigger hat kostenlose Lernpfade zu SQL-Injection, XSS und Access Control. Nach den zwei Labs sind das die nächsten sinnvollen Übungen.

---

## Quellen

- FTC: „Equifax to Pay $575 Million as Part of Settlement with FTC, CFPB, and States Related to 2017 Data Breach“ (22. Juli 2019) – <https://www.ftc.gov/news-events/news/press-releases/2019/07/equifax-pay-575-million-part-settlement-ftc-cfpb-states-related-2017-data-breach>
- FTC: Verfahrensseite „Equifax, Inc.“ – <https://www.ftc.gov/legal-library/browse/cases-proceedings/172-3203-equifax-inc>
- Wikipedia: „2017 Equifax data breach“ – <https://en.wikipedia.org/wiki/2017_Equifax_data_breach>
- NIST NVD: CVE-2017-5638 – <https://nvd.nist.gov/vuln/detail/CVE-2017-5638>
- PortSwigger Web Security Academy: SQL-Injection-Lab – <https://portswigger.net/web-security/sql-injection/lab-retrieve-hidden-data>
- PortSwigger Web Security Academy: Reflected-XSS-Lab – <https://portswigger.net/web-security/cross-site-scripting/reflected/lab-html-context-nothing-encoded>
