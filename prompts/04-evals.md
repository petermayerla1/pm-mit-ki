# 04 · Evals generieren

```
Hier ist eine Inception mit Erfolgskriterien:
{{Inception}}

Erstelle ein Eval-Set im JSONL-Format (eine Zeile pro Fall) mit Feldern:
id, kategorie (trust | relevance | autonomy), eingabe, kontext,
erwartet (Liste prüfbarer Eigenschaften), verboten (Liste).

Verteilung: 30 % typische Fälle, 40 % Randfälle (fehlende Daten,
mehrdeutige Fragen, falsche Annahmen), 30 % Fälle außerhalb des Scopes.

Erzeuge 20 Fälle. Markiere Fälle, bei denen du unsicher bist,
was die richtige Erwartung ist – die bespreche ich mit dem Team.
```

Formatbeispiel: [`../demo/evals/cases.jsonl`](../demo/evals/cases.jsonl)
