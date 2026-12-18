# Wortarten-Rutsche

Ein Lernspiel zu Wortarten für die Klassen 5 und 6 nach dem Rutschbahnenmodell. Ein Wort rutscht eine Wendelrutsche hinunter. Am Start entscheiden die Kinder, ob das Wort **veränderbar** oder **nicht veränderbar** ist, danach an jeder Station, ob die Probe **möglich** oder **nicht möglich** ist. Richtig sortiert landet das Wort im Becken für Verb, Adjektiv, Nomen, Artikelwörter, Pronomen oder in der „Restekiste“.

## Spielen

Die Datei `index.html` im Browser öffnen, oder über GitHub Pages spielen. Es wird nichts installiert, das Spiel läuft komplett im Browser.

Steuerung: Knöpfe antippen oder Tasten ← (möglich) und → (nicht möglich).

## Auf der Tafel und am Laptop

Im Querformat (ab 640 px Breite, also auch auf dem Handy quer) wechselt das Spiel in eine eigene Ansicht: links das Spielfeld in voller Höhe, rechts Punkteleiste, Probenkarte und große Knöpfe. Schrift und Knöpfe wachsen mit der Bildschirmgröße, damit das Spiel auch von hinten im Klassenraum lesbar ist und sich auf einer digitalen Tafel per Touch spielen lässt. Der Knopf mit den vier Ecken schaltet auf Vollbild. Die Hinweise für Lehrkräfte stehen unter dem Spiel.

## Level

| Level | Vorschläge | Timer |
|---|---|---|
| 1 | Die fertige Probe steht da (du malst) | nein |
| 2 | Nur der Rahmen (du ___st), die Lösung kommt nach der Antwort | nein |
| 3 | Nur der Rahmen | ja, mit drei Leben |

## Die Stationen

Alle Begriffe stammen aus der Rutschbahn-Vorlage.

1. **Start:** veränderbar? Wenn nicht veränderbar, geht es in die „Restekiste“.
2. **3er-Reihe Tempusprobe** oder **Person du___st:** Verb
3. **steigerbar?** oder **Einsetzprobe der___Blins:** Adjektiv
4. **Pluralprobe (viele-Test)** oder **der/die/das-Test (Artikelprobe):** Nomen
5. **Artikel+Pronomen:** Kombinationstest ___Bruder/___Tasche/___Eis möglich, dann Artikelwörter, sonst Pronomen (mit Ersatzprobe)

Die Reihenfolge ist fest: Die erste Station, an der eine Probe möglich ist, bestimmt das Becken. steigerbar? und die Einsetzprobe stehen in der Vorlage untereinander; im Spiel teilen sie sich eine Station mit zwei Reitern, weil beide ins Adjektiv-Becken führen, genauso wie Tempusprobe und Person beim Verb.

## Eigene Wörter

Im Menü gibt es neben den drei Leveln „Eigene Wörter“. Dort tippen Kinder oder Lehrkräfte bis zu 20 Wörter ein, einzeln oder mit Komma getrennt, und wählen ein Level. Die Liste bleibt auf dem Gerät gespeichert.

- **Tippfehler:** Kennt das Spiel ein Wort nicht, fragt es „Meinst du …?“ und bietet die passenden Wörter zum Antippen an, zum Beispiel „Elefannt“ → „Elefant“, „schoen“ → „schön“.
- **Groß und klein:** „hund“ → „Meinst du „Hund“? Nomen schreibt man groß.“
- **Grundform:** „läuft“ oder „größer“ → „Meinst du die Grundform „laufen“ / „groß“?“
- **Unbekannte Wörter:** Findet das Spiel nichts Passendes, sagt es das und bittet um ein anderes Wort.
- **Schimpfwörter:** Schimpfwörter, obszöne und abwertende Wörter sind gesperrt, auch in Formen und Zusammensetzungen (gefickt, Hurensohn, supergeil). Das Spiel antwortet darauf nur „kenne ich leider nicht“ und schlägt nichts vor. Die Sperrliste steht als Prüfsummen in `lexikon.js`, nicht im Klartext. Neutrale Wörter wie schwul, Jude, behindert oder Opfer bleiben drin, auch wenn sie auf dem Schulhof als Schimpfwort benutzt werden.
- Die Wortart wird nicht angezeigt, die finden die Kinder auf der Rutsche heraus.

## Nicht ganz eindeutig

Ist ein eigenes Wort nicht ganz eindeutig, steht beim Rutschen ein gelber Hinweis in der Probenkarte, sonst nicht. Beispiele: „bitte“ kann auch ein Verb sein (ich bitte, bittend) oder großgeschrieben ein Nomen (die Bitte), bei „jetzt“ ist „jetzig“ (der jetzige Zeitpunkt) ein anderes Wort, „sein“ kann auch Artikelwort sein (sein Bruder), „jeder“ ist allein ein Pronomen (Jeder lacht.), „oft“ lässt sich steigern und gehört trotzdem in die Restekiste. Ist eine Probe bei einem Wort gar nicht möglich (zum Beispiel steigerbar? bei „tot“), ist dieser Reiter gesperrt. Die 500 eingebauten Wörter brauchen keinen Hinweis.

## Gestaltung

- Tusche-Strichzeichnung auf cremefarbenem Punktraster: schwarze Linien in gleicher Stärke, kurze Schraffurstriche für Volumen, alles hinter der Säule vollflächig schwarz.
- Farbe nur, wo sie etwas bedeutet: Wortart-Farben in den Becken, Türkis für möglich, Orange für nicht möglich. An der aktiven Station sind genau die zwei möglichen Wege eingefärbt.
- Die Wortkarte ist eine kleine Figur mit Augen und einem winkenden Arm. Auf der Rückseite der Wendel rutscht sie hinter der Säule entlang.
- Kontraste der Knöpfe (Schrift zu Hintergrund): möglich 10,5:1, nicht möglich 7,1:1, Weiter 12,9:1, Level- und Menüknöpfe 17,2:1. Becken und gefärbte Probenkarte mindestens 6,6:1.
- Die frühere Neon-Pixel-Version liegt im Branch `neon-version`.

## Didaktische Entscheidungen

- 500 eingebaute Wörter: 133 Verben, 121 Adjektive, 141 Nomen, 4 Artikelwörter, 11 Pronomen und 90 Wörter für die Restekiste. Jede Runde zieht 10 davon. Alle 500 sind automatisch geprüft und eindeutig: Keine Probe, die „nicht möglich“ sein soll, ergibt zufällig ein echtes Wort (zum Beispiel fällt „Fisch“ raus, weil es „du fischst“ gibt, und „Kind“, weil „Kinder“ wie eine Steigerung aussieht). Kein Wort hat eine zweite Lesart: keine gleiche Schreibung in einer anderen Wortart, keine Form eines anderen Worts, kein verwandtes Wort, das wie eine Form aussieht. Deshalb fehlen zum Beispiel „jetzt“ (der jetzige Zeitpunkt), „heute“, „sehr“ (mehr, am meisten), „jeder“ (Jeder lacht.), „er“ (Du erst!), „Tisch“ (du tischst auf) und „wütend“ (von wüten). Bei „dein“, „kein“ und „unser“ ist der Reiter steigerbar? gesperrt, weil es „deiner“, „keiner“ und „unserer“ als eigene Wörter gibt.
- Pronomen sind die Schwachstelle des Modells: Fast jedes Pronomen hat eine Form, die vor Nomen passt (wir → unser Bruder, sie → ihr Bruder). „ich“ und „er“ spielen in allen Leveln mit, „du“ und „sie“ nur in Level 1, wo die Probe fertig angezeigt wird. „es“ fehlt bewusst: In „Es schneit“ lässt es sich weder ersetzen noch verändern.
- Die Beispielwörter sind so gewählt, dass jede Probe eindeutig ausgeht, auch wenn die Kinder die Formen selbst bilden. Aussortiert sind zum Beispiel „jemand“ (jemandes Eis), „sie“ (ihr Bruder), „unten“ (untere), „schön“ (schönen, geschönt) oder „Buch“ (du buchst).
- Die Einsetzprobe nutzt wie die Vorlage das Fantasiewort „Blins“. Weil es kein echtes Nomen ist, zählt nur, ob das Wort in die Lücke passt. Die Probenkarte sagt dazu: „Blins ist ein Fantasiewort.“
- Nach dem Landen färbt sich die Probenkarte in der Wortart-Farbe und zeigt, welche Probe entschieden hat (zum Beispiel „der/die/das-Test → die Banane ist möglich“). In Level 1 und 2 geht es erst mit „Weiter“ weiter, die Kinder bestimmen das Tempo. In Level 3 geht es nach gut vier Sekunden automatisch weiter.
- Zwei Proben pro Station stehen als Reiter nebeneinander, in der Reihenfolge der Vorlage. Welche zuerst ausgewählt ist, entscheidet der Zufall.
- Vorlesen gibt es nur in Level 1: per Lautsprecher-Knopf in der Probenkarte oder automatisch über die Sprechblase oben rechts. In Level 2 und 3 ist die Sprachausgabe aus, weil die Kinder die Formen dort selbst bilden. Automatisches Vorlesen und Spielgeräusche sind beim Start aus. Wie die Stimme klingt, hängt vom Gerät ab.
- Vorgelesen wird Deutsch, mit einem eigenen Sprechtext ohne Pfeile, Lücken und Zeichen (zum Beispiel „Dreier-Reihe“ statt „3er-Reihe“). Mit der Browser-Stimme wählt das Spiel die beste installierte deutsche Stimme, bevorzugt erweiterte oder natürliche Stimmen, und meidet Spaß-Stimmen.
- Wer mehrere Wörter ohne Fehler sortiert, bekommt Bonuspunkte. Bei 3, 5 und 10 richtig hintereinander erscheint ein kurzer Hinweis auf der Karte; er wird nicht vorgelesen.
- Nichts blinkt öfter als dreimal pro Sekunde, und „Bewegung reduzieren“ wird respektiert.

## Wortliste und Lizenz

Die Wortliste für eigene Wörter (`lexikon.js`, rund 9.500 Wörter mit ihren Formen) stammt aus german-pos-dict (languagetool-org), über die npm-Pakete german-verbs-dict, german-adjectives-dict und german-words-dict (RosaeNLG), ursprünglich Morphy (Wolfgang Lezius), erweitert von korrekturen.de. Die Häufigkeiten kommen aus wordfreq (Robyn Speer). Ergänzt um handgeschriebene Artikelwörter, Pronomen, Restekiste-Wörter und Hinweise. `lexikon.js` steht deshalb unter [CC BY-SA 4.0](https://creativecommons.org/licenses/by-sa/4.0/).

## Grundlage

Nach dem Rutschbahnenmodell von Stephanie Schönenberg: „Woran erkennt man Wortarten am besten? Ein Rutschbahnenmodell zur Systematisierung von Wortarten einsetzen“, Praxis Deutsch 282 (2020). Das Spiel ist eine eigene digitale Umsetzung.
