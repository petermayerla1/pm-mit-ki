# Product Management mit KI – vom Prototypen bis zur fertigen Software

**Peter Mayer · Product @ aily labs**

> Wie verändert KI den Weg von der Produktidee zur nutzbaren Software?
> Und wie wird aus einem schnellen Experiment ein Produkt mit echtem Mehrwert?

Dieses Repo ist der Vortrag. Es gibt keine Folien. Hier liegt alles, was ihr braucht, um die Methode selbst anzuwenden.

---

## Die These in drei Sätzen

1. **Bauen ist billig geworden.** Mit KI steht ein klickbarer Prototyp an einem Nachmittag statt in drei Sprints.
2. **Der Engpass ist gewandert.** Die Frage lautet nicht mehr *„Können wir das bauen?“*, sondern *„Sollten wir das bauen – und woher wissen wir, dass es funktioniert?“*
3. **Zum Produkt wird ein Prototyp erst durch Kontext, Evals und Vertrauen.** Code allein reicht dafür nicht.

## Der Weg – vier Phasen

```
  ┌──────────────┐   ┌──────────────┐   ┌──────────────┐   ┌──────────────┐
  │ 1 VERSTEHEN  │──▶│ 2 PROTOTYP   │──▶│ 3 ERPROBEN   │──▶│ 4 UMSETZEN   │
  │ Nutzer &     │   │ Inception →  │   │ Evals,       │   │ Core vs.     │
  │ Kontext      │   │ Agent baut   │   │ Benchmarks,  │   │ Konfiguration│
  │              │   │              │   │ echte Nutzer │   │ Vertrauen    │
  └──────────────┘   └──────────────┘   └──────────────┘   └──────────────┘
         ▲                                                        │
         └────────────── Lernen fließt zurück ────────────────────┘
```

| Phase | Was KI beschleunigt | Was KI **nicht** abnimmt |
|---|---|---|
| **1 Verstehen** | Interviews transkribieren und clustern, Muster in Nutzungsdaten finden, Hypothesen formulieren | Mit echten Menschen reden. Entscheiden, welches Problem es wert ist |
| **2 Prototyp** | Aus einer Inception (Problem, Persona, Journey) baut ein Agent in Stunden einen klickbaren Prototyp | Die Inception selbst. Ein guter Prototyp folgt aus einer klaren Spezifikation |
| **3 Erproben** | Testfälle generieren, Antworten automatisch bewerten, Varianten parallel testen | Festlegen, was „gut“ heißt, also die Bewertungskriterien |
| **4 Umsetzen** | Code, Tests, Doku, Migrationen | Architekturentscheidungen: Was ist Core, was ist kundenspezifisch? |

## Inhalt des Repos

| Ordner | Was drin ist |
|---|---|
| [`talk/`](talk/) | Der Vortrag als Leitfaden mit Sprechertext, Ablauf und Diskussionsfragen, plus Belege aus Just Product 2026 |
| [`framework/`](framework/) | Templates: Inception, Prototyp→Produkt-Checkliste, Eval-Plan |
| [`prompts/`](prompts/) | Prompt-Bibliothek für jede Phase, zum Kopieren und Anpassen |
| [`demo/`](demo/) | Mini-Eval-Harness in Python. Zeigt, wie man misst, ob ein KI-Feature gut ist |
| [`uebung/`](uebung/) | Hands-on: in 90 Minuten von der Idee zum evaluierten Prototyp |

## Schnellstart Demo

```bash
cd demo
python3 frueher_vs_heute.py          # klassischer Test vs. Eval im direkten Vergleich
python3 run_evals.py                 # läuft offline mit einem Stub-Modell
ANTHROPIC_API_KEY=... python3 run_evals.py --model claude   # optional mit echtem Modell
```

## Die Takeaways

1. **Schreibt Spezifikationen, keine Feature-Listen.** Eine gute Inception ist der neue Prompt.
2. **Prototypen sind Fragen, keine Antworten.** Jeder Prototyp braucht die Hypothese, die er testet.
3. **Ohne Evals kein Produkt.** Wer nicht messen kann, ob die KI gut antwortet, shippt ein Gerücht.
4. **Kontext schlägt Modell.** Der größte Hebel liegt fast immer darin, *was* das Modell über Nutzer und Situation weiß.
5. **Schützt den Core.** Was für alle Kunden gilt, gehört in den Core, alles andere in die Konfiguration. Sonst baut ihr zehn Prototypen statt ein Produkt.
6. **Baut Werkzeuge, nicht nur Features.** Agents, die beim Verstehen, Prototypen, Bewerten und Umsetzen helfen, beschleunigen jedes künftige Feature (AI for AI).

## Weiterlesen

Die Talks von **Just Product 2026** (München, Oktober 2026), auf die sich der Vortrag bezieht, mit Kernaussage und Links: [`talk/just-product-anker.md`](talk/just-product-anker.md). Zum Einstieg in Evals besonders empfehlenswert: Catalina Turlea (lovelaice.com), Jens Rusitschka (kickboost.io) und das Makers Manifesto (makersmanifesto.org).

---

*Hinweis: Beispiele aus der Praxis sind anonymisiert. Kundennamen und interne Details sind bewusst weggelassen.*
