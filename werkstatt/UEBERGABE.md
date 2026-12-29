# Übergabe: Wortarten-Rutsche

Stand: 29.12.2026. Diese Datei reicht, um in einem neuen Chat weiterzuarbeiten. Die Vorlage (Plakat/Artikel zum Modell) bitte nicht hochladen – alles Nötige steht hier und im Code.

## Worum es geht

Lernspiel zur Wortartbestimmung für die Klassen 5 und 6, nach dem Rutschbahnenmodell von Stephanie Schönenberg (Praxis Deutsch 282, 2020). Ein Wort rutscht eine Wendelrutsche hinunter. An jeder Station entscheidet das Kind mit einer Probe „möglich“ oder „nicht möglich“; je nach Antwort landet das Wort in einem Becken. Spielbar am Handy, Laptop und an der Tafel.

Stationen (Hauptprobe / zweite Probe im Reiter):

0. Start: veränderbar? – Knöpfe „veränderbar“ / „nicht veränderbar“. Nicht veränderbar → „Restekiste“.
1. Person du___st / 3er-Reihe Tempusprobe → Verb
2. Einsetzprobe der___Blins (Blins = Fantasiewort) / steigerbar? → Adjektiv
3. der/die/das-Test (Artikelprobe) / Pluralprobe viele-Test → Nomen
4. Artikel+Pronomen · Kombinationstest (passt vor Bruder, Tasche, Eis?) → Artikelwörter, sonst Pronomen (Ersatzprobe als Erklärung)

Becken: Verb, Adjektiv, Nomen, Artikelwörter, Pronomen, „Restekiste“.

## Wo alles liegt

- GitHub (öffentlich): `ninaeberhard2-create/wortarten-rutsche`, Branch `main`. Im Hauptordner das fertige Spiel: `index.html`, `lexikon.js`, `README.md`, `.nojekyll`. Branch `neon-version` = alter Neon-Look.
- `werkstatt/` = Quellen:
  - `spiel/template.html` – der Spielcode. Nie `index.html` direkt ändern.
  - `spiel/wdata.js` – 89 ältere eingebaute Wörter mit fertigen Probenzeilen und eigenen Reiter-Texten (ALT).
  - `wortliste/wx.txt` – die übrigen 411 eingebauten Wörter (eine Zeile pro Wort, Felder wie im Wörterbuch). Wird von Hand gepflegt.
  - `wortliste/build.py` (+ `closed.py`, `kids.py`, `notes2.py`, `blocklist.py`) – baut das Wörterbuch `lexikon.js` für „Eigene Wörter“ (~9.480 Wörter, CC BY-SA 4.0, Quellen in der README).
  - `wortliste/chk/chk500.py` – prüft die 500 eingebauten Wörter auf Eindeutigkeit.
  - `tests/` – Playwright-Tests.
- Claude-Artifact „Wortarten-Rutsche“: Slug `0eaa1058-745d-4d44-a566-51e3b7d85703`, Dateien `index.html` + `lexikon.js`, Fähigkeit `tts`. Aktualisieren mit `get_artifact` (für `base_version`) und dann `publish_files` mit beiden Dateien.

## So wird gearbeitet

1. Repo holen. Für Tests und Prüfskripte einmal `sh werkstatt/einrichten.sh` (verknüpft die erwarteten Ordner unter /home/claude). Nur zum Neubau des Wörterbuchs: `sh werkstatt/wortliste/daten_holen.sh`.
2. Ändern in `werkstatt/…`.
3. Bauen: `python3 werkstatt/bauen.py` (nur Spiel) oder `python3 werkstatt/bauen.py --lexikon` (Wörterbuch neu). Der Neubau ergibt exakt das bisherige `lexikon.js`.
4. Prüfen: `tests/shot31.py` (500 Wörter ohne Hinweis), `tests/shot32.py` (Sperrliste), `tests/shot21.py` (ganze Runden L1–L3 auf 4 Bildschirmgrößen), `tests/shot28.py` (Layouts inkl. Tafel), `tests/shot29.py` (eigene Wörter), `tests/chk.py` (Wortzeilen). `chk500.py` meldet nur die bekannten 5 Fälle (dein, kein, unser – Reiter gesperrt; aber, Garten – Groß-/Kleinschreibung trennt).
5. Commit als `Nina Eberhard <ninaeberhard2-create@users.noreply.github.com>`, Push mit `git -c push.negotiate=true push origin main`, dann Artifact aktualisieren. GitHub gilt als abgesprochen; Pages-Freischaltung wurde nie geprüft.

## Festgelegt (nur nach Rückfrage ändern)

- Begriffe genau wie im Modell (siehe oben), auch auf Knöpfen und Becken.
- Look: Tusche-/Rubber-Hose-Linienstil, kräftige, sitzende Linien, Punktraster im Hintergrund. Farben: Tinte #141414, Creme #FBF7EC, Papier #F4EFE3; Becken V #FF6B6B, A #46D98A, N #6E98FF, B #B5D8FF, P #C4A2FF, R #DCD8CC; „möglich“-Weg Türkis #2FD9CC, „nicht möglich“ Orange #FF7A26. Knöpfe mit Kontrast mindestens 7:1.
- Sprachausgabe nur in Level 1 (Claude-tts, Deutsch); ohne Erlaubnis keine Browserstimme als Ersatz. Serien nur bei 3/5/10 anzeigen, nicht vorlesen.
- Tafel/Desktop: Queransicht ab 640 px Breite, Vollbild-Knopf, keine zweite Spalte.
- Text unter dem Spiel nur: „Nach dem Rutschbahnenmodell von Stephanie Schönenberg (Praxis Deutsch 282, 2020).“ (ohne „vereinfacht“).
- 500 eingebaute Wörter (133 V, 121 A, 141 N, 4 B, 11 P, 90 R), alle eindeutig: keine Probe, die „nicht möglich“ sein soll, ergibt ein echtes Wort; keine zweite Lesart (gleiche Schreibung, Form eines anderen Worts, verwandtes Wort wie jetzt/jetzig); kein Hinweis nötig. Im normalen Modus erscheint nie ein Hinweis.
- Eigene Wörter: bis 20, gespeichert nur auf dem Gerät; Tippfehler → „Meinst du …?“, Groß/klein, Grundform; Wortart nie verraten. Gelber Hinweis „Nicht ganz eindeutig“ nur bei unklaren Wörtern (z. B. bitte, jetzt, sein, oft).
- Sperrliste für Schimpfwörter, obszöne und abwertende Wörter: im Spiel nur Prüfsummen, im Repo kodiert. Antwort nur „kenne ich leider nicht“. Neutrale Wörter (schwul, Jude, behindert, Opfer), milde (dumm, doof, Mist) und Wörter zu Gewalt/Drogen bleiben drin.
- Keine gespeicherten Highscores, keine Namen, keine Daten.

## Offen (besprochen, nicht gebaut, Nina hat noch nicht entschieden)

- Klassenmodi: Team-Duell Rot gegen Blau an der Tafel; Abstimmen per Daumen an kniffligen Stationen; Duell mit geteiltem Bildschirm plus eingebautem Touch-Test (ActivPanels haben 10–20 Touchpunkte, alte ActivBoards teils nur 2). Multiplayer mit eigenen Geräten bräuchte einen Server → Datenschutz, nur mit Schule.
- Weitere Modi: Satz-Modus (Wort markiert im Satz, Empfehlung Nr. 1), Fehlerjagd (Empfehlung Nr. 2), Vorhersage, Wort gesucht, Fallen stellen, Satz bauen.
