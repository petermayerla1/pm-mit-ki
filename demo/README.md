# Demos

## A · Vom Chat zum Intelligent UI → [`intelligent-ui/index.html`](intelligent-ui/index.html)

**Live:** https://petermayerla1.github.io/pm-mit-ki/demo/intelligent-ui/. Alternativ die Datei lokal im Browser öffnen, sie läuft auch offline und braucht keine Installation. Links steht Stufe 1, ein Chat mit derselben Textwand für alle. Rechts steht Stufe 2: Eine **Kontextplattform** (Rolle, Situation, Rechte) entscheidet, welche **Content-Bausteine** geliefert werden (Warnung, Kennzahl, Trend, Vergleich, Aktion, jeweils mit Quelle), und **Render-Regeln** entscheiden, wie sie erscheinen.

Ausprobieren: Rolle und Situation umschalten, dann auf „JSON“ klicken und sehen, was die Plattform wirklich ausliefert. Im Code (`contentDelivery`, `RULES`, `COMPONENTS`) sind die drei Schichten getrennt kommentiert.

**In der Praxis standardisiert:** Dasselbe Muster gibt es als offenes Protokoll, [A2UI](https://github.com/google/A2UI) von Google. Der Agent beschreibt die Oberfläche als deklaratives JSON, und die App rendert sie mit ihrem eigenen Komponentenkatalog, nativ auf Web, Android und iOS. Verwandt sind [AG-UI](https://github.com/ag-ui-protocol/ag-ui) (Verbindung Agent-Backend ↔ Frontend) und A2A (Agent ↔ Agent). Diese Demo ist bewusst ohne Framework gebaut, damit man das Prinzip in einer Datei sieht.

---

# B · Evals – Qualität von KI-Antworten messen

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
