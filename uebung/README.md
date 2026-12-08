# Übung: In 90 Minuten von der Idee zum evaluierten Prototyp

**Teams:** 2–3 Personen · **Tools:** ein LLM-Chat + ein Coding-Agent eurer Wahl

## Ausgangslage (wählt eine)
1. **Lernassistent:** Studierende vor der Prüfung wissen nicht, *was* sie wiederholen sollten.
2. **Mensa-Agent:** Studierende mit Unverträglichkeiten verbringen zu viel Zeit damit, den Speiseplan zu prüfen.
3. **Eigene Idee:** muss ein echtes Problem einer echten Person sein, die ihr heute noch fragen könnt.

## Ablauf

| Zeit | Schritt | Ergebnis | Hilfsmittel |
|---|---|---|---|
| 0–15 | **Verstehen:** 2 Kurzinterviews mit Kommiliton:innen (5 Min. je) | Notizen + 1 Hypothese | `prompts/01-verstehen.md` |
| 15–30 | **Inception** schreiben, dann vom Modell angreifen lassen | Inception, 1 Seite | `framework/inception-template.md`, `prompts/02-inception.md` |
| 30–55 | **Prototyp** vom Coding-Agent bauen lassen | lauffähiger Klick-Prototyp | `prompts/03-prototyp.md` |
| 55–75 | **Evals:** 10 Testfälle + Regeln, nach dem Muster in `demo/` | `cases.jsonl` + Score | `prompts/04-evals.md`, `demo/` |
| 75–90 | **Pitch** (3 Min. pro Team) | siehe unten | `framework/prototyp-zu-produkt-checkliste.md` |

## Pitch – genau drei Fragen
1. Welche Hypothese habt ihr getestet, und was hat der Prototyp ergeben?
2. Wie gut ist euer Prototyp laut Evals, und wo scheitert er?
3. Was ist der **größte** offene Punkt auf der Checkliste, bevor daraus ein Produkt werden könnte?

> Bewertet wird nicht, wessen Prototyp am schönsten aussieht.
> Gewonnen hat das Team, das am ehrlichsten sagen kann, **was es noch nicht weiß**.
