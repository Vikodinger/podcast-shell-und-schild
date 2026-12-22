# Folge 03 – Der Student, der das Internet lahmlegte

**Thema:** Linux, Windows, Benutzer, Rechte und was ein Betriebssystem zusammenhält  
**Echter Fall:** Der Morris Worm vom 2. November 1988  
**Praxisaufgabe:** OverTheWire „Bandit“ – Level 0 bis 10 lösen  
**Audio:** ca. 6 Minuten

---

## Audio-Skript

Stell dir vor, du schickst im Büro eine Rundmail an alle Kollegen: „Bitte leitet diese Nachricht an alle weiter, die ihr kennt.“ Klingt harmlos. Jetzt stell dir vor, jeder Empfänger leitet sie nicht nur an seine Kontakte weiter, sondern an alle Kontakte aller Kontakte, und das immer wieder. Nach kurzer Zeit versinkt die Firma in Kopien derselben Nachricht. Das Postfach ist voll, der Drucker druckt nur noch diese eine Mail, und niemand kann mehr arbeiten.

Genau so ungefähr muss man sich den Morris Worm vorstellen. Wir schreiben das Jahr 1988. Das Internet ist noch klein, überschaubar, vor allem Universitäten, Forschungseinrichtungen und Militär sind vernetzt. Am 2. November gegen halb neun abends bringt ein Programm auf einem Computer am Massachusetts Institute of Technology ein Programm in Umlauf, das sich selbst kopiert und weiterverbreitet. Ein Wurm. Anders als ein Virus braucht er kein Wirtsprogramm, er ist ein eigenständiges Programm, das über Netzwerke von Rechner zu Rechner kriecht.

Der Autor heißt Robert Tappan Morris. Er ist 23 Jahre alt, Doktorand an der Cornell University und ein ausgesprochen talentierter Informatiker. Er hat den Wurm nicht gebaut, um Daten zu stehlen oder Computer zu zerstören. Es war eher ein Experiment: Wie weit verbreitet sich so ein Programm im damaligen Internet? Um seine Spuren zu verwischen, startet er es von einem Rechner am MIT aus, nicht von seinem eigenen Rechner in Ithaca.

Der Wurm nutzt mehrere bekannte Schwachstellen in Unix-Systemen. Er probiert schwache Passwörter aus, er nutzt Fehler im Mail-Programm Sendmail und im Finger-Dienst. Und er hat einen eingebauten Fehler: Er fragt vor der Installation, ob der Rechner schon befallen ist. Blöd nur, dass die Antwort manchmal „nein“ lautet, obwohl er schon drauf ist. Dann installiert er sich mehrfach, und jeder Wurm kopiert sich weiter. Das Ergebnis: Innerhalb von 24 Stunden sind nach Schätzungen des FBI rund 6.000 der damals etwa 60.000 vernetzten Computer betroffen. Universitäten wie Harvard, Princeton, Stanford und Berkeley, aber auch NASA und das Lawrence Livermore National Laboratory. Das Netz kriecht, Mails hängen tagelang, manche Institute trennen ihre Rechner für eine Woche komplett vom Netz.

Morris wird schnell überführt. 1989 wird er angeklagt, 1990 verurteilt – als erster Mensch überhaupt nach dem Computer Fraud and Abuse Act von 1986. Das Gericht spricht keine Gefängnisstrafe aus. Er bekommt eine Geldstrafe von 10.050 Dollar, drei Jahre Bewährung und 400 Stunden gemeinnützige Arbeit. Später wird er Professor am MIT und Mitgründer des Start-up-Beschleunigers Y Combinator. Aber sein Experiment hat die Sicherheitswelt wachgerüttelt. Nur wenige Tage nach dem Vorfall entsteht in Pittsburgh das erste Computer Emergency Response Team, kurz CERT.

Was bedeutet das für dich im Büro? Eine ganze Menge. Erstens: Ein Programm tut, was du hineinschreibst, nicht, was du gemeint hast. Der Wurm war ein Experiment, das außer Kontrolle geraten ist. Zweitens: Betriebssysteme sind nicht schwarze Kisten. Wer weiß, wie Benutzer, Rechte und Dienste funktionieren, versteht auch, wie Angriffe laufen. Der Wurm hat nicht mit Zauberei funktioniert, sondern mit drei Dingen: schwachen Passwörtern, schlecht konfigurierten Diensten und einem Programmfehler.

Und hier kommt der Bürovergleich: In einer Firma gibt es einen Unterschied zwischen „ich darf diesen Raum betreten“ und „ich darf diese Akte lesen“. Genau das sind Benutzerrechte. Der Praktikant darf nicht die Gehaltsabrechnung ändern, der Buchhalter nicht die Serverkonfiguration. Wenn jeder alles darf, ist das wie ein Büro ohne Türen.

Für diese Folge üben wir an genau dieser Basis. Deine Aufgabe: Löse die ersten elf Level von OverTheWire Bandit. Das ist ein kostenloses Lernspiel, bei dem du dich per SSH auf einen Übungsrechner verbindest und dich von Level zu Level durch kleine Linux-Rätsel arbeitest. Am Anfang sind die Aufgaben bewusst einfach: eine Datei lesen, eine Datei mit einem komischen Namen öffnen, versteckte Dateien finden, nach einer Datei mit bestimmten Eigenschaften suchen. Mit jedem Level lernst du ein Stück Kommandozeile: `ls`, `cat`, `file`, `find`, `grep`, `sort`, `uniq`, `strings`, `base64`. Das klingt trocken, ist aber das Handwerk, auf dem alles andere aufbaut. Die genaue Anleitung und die wichtigsten Hinweise stehen in den Shownotes.

Merksätze für diese Folge: Erstens: Ein Programm tut, was du schreibst – nicht unbedingt, was du willst. Zweitens: Rechte und Benutzer sind die Türen und Schlüssel eines Betriebssystems. Drittens: Wer die Kommandozeile beherrscht, kann Systeme verstehen, statt nur Knöpfe zu drücken.

In der nächsten Folge geht es um ein einziges Stück Code, das in tausenden Programmen steckte und im Dezember 2021 die Sicherheitswelt in Alarmbereitschaft versetzte. Der Name: Log4Shell. Und die Geschichte zeigt, warum moderne Software wie ein Bürogebäude ist, in dem niemand mehr weiß, wer eigentlich die Kaffeemaschine geliefert hat.

---

## Shownotes & How-to: OverTheWire Bandit, Level 0–10

**Ziel:** Du beweglichst dich sicher auf der Linux-Kommandozeile und kannst Dateien finden, lesen und einfache Textoperationen anwenden.

**Voraussetzungen:** Ein Terminal (Linux-VM, macOS oder PowerShell mit SSH). Ein Zettel oder eine Datei für dein Lernprotokoll.

**Zeit:** 45–90 Minuten.

**Regel:** Die Lösungen sind nur für dich. Veröffentliche keine erbeuteten Passwörter und keine Flag-Werte.

### Verbindung aufnehmen

```bash
ssh bandit0@bandit.labs.overthewire.org -p 2220
```

Das Passwort für den Start ist `bandit0`. Du landest als Benutzer `bandit0` auf dem Übungsrechner.

### Die ersten Level – mit Hinweisen

Die genaue Aufgabenbeschreibung steht auf jedem Level in der Datei `README` oder direkt in der Ausgabe. Lies sie zuerst. Hier sind die Werkzeuge, mit denen du weiterkommst:

| Von Level | Aufgabe in Kurzform | Werkzeuge / Hinweis |
|---|---|---|
| 0 → 1 | Passwort steht in der Datei `readme` | `ls`, `cat readme` |
| 1 → 2 | Datei heißt `-` | `cat ./-` |
| 2 → 3 | Datei mit Leerzeichen im Namen | `cat "./spaces in this filename"` |
| 3 → 4 | Versteckte Datei | `ls -la`, dann `cat .hidden` |
| 4 → 5 | Einzige für Menschen lesbare Datei | `file ./*`, dann die Textdatei mit `cat` lesen |
| 5 → 6 | Datei mit 1033 Bytes, nicht ausführbar | `find inhere -type f -size 1033c ! -executable` |
| 6 → 7 | Datei gehört `bandit7`, Gruppe `bandit6`, 33 Bytes | `find / -user bandit7 -group bandit6 -size 33c 2>/dev/null` |
| 7 → 8 | Passwort steht in `data.txt` neben dem Wort „millionth“ | `grep millionth data.txt` |
| 8 → 9 | Einzige Zeile, die nur einmal vorkommt | `sort data.txt \| uniq -u` |
| 9 → 10 | Zeilen mit mehreren `=` vor lesbarem Text | `strings data.txt \| grep '==='` |
| 10 → 11 | Base64-kodierte Datei | `base64 -d data.txt` |

### Lernprotokoll führen

Lege eine Datei `bandit-notizen.md` an. Für jedes Level notiere:

1. Was war die Aufgabe?
2. Welchen Befehl habe ich benutzt?
3. Was bedeutet jede Option des Befehls? (z. B. `-la`, `-type f`, `2>/dev/null`)
4. Was war die Lösungsidee in einem Satz?

### Nächster Schritt

Wenn du bei Level 11 angekommen bist, hast du die Grundlagen. Versuche danach, die Level 11 bis 20 ohne Hinweise zu lösen, und lies bei Bedarf die Manpages mit `man befehl`.

**Erfolgskontrolle:** Du erreichst `bandit11` und kannst jede Zeile deines Lernprotokolls erklären.

**Sicherheitsregel:** Das ist ein Übungsrechner, der ausdrücklich für Bandit bereitgestellt wird. Verwende die gelernten Befehle nicht auf fremden Systemen.

---

## Quellen

- FBI: „Morris Worm“ – <https://www.fbi.gov/history/famous-cases/morris-worm>
- Wikipedia: „Morris worm“ – <https://en.wikipedia.org/wiki/Morris_worm>
- Cornell Alumni: „The ‘Morris Worm’: A Notorious Chapter of the Internet’s Infancy“ – <https://alumni.cornell.edu/cornellians/morris-worm/>
- MIT: „The Robert Morris Internet Worm“ (Zeitdokumente) – <https://groups.csail.mit.edu/mac/classes/6.805/articles/morris-worm.html>
- OverTheWire: Bandit – <https://overthewire.org/wargames/bandit/>
