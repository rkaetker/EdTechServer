# Arbeitsblätter: Arduino Workshop

Arbeitsblätter sind eigenständige, druckoptimierte Kursinhalte. Sie liegen
getrennt von den Stunden im Ordner `worksheets/` und benötigen keinen Eintrag
in einer Klassenkonfiguration. Ein Arbeitsblatt wird im Browser über
`/courses/<Kurs-ID>/worksheets/<Arbeitsblatt-ID>` geöffnet. Beispiel:

`/courses/arduino-workshop/worksheets/zweite-stunde`

Über **Drucken / als PDF speichern** öffnet sich der Druckdialog des Browsers.
Dort kann als Drucker bzw. Ziel **Als PDF speichern** ausgewählt werden. Die
Seite ist im A4-Format angelegt; Browserkopf- und -fußzeilen können im
Druckdialog deaktiviert werden.

## Aufbau einer Arbeitsblattdatei

Jedes Arbeitsblatt wird als `<id>.json` gespeichert. `elements` verwendet
dieselben Elementtypen und Datenfelder wie eine Stunde. Die vorhandenen
Vorlagen für `instructions`, `table`, `gallery` und `multiple-choice` werden
wiederverwendet; Schriftgrößen, Abstände und Druckdarstellung werden vom
Worksheet-Stylesheet kompakt angepasst.

```json
{
  "id": "zweite-stunde",
  "label": "LED-Matrix – Arbeitsblatt",
  "course_title": "Arduino Workshop",
  "title": "LED-Matrix programmieren",
  "subtitle": "Spickzettel und Aufgaben zur 2. Stunde",
  "description": "Die wichtigsten Inhalte auf einen Blick.",
  "number": "02/12",
  "footer": "Yemp EdTech · Arduino Workshop",
  "elements": [
    {
      "type": "table",
      "heading": "Befehle",
      "headers": ["Befehl", "Wirkung"],
      "rows": [["loeschen();", "Schaltet alle LEDs aus."]]
    }
  ]
}
```

`id`, `title` und `elements` sind erforderlich. `label`, `course_title`,
`subtitle`, `description`, `number` und `footer` sind optional. Für Tabellen
werden `headers` und `rows`, für Anleitungen `steps` und für Galerien `images`
wie bei Stunden verwendet. Bilddateien liegen im Kursordner `images/`; im
Element wird ihr Pfad relativ zu diesem Ordner referenziert. Unbekannte
Elementtypen werden nicht dargestellt.

`zweite-stunde.json` ist ein vollständiges Beispiel zum Thema LED-Matrix,
passend zur gleichnamigen Arduino-Stunde. Dieses Format ist absichtlich
unabhängig von der Klassen-Navigation und der Lesson-Logik.
