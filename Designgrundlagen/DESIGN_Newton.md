# Design-Ergänzung: Lernumgebung Newton-Verfahren

Version 0.2 · 21.12.2026 · ergänzt DESIGN.md 1.2

Änderungen in 0.2 nach dem ersten Prototyp: automatisches Zoomen im Newton-Film (§7.3), Regelaufschrieb als eigene Seite (§4.1), Startseite mit Motivation und ohne Zeitangaben (§10).

Es gilt DESIGN.md 1.2. Wo diese Ergänzung etwas anderes festlegt, hat sie Vorrang.

## 1. Was bleibt, was sich ändert

| Bereich | Entscheidung |
|---|---|
| Grundfarben, Schrift, Abstände, Buttons, Kartentypen | bleibt |
| Rückmeldungen, Barrierefreiheit, Ansprache („du“) | bleibt |
| Navigation | **neu:** Lernweg statt Kapitelliste (§3) |
| Nachschlagen | **neu:** Merkheft, das sich über die Seite legt, und ausführlicher Regelaufschrieb (§4) |
| Übergang zwischen Schritten | **neu:** fester Abschluss mit nächstem Schritt (§5) |
| Hilfen | **erweitert:** vier statt drei Stufen (§6) |
| Graphen | **erweitert:** feste Rollen für Tangente und Näherungen (§7) |
| Bewegtbild | **neu:** steuerbarer Newton-Film (§8) |
| Baumdiagramm, Vierfeldertafel, Migrationsablauf | entfällt hier |

## 2. Maßstab: Fragen aus Schülersicht

| Frage | Antwort der Oberfläche |
|---|---|
| Wo bin ich? | Lernweg mit markierter Station, darüber „Station 3 · Schritt 2 von 5“ |
| Was soll ich hier tun? | genau ein Arbeitsauftrag oben auf der Seite |
| Ich komme nicht weiter. | „Hilfe“ steht immer an derselben Stelle direkt unter der Aufgabe |
| Wie ging das nochmal? | „Merkheft“ oben rechts, auf jeder Seite; ausführlich im Regelaufschrieb unter „Nachschlagen“ im Lernweg |
| Wie komme ich zurück? | Merkheft schließen; die Aufgabe steht unverändert da |
| Bin ich fertig? | Abschlusskarte „Das hast du herausgefunden“ |
| Was kommt jetzt? | ein gefüllter Button, der das Ziel nennt: „Weiter: Formel herleiten“ |
| Wo war ich gestern? | Startseite: „Weiter bei Station 3, Schritt 2“ |

Grundregel: **Nachschauen verlässt nie die Aufgabe.**

## 3. Lernweg und Seitenaufbau

```
┌────────────────────────────────────────────────────────┐
│ Newton-Verfahren                          [ Merkheft ] │
├──────────────┬─────────────────────────────────────────┤
│ DEIN WEG     │ Station 3 · Schritt 2 von 5             │
│ ✓ 1 Problem  │ Tangente zeichnen                       │
│ ✓ 2 Suchen   │ Auftrag: ein Satz                       │
│ ● 3 Tangente │ ┌──────────────────┐  ┌───────────────┐ │
│   ✓ Vermuten │ │ Graph            │  │ Steuerung     │ │
│   ● Zeichnen │ │                  │  │ Werte         │ │
│   ○ Herleiten│ └──────────────────┘  └───────────────┘ │
│   ○ Merken   │ Antwort        [ Antwort prüfen ]       │
│   ○ Üben     │ Hilfe:  1   2   3   Erklärung           │
│ ○ 4 Rechnen  │                                         │
│ ○ 5 Scheitern│ [ Zurück ]     [ Weiter: Herleiten ]    │
└──────────────┴─────────────────────────────────────────┘
```

- **Eine Linie** verbindet die Stationen. Nur die aktuelle Station ist aufgeklappt und zeigt ihre Schritte.
- **Ein Schritt je Ansicht.** So entsteht keine lange Scrollseite. Ein Schritt enthält einen Auftrag und eine Darstellung.
- **Zustände:** bearbeitet (Haken), aktuell (gefüllter Punkt), offen (leerer Kreis), jeweils auch als Text für Vorleseprogramme. „Bearbeitet“ sagt nichts über richtig oder falsch.
- **Kern und Vertiefung:** Vertiefungen zweigen seitlich vom Weg ab und tragen das Wort „Vertiefung“. „Weiter“ folgt immer dem Kernweg; die Vertiefung ist ein zweiter, weißer Button. Umgesetzt ab Station 4: Vertiefungen stehen im Lernweg hinter den Kernschritten, heißen „Vertiefung 1 von 3“ statt „Schritt 7“ und zählen nicht für den Haken der Station. Jede Vertiefung bietet einen Rückweg zum Hauptweg.
- **Freier Zugang:** Alle Stationen sind anklickbar. Wer vorspringt, sieht einen Hinweis, worauf die Station aufbaut.
- **Tablet hochkant und Smartphone:** Statt der Leiste steht oben ein schmaler Balken „Station 3 von 7 · Schritt 2 von 5“. Antippen öffnet den Lernweg.

## 4. Merkheft

- Öffnet auf breiten Bildschirmen rechts neben oder über dem Inhalt, auf schmalen als ganze Ansicht mit „Zurück zur Aufgabe“. Eingaben, Graph und Scrollposition bleiben erhalten.
- Es füllt sich mit dem Lernweg: Nach jedem Sicherungspunkt kommt der Merkkasten hinzu, mit kurzem Hinweis am Merkheft-Button.
- Spätere Einträge sind nur mit Titel und Station sichtbar. „Trotzdem ansehen“ ist möglich, damit nichts gesperrt ist.
- Jeder Eintrag: Merksatz, kleines Bild, kurzes Beispiel, „Ausführlich in Station 3“.
- Dieser Link öffnet die Station mit einer festen Leiste: **„Zurück zu Station 5, Schritt 2“**. Sie bleibt, bis man sie nutzt oder schließt.
- Auch Auffrischungen aus dem Vorwissen-Check öffnen sich hier und nicht als neue Seite.
- Drucken: alle Merkkästen auf wenigen Seiten.

Einträge: Nullstelle und Näherung · Tangente aufstellen · Idee des Verfahrens · Iterationsvorschrift · Abbruch und Probe · guter Startwert · Fälle des Scheiterns.

Das Merkheft ist auch im Lernweg unter „Nachschlagen“ erreichbar.

### 4.1 Regelaufschrieb

- Eigene Seite, im Lernweg unter „Nachschlagen“ direkt unter dem Merkheft. Das Merkheft verweist mit „Ausführlicher Regelaufschrieb“ darauf.
- Dieselben Einträge in derselben Reihenfolge wie im Merkheft und **auf demselben Stand**: Was im Merkheft noch fehlt, steht hier nur als „Kommt in Station … dazu“. Kein Vorab-Ansehen, denn der Regelaufschrieb ist die Sicherung des Erarbeiteten.
- Ausführlicher als das Merkheft, im Stil eines Heftaufschriebs: Begriff, Merkkasten, Herleitung in Kurzform, vollständig durchgerechnetes Beispiel, bei Bedarf Skizze.
- Gedacht zum Abschreiben ins Heft oder zum Ausdrucken. Beim Drucken erscheinen nur die erarbeiteten Einträge, ohne Lernweg und Buttons.
- Jeder Eintrag nennt die Station, in der er erarbeitet wurde, mit „In der Station ansehen“ und Rücksprungleiste.

## 5. Abschluss eines Schritts

Jeder Schritt endet gleich:
1. **„Das hast du herausgefunden“** in ein bis zwei Sätzen
2. **„Als Nächstes“** in einem Satz, der den Grund für den nächsten Schritt nennt
3. **Button** mit Ziel im Namen

Beispiel: „Die Tangente trifft die x-Achse näher an der Nullstelle.“ → „Bisher hast du das abgelesen. Jetzt berechnen wir die Stelle genau.“ → „Weiter: Formel herleiten“

Die Karte erscheint nach der bearbeiteten Aufgabe oder nach dem Lesen der Erklärung. Ein dezentes „Schritt überspringen“ ist immer vorhanden. Es gibt keine automatische Weiterleitung.

## 6. Hilfen

- Eine Leiste direkt unter der Aufgabe: „1 Denkanstoß · 2 Ansatz · 3 Teilschritt · Erklärung“.
- Geöffnete Hilfen bleiben untereinander stehen, damit der Gedankengang lesbar bleibt.
- Neutrale Gestaltung ohne Warnfarbe. Hilfe nutzen ist normal.
- Nach zwei erfolglosen Versuchen nennt die Rückmeldung die nächste Hilfe und hebt sie mit einer Kontur hervor.
- **Falsche Antwort:** Die Rückmeldung sagt, was nicht stimmt, und gibt einen konkreten **Tipp** zur gewählten Antwort, der zum richtigen Ergebnis führt. Typische Fehler (Vorzeichen, Zähler und Nenner vertauscht, Funktionswert statt Steigung) werden eigens erkannt. Ein bloßes „Schau noch einmal“ reicht nicht. Der erste Tipp gibt eine Richtung und verrät die Lösung nicht, ein genauerer folgt ab dem zweiten Fehlversuch. Zu grob gerundete Werte werden als Rundungsproblem gemeldet.
- **Vorhersage oder Schätzung:** Weicht sie ab, ist die Rückmeldung neutral (grau, ohne Kreuz) und zählt nicht als Fehlversuch. Ein Tipp führt weiter.
- **Richtige Antwort:** Die Rückmeldung nennt das Ergebnis und erklärt unter **„Warum?“**, weshalb es gilt, bei Rechnungen mit dem Rechenweg. Das gilt auch für Auswahlfragen und Zuordnungen.
- **Brüche:** Jeder Quotient wird als Bruch gesetzt, nie als a/b oder a : b. Das gilt für Aufgaben, Hilfen, Rückmeldungen, Merkheft und Regelaufschrieb. Verbale Anweisungen wie „teile durch 2“ bleiben erlaubt.
- Die Erklärung bekommt mehr Platz: Bild oder Newton-Film, Rechnung, Begründung, danach eine Aufgabe mit anderen Zahlen.

## 7. Graphen

### 7.1 Feste Rollen

| Objekt | Farbe | Zusätzliches Merkmal |
|---|---|---|
| Graph von f | Indigo `#4255C7` | durchgezogen, beschriftet |
| Tangente, f′ | Petrol `#087C73` | gestrichelt, beschriftet |
| aktuelle Näherung xₙ | Orange `#B45309` | gefüllter Punkt |
| nächste Näherung xₙ₊₁ | Orange `#B45309` | leerer Ring |
| gesuchte Nullstelle | Dunkel `#172033` | Raute, erst nach der Entdeckung sichtbar |
| frühere Näherungen | Grau `#64748B` | kleiner, mit x₀, x₁ beschriftet |

Dieselben Farben gelten in Formel, Tabelle und Text: f(xₙ) indigo, f′(xₙ) petrol, xₙ orange. Kontrast auf Weiß mindestens 5,0 : 1, auf der Erkunden-Tönung mindestens 4,5 : 1 (für Graph, Tangente und Näherung berechnet).

### 7.2 Verknüpfte Darstellungen

Graph, Rechnung und Wertetabelle zeigen immer denselben Schritt. Wer eine Tabellenzeile antippt, sieht die zugehörige Tangente. Das verbindet Bild und Formel.

### 7.3 Automatisch zoomen

Nach zwei bis drei Schritten liegen die Punkte optisch aufeinander. Der Newton-Film zoomt deshalb **automatisch** mit: Der erste Schritt zeigt den ganzen Graphen, ab dem zweiten wird der Ausschnitt so gewählt, dass alte Näherung, neue Näherung und Nullstelle gerade hineinpassen. Der Übergang ist eine weiche Kamerafahrt (rund 0,75 s, bei reduzierter Bewegung sofort).

- Die Nullstelle ist mit einer schwarzen Raute markiert, damit sichtbar bleibt, wie der Schnittpunkt der Tangente an sie heranrückt. Eine Legende unter dem Graphen erklärt Raute und Punkte.
- Unter dem Graphen steht der Vergrößerungsfaktor („etwa 329-fach vergrößert“). Ein kleines Übersichtsbild zeigt den Ausschnitt.
- Zwei Schalter: „Automatisch zoomen“ (Standard) und „Ganze Ansicht“. Der gewählte ist hervorgehoben.
- Nebenbei wird sichtbar, dass Graph und Tangente im Kleinen kaum zu unterscheiden sind.

### 7.4 Startwert-Landkarte

Ein Farbband unter der x-Achse zeigt, zu welcher Nullstelle ein Startwert führt: A Blau `#2F5DB3`, B Magenta `#B0307A`, C Braun `#8A5A2B`, zusätzlich mit Buchstabe und Muster. Weil Blau dem Indigo ähnelt, ist der Graph in dieser Ansicht dunkel statt indigo.

## 8. Bewegtbild: Newton-Film statt fertiger Videos

**Entscheidung:** Die Annäherung der Tangenten wird als steuerbare Animation direkt in der Lernumgebung gezeigt.

| | Newton-Film | eingebundenes Video |
|---|---|---|
| Tempo selbst bestimmen | Schritt für Schritt, vor und zurück | nur anhalten und spulen |
| Funktion und Startwert ändern | ja | nein |
| Offline und ohne fremde Dienste | ja | nur mit großer Zusatzdatei |
| Bezug zu Formel und Tabelle | läuft gleichzeitig mit | nein |

**Ablauf eines Schritts:** Punkt auf dem Graphen → Tangente wächst → Schnittpunkt mit der x-Achse erscheint → senkrecht hoch zum Graphen → nächster Schritt.

- Steuerung: „Abspielen“, „Schritt vor“, „Schritt zurück“, „Neu starten“. Kein automatischer Start.
- Dauer je Teilbewegung etwa 600 bis 900 ms. Das weicht bewusst von den 120 bis 200 ms für Bedienelemente ab, weil man der Bewegung folgen soll.
- Bei reduzierter Bewegung erscheinen die Zustände ohne Animation.
- Zu jedem Zustand steht ein kurzer Satz, was gerade passiert.
- Der Film erscheint **nach** der eigenen Vermutung oder in Hilfestufe 4, damit er die Entdeckung nicht vorwegnimmt.

**Optional:** ein selbst gesprochenes Erklärvideo (2 bis 3 min, mit Untertiteln) auf Grundlage des Newton-Films, als zusätzlicher Zugang in Stufe 4. Es liegt als eigene Datei bei. Die Lernumgebung muss ohne das Video vollständig sein.

**Einsatz je Station**

| Station | Darstellung |
|---|---|
| 1 Problem | Konzentrationskurve mit beweglicher Zeitmarke |
| 2 Suchen | verdeckter Graph, Tippfeld, später Tangentenstück |
| 3 Tangente | Tangente selbst legen, danach Newton-Film |
| 4 Rechnen | Rechnung, Tabelle und Graph verknüpft; Wettrennen |
| 5 Scheitern | Film für Kreislauf und waagerechte Tangente; Landkarte |
| 6 Anwenden | Medikamentenkurve mit frei wählbarem Startwert |
| 7 Forschung | ein ruhiges Schaubild zum Messen von außen |

## 9. Animation als Wegweiser

Außerhalb der Graphen bewegt sich nur, was Orientierung gibt:
- Beim Abschluss füllt sich das Wegstück bis zum nächsten Punkt.
- Ein neuer Merkkasten bekommt einen kurzen Hinweis am Merkheft-Button.
- Das Merkheft schiebt sich von der Seite ein und dorthin zurück.

Keine Konfetti, keine Hintergrundbewegung, keine einfliegenden Texte.

## 10. Startseite

Von oben nach unten:

1. Titel und Leitfrage.
2. **Motivation:** das Medikamentenbeispiel mit Graph, Wirkschwelle und offenem Schnittpunkt („?“), dazu die Gleichung 20t · e^(−0,5t) = 5 und warum keine bekannte Methode sie löst.
3. „Das ist kein Einzelfall“: Ratenkauf, x³ + x − 5 = 0, Taschenrechner.
4. Zwei Karten: „Am Ende kannst du“ und „So arbeitest du“.
5. **Ein** Hauptbutton („Beginnen“ oder „Weiter bei Station 3, Schritt 2“).
6. Der ganze Lernweg mit Kurztiteln, **ohne Zeitangaben**. Station 7 ist als Vertiefung gekennzeichnet.
7. Kurzer Hinweis zu Hilfe, Merkheft und Regelaufschrieb.

Der Vorwissen-Check ist der erste Schritt nach „Beginnen“.

**Warum keine Zeitangaben:** Im Selbststudium unterscheidet sich das Tempo stark. Minutenangaben setzen Langsamere unter Druck und verleiten Schnelle zum Überspringen der Hilfen. Die Zeitplanung steht für die Lehrkraft in der Handreichung (Verlaufsplan).

## 11. Technik

- Eine HTML-Datei mit eingebetteten Schriften, Formeln und eigenen Applets.
- Der Lernstand wird nur im Browser des Geräts gespeichert. „Lernstand löschen“ ist vorhanden, auch wegen gemeinsam genutzter Schulgeräte. Ohne Speicherung bleibt alles bedienbar.
- **Zu prüfen:** Auf dem iPad öffnet sich eine lokale HTML-Datei möglicherweise nur in einer Vorschau ohne volle Funktion. Für Schüler ist deshalb der Weblink der Hauptzugang, die Datei dient der Abgabe und Desktop-Nutzung.

## 12. Zusätzliche Abnahmekriterien

- [ ] Auf jeder Ansicht sind Station, Schritt und nächster Schritt ohne Suchen erkennbar.
- [ ] Merkheft öffnen und schließen verändert weder Eingaben noch Graph noch Position.
- [ ] Regelaufschrieb und Merkheft zeigen immer denselben Stand.
- [ ] Im Newton-Film ist in jedem Schritt erkennbar, wie nah die Näherung an der Nullstelle liegt.
- [ ] Nach jedem Rücksprung führt genau ein Klick zurück zur Ausgangsaufgabe.
- [ ] Der Kernweg ist allein über den Hauptbutton vollständig durchlaufbar.
- [ ] Jede Entdeckungsaufgabe hat vier Hilfestufen und einen Sicherungspunkt.
- [ ] Der Newton-Film ist per Tastatur und mit reduzierter Bewegung nutzbar.
- [ ] Mindestens zwei Personen ohne Vorerfahrung bearbeiten eine Station ohne Bedienfragen.
