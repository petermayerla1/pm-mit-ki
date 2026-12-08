# Demo: Evals – Qualität von KI-Antworten messen

Ein fiktiver KI-Assistent für eine Store-Managerin beantwortet 10 Testfragen. Jede Antwort wird automatisch gegen Regeln geprüft, getrennt nach **Trust**, **Relevance** und **Autonomy**.

```bash
python3 run_evals.py                                   # Prompt v1 → 100 %, ship-fähig
python3 run_evals.py --prompt prompts/system_v2.txt    # "hilfsbereiter" Prompt → 10 %, nicht shippen
```

**Früher vs. heute**, also exakter Test gegen Eval bei fünf unterschiedlich formulierten Antworten:
```bash
python3 frueher_vs_heute.py
```

Mit echtem Modell (optional):
```bash
ANTHROPIC_API_KEY=sk-... python3 run_evals.py --model claude
CLAUDE_MODEL=<modellname> ...   # anderes Modell wählen
```

## Was die Demo zeigt

1. **Testfälle sind Daten** → `evals/cases.jsonl`
2. **Anforderungen sind Code** → Funktion `check()` in `run_evals.py`
3. **Ein „netterer“ Prompt kann das Produkt kaputt machen.** v2 klingt harmlos („hilfsbereit, proaktiv“), führt aber dazu, dass der Assistent Zahlen erfindet, ungefragt bestellt und Quellen weglässt.

## Live-Experiment für den Vortrag

Öffnet `prompts/system_v1.txt`, löscht **eine** Zeile (z. B. die Quellen-Regel) und lasst die Evals neu laufen. Genau die betroffene Dimension wird rot, der Rest bleibt grün.

> Das Stub-Modell ist deterministisch und reagiert nur auf die Regeln im Prompt. Das ist didaktisch vereinfacht: Echte Modelle sind weniger vorhersagbar. Genau deshalb braucht man Evals.

## Selbst erweitern
- Neuen Fall in `cases.jsonl` ergänzen (eigene Regel? → `check()` erweitern)
- LLM-as-Judge ergänzen: ein zweites Modell bewertet „Relevanz 1–5“
- Schwelle ändern: `--schwelle 0.9`
