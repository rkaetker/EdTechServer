# Stunden: Calliope Workshop

Jede konkrete Stunde dieses Kurses wird als `<id>.json` in diesem Ordner
definiert. Der Datensatz enthält `id`, `label`, `title`, `subtitle`,
`description`, `number` (manuell gepflegt, z. B. `01/12`) und `elements`.
Eine Klasse wählt Stunden in ihrer `class.json` anhand der IDs unter
`content.lessons` aus.

`elements` ist eine geordnete Liste von wiederverwendbaren Inhalten. Jedes
Element hat einen `type`, eine `heading` und optional einen `subtitle`. Die
gemeinsame Elementvorlage stellt weiße Karten mit Überschrift und Untertitel
bereit. Für `type: "gallery"` enthält das Element zusätzlich `images` mit
Bildblöcken. Jeder Bildblock enthält `image` (Dateiname aus dem Kursordner
`images/`), `alt`, `heading` und `text`. Siehe
[`erste-stunde.json`](erste-stunde.json) als Beispiel.

## Multiple-Choice-Element

Das Element `type: "multiple-choice"` zeigt eine oder mehrere Fragen mit
anklickbaren Antwortmöglichkeiten an. Jede Frage hat einen Fragetext
(`prompt`) und eine Liste von Antwortmöglichkeiten (`options`). Eine
Antwortmöglichkeit besteht aus dem Anzeigetext (`text`) und einem booleschen
Feld (`correct`), das angibt, ob diese Antwort richtig ist. Pro Frage muss
mindestens eine Antwort als richtig markiert sein; mehrere richtige Antworten
sind möglich. Lernende können mehrere Antworten auswählen und ihre Auswahl
pro Frage prüfen.

JSON-Format:

```json
{
  "type": "multiple-choice",
  "heading": "Was weißt du schon?",
  "subtitle": "Wähle alle richtigen Antworten aus.",
  "questions": [
    {
      "prompt": "Was kann der Calliope anzeigen?",
      "options": [
        {
          "text": "Text",
          "correct": true
        },
        {
          "text": "Ein LED-Muster",
          "correct": true
        },
        {
          "text": "Eine Tasse Tee",
          "correct": false
        }
      ]
    }
  ]
}
```
