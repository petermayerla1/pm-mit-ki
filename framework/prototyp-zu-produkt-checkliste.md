# Checkliste: Vom Prototyp zum Produkt

Geht diese Liste durch, bevor ihr einen KI-Prototyp „ins Produkt übernehmt“. Jedes **Nein** ist Arbeit, die noch vor euch liegt. Das ist kein Grund, aufzuhören.

## Problem & Nutzer
- [ ] Gibt es eine schriftliche Hypothese, und wurde sie mit **echten** Nutzern getestet?
- [ ] Haben mindestens 5 echte Nutzer den Prototyp benutzt, ohne dass ihr danebensaßt?
- [ ] Wisst ihr, was Nutzer **stattdessen** tun würden (Alternative, Workaround)?

## Daten & Kontext
- [ ] Läuft der Prototyp mit echten, unvollständigen Daten?
- [ ] Ist der Kontext (Rolle, Historie, Berechtigungen) dynamisch statt hardcoded?
- [ ] Ist klar, welche Daten das Modell sehen darf und welche nicht?

## Qualität
- [ ] Gibt es ein Eval-Set mit mindestens 50 realistischen Fällen, inklusive Randfällen?
- [ ] Gibt es definierte Schwellen („ab X % shippen wir“)?
- [ ] Laufen die Evals automatisch bei jeder Prompt-/Modelländerung?
- [ ] Wisst ihr, wie das System **scheitert**, nicht nur wie es gelingt?

## Vertrauen
- [ ] Zeigt das System Quellen, Begründungen und Unsicherheit?
- [ ] Kann der Nutzer korrigieren, und fließt die Korrektur zurück?

## Autonomie
- [ ] Ist dokumentiert, was der Agent selbst tun darf und wann er fragen muss?
- [ ] Gibt es ein Rückgängig / einen menschlichen Freigabeschritt für folgenreiche Aktionen?

## Architektur
- [ ] Ist entschieden: Core, Branchen-Core oder Kundenkonfiguration?
- [ ] Ist der Code wartbar, also kein „Vibe-Code“, den niemand versteht?
- [ ] Kosten pro Anfrage bekannt und tragbar?

## Betrieb
- [ ] Monitoring für Qualität im Live-Betrieb (nicht nur Uptime)?
- [ ] Datenschutz / Compliance geprüft (besonders Pharma, Finanzen, Gesundheit)?
