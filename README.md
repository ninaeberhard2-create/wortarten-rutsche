# Wortarten-Rutsche

Ein Arcade-Lernspiel zu Wortarten für die Klassen 5 und 6. Ein Wort rutscht durch eine Röhrenrutsche mit fünf Stationen. An jeder Station machen die Kinder eine grammatische Probe und entscheiden: **klappt** oder **klappt nicht**. Richtig sortiert landet das Wort im Becken für Verb, Adjektiv, Nomen, Artikelwort, Pronomen oder in der Restekiste.

## Spielen

Die Datei `index.html` im Browser öffnen, oder über GitHub Pages spielen. Es wird nichts installiert, das Spiel läuft komplett im Browser.

Steuerung: Knöpfe antippen oder Tasten ← (klappt) und → (klappt nicht).

## Level

| Level | Vorschläge | Timer |
|---|---|---|
| 1 | Die fertige Probe steht da (du malst) | nein |
| 2 | Nur der Rahmen (du ___st), die Lösung kommt nach der Antwort | nein |
| 3 | Nur der Rahmen | ja, mit drei Leben |

## Die Stationen

1. **Start-Test:** Kann sich das Wort ändern? Wenn nicht, geht es in die Restekiste.
2. **du-Test oder Tempus-Test:** Verb
3. **Ding-Test oder Steiger-Test:** Adjektiv
4. **Artikel-Test oder viele-Test:** Nomen
5. **Nomen-Test:** passt es vor Bruder, Tasche und Eis? Dann Artikelwort, sonst Pronomen (mit Ersatzprobe)

Die Reihenfolge ist fest: Die erste Station, an der eine Probe klappt, bestimmt das Becken.

## Didaktische Entscheidungen

- 102 Beispielwörter: je 23 Verben, Adjektive und Nomen, 8 Artikelwörter, 4 Pronomen und 21 Wörter für die Restekiste. Jede Runde zieht 10 davon.
- Pronomen sind die Schwachstelle des Modells: Fast jedes Pronomen hat eine Form, die vor Nomen klappt (wir → unser Bruder, sie → ihr Bruder). „ich“ und „er“ spielen in allen Leveln mit, „du“ und „sie“ nur in Level 1, wo die Probe fertig angezeigt wird. „es“ fehlt bewusst: In „Es schneit“ lässt es sich weder ersetzen noch verändern.
- Die Beispielwörter sind so gewählt, dass jede Probe eindeutig ausgeht, auch wenn die Kinder die Formen selbst bilden. Aussortiert sind zum Beispiel „jemand“ (jemandes Eis), „sie“ (ihr Bruder), „unten“ (untere), „schön“ (schönen, geschönt) oder „Buch“ (du buchst).
- Der Ding-Test ersetzt das Kunstwort „Blins“ aus dem Original.
- Nach dem Landen färbt sich die Probenkarte in der Wortart-Farbe und zeigt, welche Probe entschieden hat (zum Beispiel „Artikel-Test: die Banane klappt“). In Level 1 und 2 geht es erst mit „Weiter“ weiter, die Kinder bestimmen das Tempo. In Level 3 geht es nach gut vier Sekunden automatisch weiter.
- Zwei Proben pro Station stehen als Reiter nebeneinander, welche zuerst gezeigt wird, entscheidet der Zufall.
- Vorlesen per Lautsprecher-Knopf, automatisches Vorlesen und Spielgeräusche sind beim Start aus und lassen sich oben rechts einschalten. Wie die Stimme klingt, hängt vom Gerät ab.
- Farben haben je eine Aufgabe: Wortart-Farben nur in den Becken, Cyan und Orange nur für ✓ und ✗. Nichts blinkt öfter als dreimal pro Sekunde, und „Bewegung reduzieren“ wird respektiert.

## Grundlage

Nach dem Rutschbahnenmodell von Stephanie Schönenberg: „Woran erkennt man Wortarten am besten? Ein Rutschbahnenmodell zur Systematisierung von Wortarten einsetzen“, Praxis Deutsch 282 (2020). Das Spiel ist eine eigene, vereinfachte Umsetzung für die Klassen 5 und 6.
