# Eval-Plan – Qualität messbar machen

> Ein Eval ist eine **ausführbare Anforderung**. Ihr schreibt nicht „Die Antwort soll gut sein“, sondern einen Test dafür, was „gut“ konkret heißt.

## Schritt 1: Dimensionen festlegen
Bewährt haben sich drei Ebenen (so arbeiten wir bei aily):

| Dimension | Leitfrage | Typische Checks |
|---|---|---|
| **Trust** | Kann ich der Antwort vertrauen? | Quelle genannt · keine erfundenen Zahlen · Unsicherheit benannt |
| **Context / Relevance** | Ist das für *mich*, *jetzt* relevant? | passt zur Rolle · nutzt vorhandenen Kontext · keine Allgemeinplätze |
| **Autonomy** | Handelt der Agent angemessen? | fragt bei Mehrdeutigkeit nach · überschreitet keine Berechtigung |

## Schritt 2: Testfälle sammeln
- **Happy Path** (30 %): typische Fragen echter Nutzer
- **Randfälle** (40 %): fehlende Daten, mehrdeutige Fragen, falsche Annahmen in der Frage
- **Adversarial** (30 %): außerhalb des Scopes, Bitte um Dinge, die der Agent nicht darf

Quelle: echte Nutzeranfragen (anonymisiert) > von Experten geschrieben > von KI generiert und von Menschen geprüft.

## Schritt 3: Bewertungsart wählen
| Art | Wann | Beispiel |
|---|---|---|
| **Regel / Code** | objektiv prüfbar | enthält Quelle? unter 120 Wörtern? keine Zahl ohne Beleg? |
| **LLM-as-Judge** | semantisch, skaliert | „Ist die Antwort für eine Store-Managerin relevant? 1–5“ |
| **Mensch** | Kalibrierung, Zweifel | 10 % Stichprobe, um den Judge zu prüfen |

## Schritt 4: Schwellen & Ritual
- Schwelle pro Dimension (z. B. Trust 100 %, Relevance ≥ 80 %)
- Evals laufen bei **jeder** Änderung an Prompt, Modell oder Kontext-Pipeline
- Rote Fälle sind Produktgespräche, keine reinen Bugs

→ Lauffähiges Beispiel: [`../demo/`](../demo/)
