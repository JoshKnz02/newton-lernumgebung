# Lernumgebung Newton-Verfahren: Inhaltsstruktur

Entwurf 6 · 28.12.2026 · zur Abstimmung in der Gruppe

## 1. Eckdaten

| | Vorschlag |
|---|---|
| Zielgruppe | Leistungsfach Mathematik, Klasse 11/12, Selbststudium |
| Voraussetzungen | Ableitung als Tangentensteigung, Tangentengleichung, Nullstellen; für den Leitkontext e-Funktion und Produktregel |
| Umfang | Kernweg 4 Doppelstunden (Plan in Abschnitt 9). Vertiefungen, Station 7, Übungsaufgaben und „Eigene Funktion“ sind freiwillig. Schätzwerte, vor Abgabe erproben |
| Form | eine HTML-Datei, offline nutzbar, ohne Konto und ohne Datenübertragung; dazu ein druckbares Begleitheft |
| Leitfrage | Wie findet man eine Nullstelle, die man nicht ausrechnen kann, und wann darf man dem Ergebnis trauen? |

**Bildungsplanbezug.** Das Thema ist im Leistungsfach nicht außercurricular. Der Bildungsplan (V2) verlangt unter 3.4.1 (2), „ein iteratives Verfahren zur näherungsweisen Bestimmung von Nullstellen“ zu begründen und durchzuführen. Das Newton-Verfahren selbst wird nicht genannt. Im Basisfach fehlt der Punkt; dort wäre es eine Erweiterung.

Anknüpfungspunkte aus früheren Klassen:
- iteratives Verfahren zur Bestimmung einer Wurzel (Klasse 7/8)
- Nullstellen näherungsweise mit digitalen Hilfsmitteln (Klasse 9/10, 3.3.1 (9))
- Tangente als lineare Approximation (Klasse 9/10, 3.3.4 (17))

Prozessbezogen: Probleme lösen 2.2 (3, 5, 6, 15), Modellieren 2.3 (5, 10–12), Umgang mit symbolischen, formalen und technischen Elementen 2.4 (5–7, 10).

## 2. Lernziele

Die Lernenden können …
1. begründen, warum man Näherungsverfahren braucht.
2. einen Newton-Schritt am Graphen ausführen und beschreiben.
3. die Iterationsvorschrift aus der Tangente herleiten.
4. das Verfahren mit passendem Startwert und Abbruchkriterium durchführen.
5. erklären, warum es scheitern oder eine andere Nullstelle liefern kann.
6. ein Ergebnis im Sachzusammenhang deuten und prüfen.

## 3. Roter Faden

**Suchen mit wenig Information.** Beim Topfschlagen kennt man nur „kälter“ oder „wärmer“. Genauso kennt ein Rechner nicht den ganzen Graphen, sondern nur einzelne Werte. Das Bild stammt aus dem Umfeld der Podcastfolge: Dort ist Topfschlagen eine Idee, um Lösungsfindung zu veranschaulichen. Die Übertragung auf die Nullstellensuche ist unsere eigene.

**Leitkontext Medikament.** Ein vereinfachtes, erfundenes Modell für die Konzentration im Blut (t in Stunden, c in mg/l):

c(t) = 20t · e^(−0,5t), wirksam ab 5 mg/l. Wann endet die Wirkung?

Zu lösen ist f(t) = c(t) − 5 = 0. Durch Umformen gelingt das mit Schulmitteln nicht. Der Kontext eröffnet die Einheit, kehrt in Station 6 zurück und enthält die typischen Schwierigkeiten selbst:

| Startwert | Ergebnis | Bedeutung |
|---|---|---|
| 5 | 6,3029 → 6,5169 → 6,5234 | Ende der Wirkung nach etwa 6 h 31 min |
| 0,5 | 0,2613 → 0,2884 → 0,2888 | Beginn der Wirkung, richtig gerechnet, aber falsche Frage |
| 2 | kein Schritt möglich, f′(2) = 0 | Startwert liegt genau am Maximum |
| 1,9 | erster Schritt: −23,17 | negative Zeit, im Kontext sinnlos |

## 4. Stationen

Für alle Aufgaben gilt das Hilfekonzept aus Abschnitt 5.

Kernweg: Stationen 1 bis 6. Vertiefung (V) ist freiwillig. Alles bleibt frei zugänglich, nichts wird gesperrt.

### Start
Leitfrage, Motivation über das Medikamentenbeispiel (warum man ein Näherungsverfahren braucht), Lernziele, Übersicht der Stationen ohne Zeitangaben, Hinweise zur Bedienung (Hilfen, Merkheft, Regelaufschrieb).

Die Minutenangaben bei den Stationen unten sind nur für die Planung und die Handreichung gedacht. In der Lernumgebung erscheinen sie nicht.

**Vorwissen-Check:** drei kurze Aufgaben (Tangentensteigung, Schnittpunkt einer Geraden mit der x-Achse, Tangente aufstellen). Wer hängt, bekommt genau dazu eine kurze Auffrischung. Wer sicher ist, überspringt sie. **Umgesetzt als Schritt 2 von Station 2**, also direkt bevor die Tangente gebraucht wird, nicht schon auf der Startseite.

### Station 1 – Eine Gleichung, die sich wehrt (ca. 15 min)
- **Auftrag:** Am Graphen von c schätzen, wann die Wirkung endet, dann eine Umformung versuchen.
- **Sortieraufgabe:** Welche Gleichung ist mit welchem bekannten Verfahren lösbar, welche mit keinem?
- **Sicherung:** exakte Lösung und Näherungslösung unterscheiden. Kriterium ist das Einsetzen: Stimmt die Gleichung genau oder nur ungefähr? Gegen die Fehlvorstellung „Dezimalzahl = Näherung“ kommt 0,5 als exakte Lösung vor.
- **Umsetzung (4 Schritte):** Schätzen (Ende der Wirkung am Graphen ablesen) · Umformen (mehrere wählbare Umformungen, t bleibt immer an zwei Stellen, dann Frage nach dem Grund) · Sortieren (5 Gleichungen, 4 Verfahren) · Merken (Merkkasten exakt/Näherung, kleine Prüfaufgabe).

### Station 2 – Topfschlagen (ca. 20 min)
- **Runde 1:** Der Graph ist verdeckt. Man tippt x-Werte und erfährt nur f(x). Aus dem Vorzeichenwechsel entsteht die Intervallhalbierung.
- **Runde 2:** Zusätzlich wird an der getippten Stelle ein kurzes Tangentenstück sichtbar.
- **Frage:** Wie nutzt du die neue Information für den nächsten Tipp?
- **Ziel:** Die Tangentenidee wird möglichst selbst gefunden, bei Bedarf mit Hilfen.
- **Sicherungspunkt:** Danach wird die Idee für alle vollständig erklärt.
- **Umsetzung (4 Schritte):** Suchen (Frau B., Wirkschwelle 4 mg/l, verdeckter Graph von f(t) = c(t) − 4 auf 2 bis 12 h, aufbewahrte Blutproben, von denen das Labor nur die ausgewählten untersucht, Ziel 0,1 h mit höchstens 8 Proben, Ende bei etwa 7,15 h) · Tangenten-Check (Vorwissen) · Tangente nutzen (Herr C., Wirkschwelle 8 mg/l, f(t) = c(t) − 8, Tangentenstück an jeder Probe, Ziel |f(t)| < 0,02 mit höchstens 4 Proben, Ende bei etwa 5,09 h, dann Frage nach der Strategie) · Merken (Idee des Verfahrens, Bildfolge über drei Newton-Schritte für Herrn C. ab t₀ = 7).
- **Warum andere Schwellen:** In Station 1 wurde das Ende bei 5 mg/l schon auf etwa 6,5 h abgelesen. Mit derselben Schwelle könnte man in Station 2 das Ergebnis einfach eintragen, und die Suche wäre kein echtes Problem mehr. Deshalb bleibt die Konzentrationskurve gleich, aber die Wirkschwelle wechselt (bei stärkeren Schmerzen ist sie höher), und zwar in jeder Runde neu. Die Ausgangsfrage mit 5 mg/l wird erst in Station 6 mit dem Newton-Verfahren genau beantwortet.

### Station 3 – Der Tangente folgen (ca. 30 min)

**Fachliche und didaktische Festlegungen nach der Begutachtung (Stationen 1 bis 3)**
- **Lösbarkeit:** Nie „es gibt keine Lösungsformel“, sondern „mit den Funktionen aus der Schule nicht lösbar“. Für x³ + x − 5 = 0 gibt es eine Formel, für die Tablettengleichung hilft die Lambert-W-Funktion.
- **Tangente:** beschrieben über gleiche Steigung und Anschmiegen, nicht über „berührt nur“.
- **Vorzeichenwechsel und Intervallhalbierung:** immer mit Voraussetzung (verschiedene Vorzeichen, f stetig, also ohne Lücke und ohne Sprung). Gegenbeispiel im Regelaufschrieb: 1/x.
- **Konvergieren:** Das Wort wird in Station 3 anschaulich eingeführt (der Abstand zur Nullstelle wird beliebig klein und bleibt es), ohne Beweis. Dort steht auch der Begriff „iterativ“ aus dem Bildungsplan.
- **Verlässliche Aussage:** Merkkasten in Station 5, Merkheft und Regelaufschrieb nennen, dass das Verfahren konvergiert, wenn man nahe genug an einer Nullstelle mit f′ ≠ 0 startet (Neher, Satz 2.14).
- **In eigenen Worten:** Je eine freie Schreibaufgabe in Station 3 (Verfahren erklären), 4 (reicht es, wenn sich der Wert nicht mehr ändert?) und 5 (reicht ein naher Startwert?). Mit Stichworten, Musterlösung und Vergleichsfragen, ohne Bewertung.
- **Modell:** Startseite und Station 1 weisen darauf hin, dass das Medikamentenmodell vereinfacht und erfunden ist.
- **Film in Station 3:** beginnt wie die Schritte davor bei x₀ = 1.
- **Startseite:** verrät weder das Ergebnis noch das Scheitern der Umformungen aus Station 1. Sie bleibt beim Medikament, der Ratenkauf taucht erst in Station 6 auf.
- **Vollständige Lösungen:** Bei x² = 2 in Station 1, Schritt 4 stehen √2 und −√2. Wo nur eine Lösung gefragt ist, sagt der Text das („positive Nullstelle“).
- **Herr C.:** Führt eine Tangente aus dem Zeitraum heraus oder ist sie waagerecht, erklärt die Rückmeldung das (Vorgriff auf Station 5). Vergleich mit gleichem Ziel: Intervallhalbierung acht Proben, Tangente ab 7 Stunden vier.
- **Voraussetzung:** Merkkasten, Merkheft und Regelaufschrieb nennen, dass f ableitbar sein muss.
- **Warum die Abstände immer schneller schrumpfen:** nicht „der Graph ist nahe der Nullstelle fast gerade“ (das gilt an jeder Stelle), sondern: Je kürzer der Weg vom Berührpunkt zur Nullstelle, desto kleiner die Abweichung von der Tangente, bei halbem Weg etwa ein Viertel. Gilt nur, wenn die Tangente in der Nullstelle nicht waagerecht ist (Neher, S. 32–33).
- **Station 1:** Zusatz, dass es ab Grad 5 keine allgemeine Lösungsformel gibt (Walz, S. 25; Neher, S. 4).
- **Station 3:** begründet den Wechsel zu x³ + x − 5. Die dritte Übung, f(x) = 10 − x³, hat eine negative Steigung.

- **Applet:** f(x) = x³ + x − 5 mit x₀ = 1. Erst x₁ vermuten, dann Tangente zeichnen, dann wiederholen.
- **Herleitung:** Zuerst dieselbe Rechnung mit Zahlen (y = 4 · (x − 1) − 3 führt auf 1,75), dann allgemein: Schritte in die richtige Reihenfolge bringen und begründen, von der Tangentengleichung bis x₁ = x₀ − f(x₀)/f′(x₀). Hilfen je Teilschritt (siehe 5.4).
- **Sicherung (Merke, landet automatisch im Merkheft):** Iterationsvorschrift, Bedingung f′(xₙ) ≠ 0, Rolle des Startwerts.

### Station 4 – Rechnen wie der Algorithmus (ca. 30 min)
- **Beispiel mit abnehmender Hilfe:** erster Schritt vorgerechnet, zweiter mit Lücken, dritter selbst.
- Kontrollwerte: 1 → 1,75 → 1,5429 → 1,5164 → 1,5160 (von Hand gut beginnbar, da f(1) = −3 und f′(1) = 4).
- **Abbruch:** Wann ist es genau genug? Kleine Änderung und Probe durch Einsetzen oder Vorzeichenwechsel.
- **Werkzeug:** Rechnen Schritt für Schritt mit Tabelle. Keine Anleitung für bestimmte Tasten, weil die Schülerinnen und Schüler mit dem TI-30X Plus arbeiten.
- **Warum landet man bei einer Nullstelle?** Ändert sich xₙ nicht mehr, ist xₙ₊₁ = xₙ, also f(xₙ)/f′(xₙ) = 0 und damit f(xₙ) = 0 (Walz, S. 35). Als kurze Begründungsaufgabe.
- **Richtige Stellen zählen:** In der Tabelle die schon richtigen Nachkommastellen markieren. Nahe der Nullstelle verdoppelt sich ihre Zahl ungefähr pro Schritt (Neher, S. 33).
- **V – Wettrennen:** Newton gegen Intervallhalbierung an derselben Funktion. Newton liegt ab x₀ = 1 nach 4 Schritten weniger als 0,0000001 daneben. Die Halbierung auf [1; 2] kann diese Genauigkeit erst nach 23 Schritten garantieren.
- **V – Alte Bekannte:** Newton für x² − a ergibt das Heron-Verfahren. Aufhänger: Was macht der Taschenrechner bei √2? Deutung als Mittelwert aus x und a/x (Walz, S. 45–46).
- **V – Ohne Ableitung (Sekantenverfahren):** Echte Blutproben liefern keine Steigung. Zwei Proben ergeben aber eine Gerade, deren Nullstelle die nächste Probe vorgibt (Walz, S. 38–41; Neher, S. 35–36). Von der Regula falsi unterscheiden, Neher folgen (S. 37).

**Umsetzung (6 Kernschritte, 3 Vertiefungen)**

| Schritt | Inhalt | Beispiel |
|---|---|---|
| 1 Zweiter Schritt | f(1,75), f′(1,75) und x₂ in drei Feldern | x³ + x − 5, x₂ ≈ 1,5429 |
| 2 Weiterrechnen | x₃ und x₄ ohne vorgegebene Zwischenschritte | 1,5164 und 1,5160 |
| 3 Genau genug? | Abbruch bei drei Nachkommastellen, danach Vorzeichenprobe an den Rundungsgrenzen | f(1,5155) ≈ −0,0038, f(1,5165) ≈ 0,0041 |
| 4 Stellen zählen | richtige Nachkommastellen vergleichen, nächste vorhersagen | 0, 1, 2, 6, 14 |
| 5 Merken | Merkkasten Abbruch und Probe; warum das Verfahren nur bei einer Nullstelle stehen bleibt | xₙ₊₁ = xₙ |
| 6 Üben | zwei Gleichungen vollständig lösen, davon eine zum Umstellen; Grenzen für die Probe wählen | x³ + 4x − 8 = 0 (1,365), x³ = 7 − x (1,739) |
| V1 Wettrennen | erst schätzen, dann Rennen Runde für Runde, Ziel: Fehler unter 0,0000001 | 4 Schritte gegen 23 Halbierungen |
| V2 Wurzeln | Heron-Verfahren, Rechtecke mit gleichem Flächeninhalt werden zum Quadrat | √10 ab 2: 3,5; 3,1786; 3,1623 |
| V3 Ohne Ableitung | Sekantenverfahren mit Blutproben von Frau D. (Wirkschwelle 6 mg/l) | Proben bei 5 und 7 h, dann 6,11 und 5,97, Ende bei 5,99 h |

- **Abbruch und Probe getrennt:** Eine kleine Änderung ist nur ein gutes Zeichen. Gesichert ist das Ergebnis erst durch den Vorzeichenwechsel an den Rundungsgrenzen.
- **Fairer Vergleich:** Das Wettrennen weist darauf hin, dass Newton je Schritt auch die Ableitung braucht und die Intervallhalbierung dafür ein sicheres Intervall liefert.
- **Reihenfolge:** Die Vertiefungen stehen hinter dem Kernweg. „Weiter“ führt vom letzten Kernschritt direkt zu Station 5.

### Station 5 – Wenn es schiefgeht (ca. 35 min)
- **Fehlerfälle untersuchen:** erst vorhersagen, dann ausprobieren, dann erklären.
  - waagerechte Tangente: x³ − 3x + 1 mit x₀ = 1
  - Kreislauf: x³ − 5x mit x₀ = 1, liefert 1, −1, 1, −1, …
  - falsche Nullstelle: siehe Startwert-Landkarte
  - Bereich verlassen: Tablette mit Wirkschwelle 5 mg/l und Start bei 1 Stunde. Der nächste Wert ist −0,18 Stunden, also vor der Einnahme. Danach landet man bei 0,29 Stunden, dem Beginn der Wirkung, statt beim Ende. Knüpft an Herrn C. in Station 2 an.
- **Startwert-Landkarte (Kernstück):** Für x³ − 3x + 1 wird jeder Startwert in der Farbe der Nullstelle markiert, bei der er landet. Die Lernenden erzeugen die Karte selbst Stück für Stück.

| Startwert | landet bei |
|---|---|
| 0,8 | 0,3473 |
| 0,9 | 1,5321 |
| 0,95 | −1,8794 |

- **Erkenntnis:** Newton findet nicht automatisch die nächstgelegene Nullstelle.
- **Sicherung:** Checkliste für gute Startwerte (Skizze, Vorzeichenwechsel, Abstand zu Extremstellen, Probe).
- **V – Immer weiter weg:** Bei f(x) = ∛x gilt xₙ₊₁ = −2 · xₙ. Man entfernt sich von jedem Startwert außer 0 immer weiter (Arbeitsblatt Uni Wien, S. 4).
- **V – Mehrfache Nullstelle:** x³ − 3x + 2 bei x = 1. Der Fehler halbiert sich je Schritt nur noch ungefähr.

**Umsetzung (7 Kernschritte, 3 Vertiefungen)**

| Schritt | Inhalt | Beispiel |
|---|---|---|
| 1 Stillstand | waagerechte Tangente, dazu ein Startwert knapp daneben | x³ − 3x + 1; ab 1 Abbruch, ab 1,1 → 2,6381 |
| 2 Kreislauf | zwei Schritte rechnen, Wiederholung erkennen, Ausweg finden | x³ − 5x ab 1: 1, −1, 1, … |
| 3 Falsches Ziel | Ziel vorhersagen, dann prüfen | x³ − 3x + 1 ab 0,95 → −1,8794 |
| 4 Landkarte | Startwerte einzeln oder zu zwanzig testen, Ausschnitt 0,8 bis 1, ganze Karte | Ziele A, B, C |
| 5 Abseits | Zwischenwert deuten, gefundene Nullstelle deuten, besseren Startwert wählen | Tablette ab 1 h → −0,1756, dann 0,29 |
| 6 Merken | Merkkästen „Wenn es scheitert“ und „Guter Startwert“ | Startwert 2 statt 1 oder 0,95 |
| 7 Üben | ungeeigneten Startwert finden, Scheitern erklären, Startwert selbst wählen | x³ − 12x + 5; x² + 1; x³ − 4x + 1 (1,861) |
| V1 Sicher ans Ziel | steigender, linksgekrümmter Graph: Die Tangente liegt unter dem Graphen, die Näherungen kommen ab dem ersten Schritt von rechts | x³ + x − 5 für x > 0; 2 → 1,6154 → 1,5213 → 1,5160 |
| V2 Doppelte Nullstelle | Abstand halbiert sich nur noch | x³ − 3x + 2 ab 2 |
| V3 Immer weiter weg | f ist an der Nullstelle nicht ableitbar | ∛x: 1, −2, 4, −8 |

- **Sicher ans Ziel:** Die Bedingung (f′ ohne Nullstelle, f″ ohne Vorzeichenwechsel, Start mit f(x₀) und f″(x₀) von gleichem Vorzeichen) reicht aus, ist aber nicht nötig. Die Vertiefung beantwortet, wann man sich vorher auf das Verfahren verlassen kann. Das Ergebnis der Tablette (ab 4 Stunden fallend und linksgekrümmt) dient als gespiegeltes Beispiel.
- **Vorhersagen sind keine Fehler:** Bei „Falsches Ziel“ und beim Wettrennen in Station 4 ist die Rückmeldung zu einer falschen Vorhersage neutral, ohne rotes Kreuz.
- **Erst vorhersagen:** In fünf Schritten lassen sich die Tangenten im Bild erst ansehen, wenn eine eigene Antwort abgegeben wurde. Auch eine falsche Antwort gibt das Bild frei.
- **Landkarte ohne reine Farbcodierung:** Jeder Bereich trägt einen Buchstaben, zwei haben zusätzlich ein Muster.
- **Keine Nullstelle:** x² + 1 zeigt, dass sich die Suche nach einem Vorzeichenwechsel vor dem Rechnen lohnt. Der Fall steht als fünfter Punkt im Merkkasten.

### Station 6 – Anwenden und prüfen (ca. 50 min, mit Vertiefungen mehr)
- **Baustein davor: Schnittstellen.** Wo treffen sich zwei Graphen? Nullstellen der Differenz suchen. c(t) = 5 ist genau dieser Fall (Walz, S. 43).
- **Pflicht: Medikament.** Die Anfangsfrage beantworten, Startwert begründen, Ergebnis in Stunden und Minuten deuten.
- **V – Ratenkauf.** Ein Gerät kostet 900 € oder 24 Monatsraten zu 42 €. Welcher Zinssatz steckt dahinter? Ergebnis: Monatsfaktor q ≈ 1,00927, also etwa 11,7 % effektiv im Jahr. Falle: q = 1 löst die umgeformte Gleichung, beantwortet die Frage aber nicht.
- **V – Extremstellen.** Newton auf f′ anwenden. Das Verfahren unterscheidet nicht zwischen Hoch- und Tiefpunkt.
- **Fehleranalyse:** Eine fremde Rechnung mit Vorzeichenfehler prüfen und verbessern.

**Umsetzung (5 Kernschritte, 3 Vertiefungen)**

| Schritt | Inhalt | Beispiel |
|---|---|---|
| 1 Schnittstelle | Differenzfunktion finden, Newton, Schnittpunkt angeben | eˣ = 3 − x: 0,8068; 0,792; Punkt (0,79 \| 2,21) |
| 2 Tablette berechnen | Ableitung, eigener Startwert, drei Nachkommastellen, Probe | ab 5: 6,3029; 6,5169; 6,5234; Ende 6,523 h |
| 3 Antwort geben | Stunden und Minuten, Wirkdauer, Rechengenauigkeit und Modellgenauigkeit trennen | 6 h 31 min; Dauer 6,23 h |
| 4 Merken und anwenden | Merkkasten „In fünf Schritten zur Antwort“, danach eine Sachaufgabe ohne Zwischenschritte | 100 · e^(0,5t) = 1000 + 300t: 6,84 Tage, also am siebten Tag; Startwert 0 führt zu −3,27 |
| 5 Fehler finden | fremde Rechnung zeilenweise prüfen und verbessern | x³ + 2x − 8 ab 2: 1,7143; 1,670 |
| V1 Ratenkauf | Restschuld zwei Monate rechnen, mit q verallgemeinern, Gleichung deuten | 867 €; 833,67 €; 900q²⁵ − 942q²⁴ + 42 = 0 |
| V2 Zinssatz | Startwert aus Wertetabelle, Newton, Monats- und Jahreszins, irreführende Werbung beurteilen | ab 1,01: 1,0093; 0,93 %; 11,7 % |
| V3 Hoch- oder Tiefpunkt | Newton auf g′, selbst prüfen, ob Hoch-, Tief- oder Sattelpunkt | g(x) = ¼x⁴ − 3/2x² + x: Hochpunkt 0,3473, Tiefpunkt 1,5321 |

- **Ratenkauf als Vertiefung:** Er ist der schwerste Teil und für die Leitfrage nicht nötig. Er zeigt, dass eine Lösung der Gleichung noch keine Antwort auf die Frage sein muss. Die Schulden nach einem, zwei und 24 Monaten stehen auf der Seite, nur die letzte Umformung steht in Hilfestufe 4. Bildungsplanbezug: Klasse 7/8 bestimmt den Zinssatz schon näherungsweise mit einer Tabellenkalkulation (3.2.1 (4)). Das Newton-Verfahren führt das weiter. Gut für die Handreichung.
- **Eindeutigkeit beim Zinssatz:** f′(q) = q²³ · (22500q − 22608) hat für q > 0 nur eine Nullstelle. Rechts von 1 gibt es deshalb genau eine weitere Lösung.
- **Zeit:** 50 Minuten sind geschätzt, ohne den Ratenkauf. Mit einer Testperson prüfen.
- **Extremstellen als Vertiefung:** Sie brauchen die zweite Ableitung und sind für den Hauptweg nicht nötig.
- **Rechengenauigkeit und Modellgenauigkeit:** In Schritt 3 formulieren die Lernenden die Antwort auf die Anfangsfrage in eigenen Worten und schätzen ihre Sicherheit ein.

### Station 7 – Blick in die Forschung (V, ca. 30 min, dazu der Podcast)
- Elektrische Impedanztomographie: außen messen, auf das Innere schließen. Verfahren vom Newton-Typ helfen dabei.
- Podcast Modellansatz, Folge 084 „Newton-Verfahren“ (R. Winkler im Gespräch mit G. Thäter, KIT, 2016), als Link mit drei Hörfragen: https://modellansatz.de/newton-verfahren
- Brücke: auch dort wird Kompliziertes lokal durch Lineares ersetzt. Bei mehreren Unbekannten treten Tangentialebenen an die Stelle der Tangenten (Neher, S. 43–45). Nur als Bild, ohne Rechnung.

**Umsetzung (5 Schritte, die ganze Station ist freiwillig)**

| Schritt | Inhalt | Beispiel |
|---|---|---|
| 1 Außen messen | Radius eines Luftbereichs per Regler an den Messwert anpassen, inverses Problem erkennen | Messwert 1,5: r ≈ 0,45 |
| 2 Newton rechnet zurück | Differenz aus Rechnung und Messung, Newton-Schritte, Flächenanteil | ab 0,5: 0,4531; 0,447; 20 % der Fläche |
| 3 Messfehler | Messfehler 0,01 bei großem und kleinem Luftbereich vergleichen | 1,50: Fläche zwischen 19,7 % und 20,3 %; 1,01: r zwischen 0 und 0,1, vielleicht keine Luft |
| 4 Viele Unbekannte | Fläche vergrößern, Tangentialebene, zwei Gleichungen für zwei Unbekannte | zwei Ebenen, zwei Geraden auf Höhe 0, ein Schnittpunkt |
| 5 Zum Anhören | Podcast mit drei Hörfragen, Aussage zur nächstgelegenen Nullstelle beurteilen | Startwert 0,95 aus Station 5 |

- **Das Modell:** Kreis mit Radius 1, in der Mitte ein nicht leitender Kreis mit Radius r. Der Strom tritt am Rand mit der Verteilung cos θ ein und aus. Die Laplace-Gleichung hat dann die Lösung u = (ρ + r²/ρ) · cos θ. Bezogen auf den Körper ohne Luft folgt U(r) = (1 + r²)/(1 − r²). Formel und Stromlinien im Bild sind für dieses Modell exakt, Lage und Form der Luft sind stark vereinfacht.
- **Umstellbare Gleichung:** 1,5 = U(r) lässt sich nach r auflösen. Das ist Absicht und steht in der Erklärung: So kann man das Ergebnis prüfen. Bei echten Messungen geht das nicht.
- **Grenze des Modells:** Ein Messwert genügt nur, weil Form und Lage der Luft feststehen. Das Modell zeigt, dass kleine Bereiche kaum erkennbar sind. Die eigentliche Instabilität (feine Einzelheiten im Inneren wirken sich am Rand fast nicht aus) wird nur genannt.
- **Ableitung vorgegeben:** Die Quotientenregel wird nicht vorausgesetzt.
- **Hörfragen:** Sie beruhen auf der Beschreibung der Folge, nicht auf dem Ton. Vor der Abgabe die Folge anhören und die Fragen abgleichen.
- **Quelle zur Medizin:** G. Scaramuzzo u. a.: Electrical impedance tomography monitoring in adult ICU patients. Critical Care 28, 377 (2024), https://doi.org/10.1186/s13054-024-05173-x. Dort steht auch, dass der Nutzen für die Behandlung noch nicht eindeutig belegt ist. Die Lernumgebung behauptet deshalb nur, dass man die Belüftung der Lunge verfolgen kann.

### Abschluss
- Selbsttest mit einer Aufgabe je Lernziel und Verweis auf die passende Station.
- Eigene Erklärung in fünf Sätzen: „Erkläre das Verfahren jemandem, der gefehlt hat.“ Mit Musterlösung zum Vergleich.
- Übersicht der Merkkästen zum Drucken: Verweis auf Merkheft und Regelaufschrieb.

**Übungsaufgaben (eigene Seite `#/ueben`):** Auf Knopfdruck entsteht eine Aufgabe mit neuen Zahlen.

| Art | Aufgabe | Zugang aus |
|---|---|---|
| Einen Newton-Schritt rechnen | x₁ zu einem Startwert berechnen | 3/6 |
| Eine Nullstelle bestimmen | drei Nachkommastellen, Startwert gegeben | 4/6 |
| Den passenden Startwert wählen | drei Startwerte im Bild, einer an einem Hoch- oder Tiefpunkt, einer mit anderem Ziel | 5/7 |
| Ein Ergebnis prüfen | Probe mit Rundungsgrenzen, etwa die Hälfte der Ergebnisse ist falsch | 4/3 |
| Eine Gleichung lösen | selbst umstellen und Startwert wählen | 6/1 |

- „Gemischt“ wechselt die Art bei jeder Aufgabe. Aufgaben mit der e-Funktion lassen sich zuschalten.
- Jede Aufgabe hat vier Hilfen, Tipps zu typischen Fehlern und nach der Lösung eine Begründung. Wer die Erklärung öffnet, bekommt den Hinweis, es mit einer neuen Aufgabe allein zu versuchen.
- Der Selbsttest behält feste Aufgaben. Nach der Auswertung führt „Neue Aufgaben dazu“ zur passenden Art, wo es eine gibt.

**Eigene Funktion (eigene Seite `#/eigen`):** Die Lernenden geben selbst eine Funktion ein, sehen den Graphen, wählen einen Startwert und verfolgen das Verfahren im Film.

- **Erst selbst denken:** Die Seite nennt nur die Zahl der Nullstellen und markiert sie im Graphen (A, B, C). Einen Startwert schlägt sie erst auf Knopfdruck vor.
- **Am Ende des Films** steht, was passiert ist: angekommen, stehen geblieben, im Kreis, davongelaufen, außerhalb des Definitionsbereichs oder ohne Ruhe.
- **Vier Forscheraufträge** mit je vier Hilfen: Stillstand, entfernte Nullstelle, keine Nullstelle, Kreislauf. Die Seite erkennt die Lösung selbst. Das Beispiel aus der Erklärung zählt erst mit einem eigenen Beispiel als selbst gelöst.
- **Bewusst getrennt von den Stationen**, damit sie den Lernenden dort nicht das Rechnen abnimmt.
- **Grenzen:** Gesucht wird von −10 bis 10, ohne Fund bis ±100. Sehr eng benachbarte Nullstellen kann die Suche übersehen. Beträge und Parameter sind nicht vorgesehen.

**Umsetzung (eigene Seite `#/test`, von Anfang an erreichbar):**

| Aufgabe | Lernziel | Inhalt | Lösung |
|---|---|---|---|
| 1 | begründen, warum man Näherungsverfahren braucht | vier Gleichungen vergleichen; Existenz und Berechenbarkeit einer Lösung unterscheiden | cos(x) = x; eˣ + x − 5 wechselt das Vorzeichen, also gibt es eine Lösung |
| 2 | Newton-Schritt am Graphen | nächste Näherung im Bild wählen, Schritt beschreiben | Punkt B |
| 3 | Vorschrift herleiten | ersten Fehler in einer Herleitung finden, y = 0 begründen | Zeile 2, x₁ ist Nullstelle der Tangente |
| 4 | Startwert, Durchführung, Abbruch | f(x) = eˣ − 4x, größere Nullstelle | Startwert 2; 2,153; Vorzeichen an den Rundungsgrenzen |
| 5 | Scheitern erklären | f(x) = x³ − 12x + 4, Startwert 1,9 landet bei −3,62; eigene Erklärung schreiben und mit Musterlösung vergleichen | Tangente zu flach, Sprung um etwa 10,2 nach links; kein nächster Wert bei 2 |
| 6 | Ergebnis deuten und prüfen | Planschbecken, W(t) = −0,02t³ + 0,2t² + 0,5t + 18, wieder unter 22 °C | t ≈ 10,58, also etwa 18:35 Uhr |
| 7 | Funktion selbst aufstellen | Schnittstelle der Graphen von x³ und 2x + 5; zur Kontrolle f(2) angeben | f(x) = x³ − 2x − 5, f(2) = −1; 2,095 |

- **Erst alles bearbeiten, dann auswerten:** Während des Tests gibt es keine Rückmeldung und keine Hilfen, damit das Ergebnis etwas aussagt. Das Hilfeprinzip greift danach: Tipp zur eigenen Antwort, passender Schritt in der Station, Lösungsweg.
- **Keine Note:** Die Auswertung nennt je Lernziel „Im ersten Versuch sicher“, „Nach Überarbeitung richtig“ oder die Zahl der richtigen Teile. Der erste Versuch wird festgehalten, denn sonst käme man auch durch Durchklicken zu „sicher“. Wer den Lösungsweg vor einer Antwort öffnet, erreicht dort nur noch „Nach Überarbeitung richtig“.
- **Folgefehler:** Wer in Aufgabe 6 einen falschen Wert richtig in eine Uhrzeit umrechnet, bekommt die Umrechnung angerechnet.
- **Grenze:** 9 von 15 Teilaufgaben sind Auswahlfragen. Die eigene Erklärung in Aufgabe 5 beurteilen die Lernenden selbst.
- **Neue Funktionen:** Alle Aufgaben verwenden andere Funktionen als die Stationen, damit man nicht aus dem Gedächtnis antwortet.

## 5. Leitprinzip: selbst entdecken mit gestuften Hilfen

**Grundsatz:** Jede Person kann jede Station abschließen und das Verfahren am Ende verstehen, mit so viel Hilfe wie nötig und so wenig wie möglich. Entdeckendes Lernen ist anspruchsvoller als Vormachen und Üben. Deshalb darf ein nicht gefundener Schritt niemanden aufhalten.

### 5.1 Vier Hilfestufen

| Stufe | Name | Was sie leistet |
|---|---|---|
| 1 | Denkanstoß | lenkt den Blick mit einer Frage, verrät nichts |
| 2 | Ansatz | nennt den nächsten Schritt oder das passende Werkzeug |
| 3 | Teilschritt | macht den Anfang vor, der Rest bleibt offen |
| 4 | Erklärung | erklärt den ganzen Schritt ausführlich, mit Bild, Zahlenbeispiel und Begründung |

Stufe 4 ist mehr als eine Musterlösung: Sie ersetzt an dieser Stelle die Erklärung durch die Lehrkraft. Danach folgt eine kurze Aufgabe mit anderen Zahlen, damit das Gelesene selbst angewendet wird.

### 5.2 Regeln

- **Freiwillig:** Hilfen sind zugeklappt und jederzeit abrufbar. Sie werden der Reihe nach angeboten; die Erklärung ist zusätzlich direkt erreichbar.
- **Ohne Nachteil:** kein Punktabzug, kein Zähler, keine Wertung.
- **Angebot bei Schwierigkeiten:** Nach zwei erfolglosen Versuchen weist die Rückmeldung auf die nächste Hilfe hin. Sie öffnet sich nicht von selbst.
- **Passend zum Fehler:** Häufige Fehler erhalten eine eigene Rückmeldung, etwa ein Vorzeichenfehler in der Formel oder vertauschtes f und f′.
- **Je Teilschritt:** Lange Aufgaben haben Hilfen für jeden Schritt, nicht nur eine Hilfe für das Ganze.
- **Sicherungspunkt:** Jede Entdeckungsphase endet mit einer vollständigen Erklärung für alle. Die nächste Station setzt nur diese voraus, nicht die eigene Entdeckung.
- **Grundlagen:** Hilfen verlinken bei Bedarf auf die passende Auffrischung, zum Beispiel zur Tangentengleichung.

### 5.3 Drei Wege durch dieselben Inhalte

| | Vorgehen |
|---|---|
| Selbstständig | ohne Hilfen; Bekanntes überspringen, danach Vertiefungen und „Weiterdenken“ |
| Begleitet | mit einzelnen Hilfen dort, wo es hakt |
| Geführt | Erklärung (Stufe 4) lesen, dann die Aufgabe mit anderen Zahlen lösen |

Niemand wird einem Weg zugeordnet. Man kann bei jeder Aufgabe wechseln. Ziel und Merkkästen sind für alle gleich.

### 5.4 Hilfen an den schwierigen Stellen

**Station 1: Warum lässt sich 20t · e^(−0,5t) = 5 nicht auflösen?**
1. An welchen Stellen kommt t vor?
2. Teile durch 20 und wende den Logarithmus an. Was passiert mit t?
3. Du erhältst ln(t) − 0,5t = ln(0,25). Versuche, t allein auf eine Seite zu bringen.
4. Erklärung: t steht einmal im Logarithmus und einmal außerhalb. Jede Umformung beseitigt nur eines davon. Am Graphen ist die Lösung trotzdem sichtbar, also gibt es sie.

**Station 2: Wie hilft das Tangentenstück beim nächsten Tipp?**
1. Der Graph ist verdeckt. Was verrät dir das Tangentenstück über seinen Verlauf in der Nähe?
2. Stell dir vor, der Graph verliefe geradeaus weiter. Wo träfe er die x-Achse?
3. Die Tangente wird verlängert eingezeichnet. Lies den Schnittpunkt ab und nutze ihn als nächsten Tipp.
4. Erklärung: Die Tangente ist nahe beim Berührpunkt ein guter Ersatz für den Graphen, und ihre Nullstelle ist leicht zu berechnen. Animierte Bildfolge über zwei Schritte.

**Station 3: Herleitung der Formel**
1. Welcher Punkt der Tangente ist gesucht? Was gilt dort für y?
2. Stelle die Tangente durch (x₀ | f(x₀)) mit der Steigung f′(x₀) auf.
3. Die Tangente ist y = f′(x₀) · (x − x₀) + f(x₀). Setze y = 0 und x = x₁ und löse nach x₁ auf.
4. Erklärung: Zahlenrechnung und allgemeine Rechnung nebeneinander. Für x³ + x − 5 mit x₀ = 1 ist y = 4(x − 1) − 3, also x₁ = 1 + 3/4 = 1,75.

**Station 4: Zweiter Newton-Schritt**
1. Welcher Wert übernimmt jetzt die Rolle von x₀?
2. Berechne zuerst f(1,75) und f′(1,75) einzeln.
3. f(1,75) ≈ 2,1094 und f′(1,75) = 10,1875. Setze beides in die Vorschrift ein.
4. Erklärung: vollständige Rechnung bis x₂ ≈ 1,5429 mit Bild der zweiten Tangente und Eingabe am Taschenrechner.

**Station 5: Warum läuft x³ − 5x ab x₀ = 1 im Kreis?**
1. Berechne x₁ und x₂. Was fällt dir auf?
2. Zeichne beide Tangenten ein und verfolge, wohin sie führen.
3. f(1) = −4 und f′(1) = −2, also x₁ = −1. Rechne von dort weiter.
4. Erklärung: Aus −1 folgt wieder 1. Gleicher Startwert heißt gleicher nächster Wert, also wiederholt sich alles. Ein etwas anderer Startwert verlässt den Kreislauf.

**Station 6: Ende der Medikamentenwirkung**
1. Der Graph schneidet die Höhe 5 zweimal. Welche Stelle beantwortet die Frage?
2. Suche die Nullstelle von f(t) = 20t · e^(−0,5t) − 5. Der Startwert sollte rechts vom Maximum liegen.
3. f′(t) = 20e^(−0,5t) · (1 − 0,5t). Beginne mit t₀ = 5.
4. Erklärung: vollständige Rechnung bis t ≈ 6,5234, Umrechnung in etwa 6 h 31 min und Probe.

### 5.5 Gemeinsamer Aufbau der Stationen

- **Ablauf:** Vermuten → Ausprobieren → Erklären → Merken → Üben
- **Rückmeldung:** benennt den nächsten Denkschritt, nicht nur richtig oder falsch
- **Begleitheft:** fünf Seiten A4, eine Übersicht und vier Arbeitsseiten. Die Arbeitsseiten enthalten nur Schritte aus den Stationen, in denen man zeichnet oder schriftlich rechnet, und keine zusätzlichen Aufgaben. Ablesen, Umformen, Ordnen und eigene Texte bleiben am Bildschirm, Regeln stehen im Merkheft.
  - **Seiten:** 1 Übersicht mit Arbeitsweise, „Mein Stand“ und Platz für Fragen, 2 Tangenten zeichnen und Schnittstelle herleiten (Station 3), 3 mit der Rechenvorschrift rechnen (Stationen 3 und 4), 4 Startwerte prüfen (Station 5), 5 Anwenden (Station 6)
  - **Verweise:** An 17 Schritten steht „Ins Begleitheft, Seite …“ mit einem Satz, was aufzuschreiben ist. So geht es auch mit dem eigenen Heft. In acht Schritten der Vertiefungen und der Station 7 steht stattdessen „In dein eigenes Heft“.
  - **Kein Vorgriff:** Das Heft nennt nur, was am Bildschirm schon in der Aufgabe steht. Ansätze wie die gesuchte Funktion oder die waagerechte Tangente finden die Lernenden selbst.
  - **Zahlen:** Zwischenwerte stehen im Heft und am Bildschirm so, wie man sie mit allen Stellen erhält, gerundet auf vier Nachkommastellen.
  - **Lösungsfassung:** eigene PDF-Datei für die Lehrkraft, gehört in den Anhang der Handreichung
- **Merkheft:** sammelt die Merkkästen digital und ist von jeder Aufgabe aus erreichbar. Es füllt sich von selbst, niemand muss etwas übertragen.
- **Regelaufschrieb:** Er füllt sich ebenfalls von selbst. Zum Wiederholen, nach einem Gerätewechsel und für Lehrkräfte lässt er sich vollständig öffnen („Alle Regeln anzeigen“ unter den Regeln). Vorher erscheint ein Hinweis, dass dort Ergebnisse stehen, die man in den Stationen selbst entdeckt. Vorab gezeigte Regeln bleiben als „noch nicht erarbeitet“ markiert und zählen nicht zum Fortschritt.
- **Arbeitsaufträge:** Jeder Schritt und der Selbsttest haben eine hervorgehobene Zeile „Dein Auftrag“. Davor steht, wo nötig, kurz die Situation. Regeln: kurze Sätze, eine Handlung pro Satz, Reihenfolge wie bei der Bearbeitung, klare Verben (Berechne, Lies ab, Vergleiche), keine bildhaften Wendungen, Rundung und Einheit angeben, Fachwörter beibehalten. Geprüft an den sechs Fragen von Mühlhausen und Wegner (Erfolgreicher unterrichten?!, 2006, S. 131–139, zitiert nach Berner, Fraefel und Zumsteg, 2011): Was? steht in der Auftragszeile. Mit wem? und Womit? stehen auf der Startseite („allein“, „Das brauchst du“). Wie sieht das Ergebnis aus? steht bei den Teilaufgaben. Wie lange? steht nur in der Handreichung. Wer trägt vor? entfällt bei Einzelarbeit.
- **Rechnungen in einer Zeile:** Ein Rechenausdruck wird nicht umbrochen, solange er in die Zeile passt. Auf schmalen Bildschirmen wird er eher kleiner gesetzt.

- **Antwortreihenfolge:** Bei Auswahlfragen steht die richtige Antwort an wechselnden Stellen. Zahlenfolgen und Schrittlisten behalten ihre natürliche Ordnung.
- **Startwert-Landkarte (berichtigt):** Die schmalen Streifen liegen bei etwa 0,9 und −0,65, nicht direkt an Hoch- und Tiefpunkt. Von 0,911 bis knapp unter 1 landet man immer bei A, von knapp über −1 bis −0,678 immer bei C.

## 6. Abgrenzung zur Arbeit aus dem WS 2025/26

| | Vorjahr | Unser Entwurf |
|---|---|---|
| Format | Foliensatz mit QR-Codes zu LearningApps, GeoGebra, YouTube | eine zusammenhängende Lernumgebung mit eigenen Applets |
| Einstieg | Tangente wiederholen, dann Verfahren zeigen | Problem und Suchspiel, Idee selbst finden |
| Beispiele | x³+2x−1, x³+3x²−8, x³−2x+2, sin x − 1/3 u. a. | x³+x−5, x³−3x+c, x³−5x |
| Anwendung | Wasserstand in der Halbkugel | Medikament als Leitkontext, Ratenkauf als Vertiefung |
| Scheitern | an Beispielen gezeigt | selbst untersucht, Startwert-Landkarte |
| Geschwindigkeit | nicht behandelt | Wettrennen mit der Intervallhalbierung |
| Lösungen | bei der Lehrkraft | gestufte Hilfen und direkte Rückmeldung |
| Newton als Person | eigener Exkurs | entfällt oder ein Satz |

Gleich bleiben zwangsläufig Iterationsvorschrift, Herleitung über die Tangente und die Grundtypen des Scheiterns. Abbildungen, Texte und Aufgaben übernehmen wir nicht. Die Arbeit gehört als Vorarbeit ins Literaturverzeichnis.

## 7. Fachliche Punkte, auf die wir achten

- „Differenzierbar und eine Nullstelle vorhanden“ garantiert noch keinen Erfolg. Das Vorjahr formuliert den Merksatz zu stark.
- „Die Zahl richtiger Stellen verdoppelt sich“ gilt ungefähr, nahe der Lösung und bei einfachen Nullstellen.
- Laut Podcast-Zusammenfassung findet Newton das Extremum, das dem Startwert am nächsten liegt. Allgemein stimmt das nicht, wie die Startwert-Landkarte zeigt.
- Die Podcast-Zusammenfassung beruht auf der Episodenbeschreibung, nicht auf dem Ton. Für Zitate und Zeitmarken die Folge selbst anhören.
- **Noch zu belegen:** „Für Gleichungen wie 20t · e^(−0,5t) = 5 gibt es bewiesenermaßen keine allgemeine Lösungsformel aus den Schulfunktionen“ (Station 1). Die Aussage stimmt, steht aber in keiner unserer Quellen. Für die Handreichung eine Quelle suchen, etwa zur Lambert-W-Funktion.

### Verwendete Fachliteratur

- Walz, G. (2021): Fixpunkte und Nullstellen. Klartext für Nichtmathematiker. Springer.
- Neher, M. (2024): Numerische Mathematik. Eine anschauliche modulare Einführung. Springer.
- Projekt MmF, Universität Wien (2025): Arbeitsblatt Newtonsches Näherungsverfahren. Lizenz CC BY-NC-ND 4.0, darf nicht verändert weitergegeben werden.
- Thüringer Institut für Lehrerfortbildung (2011): Lehrerinformation 2, Newtonverfahren (CASIO). Auf CAS-Rechner zugeschnitten.

Wir nutzen daraus nur Ideen und Belege, keine Aufgaben, Texte oder Abbildungen. Banachscher Fixpunktsatz, Fehlerabschätzungen und Konvergenzbeweis gehören in die Sachanalyse der Handreichung, nicht in die Lernumgebung.

## 8. Design

Grundlage ist DESIGN.md 1.2. Alle Anpassungen für dieses Projekt stehen in Designgrundlagen/DESIGN_Newton.md: Lernweg, Merkheft, vierstufige Hilfen, Graphfarben, Newton-Film und Technik.

## 9. Handreichung: was daraus folgt

| Kapitel | Inhalt |
|---|---|
| 1 Einleitung | Idee, Ziel, Podcastbezug |
| 2 Sachanalyse | Herleitung, Konvergenz, Voraussetzungen, Grenzen, Anwendungen |
| 3 Didaktik | Bildungsplan, Lernziele, **didaktische Reduktion**, entdeckendes Lernen mit gestuften Hilfen, Begründung des digitalen Formats, erwartete Schwierigkeiten |
| 4 Einsatz im Unterricht | Verlaufsplan mit Zeitangaben, Texte aus „In eigenen Worten“ zu zweit vergleichen, Kurzfassung, Differenzierung über drei Wege, Übersicht aller Hilfen für die Lehrkraft, Technik |
| 5 Reflexion und Ausblick | Grenzen des Selbststudiums, Erprobung |
| Anhang | Regelaufschrieb als Druckfassung, Begleitheft, Lösungen, Bildschirmfotos, Link und HTML-Datei, Erklärungen |

### Zeitplan: 4 Doppelstunden

Die Summe der Zeiten an den Stationen 1 bis 6 beträgt etwa 3 Stunden. Vier Doppelstunden sind 6 Stunden. Die übrige Zeit ist für das Begleitheft, die Gespräche und den Puffer. Alle Zeiten sind geschätzt und noch nicht erprobt.

| Doppelstunde | Inhalt | Begleitheft | Gespräch am Ende |
|---|---|---|---|
| 1 | Stationen 1 und 2 | Seite 1 | Warum hilft die Tangente bei der Suche? |
| 2 | Station 3, Station 4 Schritte 1 bis 3 | Seiten 2 und 3 | Herleitung zu zweit ohne Vorlage erklären |
| 3 | Station 4 Schritte 4 bis 6, Station 5 | Seiten 3 und 4 | Texte zu schlechten Startwerten vergleichen |
| 4 | Station 6, Selbsttest | Seite 5 | Wie genau darf die Antwort zur Tablette sein? |

- **Wer mehr Zeit braucht:** Station 4 Schritt 4 und Station 5 Schritt 4 (Landkarte) dürfen entfallen. Der Selbsttest wird Hausaufgabe. Alle Lernziele bleiben erreichbar.
- **Wer schneller ist:** Vertiefungen der jeweiligen Station, danach Station 7, Übungsaufgaben oder „Eigene Funktion“.
- **Alles für alle:** Dafür wären etwa 6 Doppelstunden nötig.

Reduktion in der Lernumgebung: kein Konvergenzbeweis, „Folge“ und „Konvergenz“ nur anschaulich, nur eine Variable.

## 10. Offene Entscheidungen

1. Umfang: alle sieben Stationen oder nur der Kernweg?
2. Mit Frau Thäter klären: Reicht die Lernumgebung als Materialteil? Welche Angaben zum Einsatz von KI werden erwartet?

Festgelegt: Leistungsfach als Zielgruppe, Medikament als Leitkontext.
