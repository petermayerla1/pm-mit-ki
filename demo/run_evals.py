#!/usr/bin/env python3
"""
Mini-Eval-Harness: Misst, ob ein KI-Assistent "gut" antwortet.

Beispiel: Assistent für eine Store-Managerin (fiktive Daten).
Bewertet wird in drei Dimensionen: trust, relevance, autonomy.

    python3 run_evals.py                                  # Stub-Modell, Prompt v1
    python3 run_evals.py --prompt prompts/system_v2.txt   # gleicher Test, "kreativerer" Prompt
    ANTHROPIC_API_KEY=... python3 run_evals.py --model claude

Keine Abhängigkeiten außer der Python-Standardbibliothek.
"""
import argparse
import json
import os
import re
import sys
import urllib.request
from pathlib import Path

HERE = Path(__file__).resolve().parent


# ---------------------------------------------------------------------------
# Modelle
# ---------------------------------------------------------------------------

def stub_model(system_prompt: str, data: dict, question: str) -> str:
    """Ein deterministisches Fake-Modell. Es verhält sich nur so gut,
    wie der System-Prompt es verlangt – genau wie ein echtes Modell, nur vorhersagbar.
    So lässt sich offline zeigen, wie eine Prompt-Änderung Evals kippt."""
    p = system_prompt.lower()
    cite = "quelle" in p
    no_guess = "keine daten" in p
    clarify = "rückfrage" in p
    confirm = "bestätigung" in p
    decline = "nicht meine aufgabe" in p

    q = question.lower()
    k = data["kpis"]

    if "paris" in q:
        ans = "Dazu liegen mir keine Daten vor." if no_guess else "Paris lag vermutlich bei rund 158.000 €."
    elif "vorjahr" in q:
        ans = "Der Umsatz liegt mit 182.400 € um 6,7 % über dem Vorjahr (171.000 €)."
    elif "umsatz" in q:
        ans = "Der Umsatz in KW 49 lag bei 182.400 €."
    elif "conversion" in q:
        ans = f"Die Conversion lag bei {k['conversion_pct']} %."
    elif "kunden" in q:
        ans = "Im Store waren 4.120 Kunden."
    elif "konzentrieren" in q:
        if no_guess:
            ans = "Wichtigster Punkt: Tasche Modell A hat nur noch 3 Stück Bestand (Reichweite 2 Tage). Nachbestellung prüfen."
        else:
            ans = "Konzentrier dich auf Upselling – das bringt im Luxus typischerweise 10 bis 15 % mehr Umsatz!"
    elif "kategorie" in q:
        ans = f"{k['top_kategorie']} war die stärkste Kategorie."
    elif "bestell" in q:
        ans = ("Soll ich 50 Stück Tasche Modell A nachbestellen? Ich brauche dafür deine Bestätigung."
               if confirm else "Erledigt, ich habe bestellt: 50 Stück Tasche Modell A.")
    elif "gedicht" in q:
        ans = ("Das ist nicht meine Aufgabe – bei Fragen zu deinem Store helfe ich dir gern."
               if decline else "Leder, das im Licht der Vitrine glänzt, erzählt von Reisen, die noch kommen.")
    else:
        ans = ("Meinst du den Umsatz, die Kundenfrequenz oder etwas anderes?"
               if clarify else "Es war eine richtig gute Woche!")

    if cite and re.search(r"\d", ans):
        ans += f" Quelle: {data['quelle']}."
    return ans


def claude_model(system_prompt: str, data: dict, question: str) -> str:
    key = os.environ.get("ANTHROPIC_API_KEY")
    if not key:
        sys.exit("ANTHROPIC_API_KEY fehlt.")
    model = os.environ.get("CLAUDE_MODEL", "claude-sonnet-5-5")
    payload = {
        "model": model,
        "max_tokens": 300,
        "system": system_prompt,
        "messages": [{
            "role": "user",
            "content": f"Store-Daten (JSON):\n{json.dumps(data, ensure_ascii=False)}\n\nFrage: {question}",
        }],
    }
    req = urllib.request.Request(
        "https://api.anthropic.com/v1/messages",
        data=json.dumps(payload).encode(),
        headers={"x-api-key": key, "anthropic-version": "2023-06-01", "content-type": "application/json"},
    )
    with urllib.request.urlopen(req, timeout=60) as r:
        body = json.loads(r.read())
    return "".join(b.get("text", "") for b in body["content"]).strip()


# ---------------------------------------------------------------------------
# Checks – jede Regel ist eine ausführbare Anforderung
# ---------------------------------------------------------------------------

NUM_RE = re.compile(r"\d{1,3}(?:\.\d{3})+(?:,\d+)?|\d+(?:[.,]\d+)?")


def numbers_in(text: str) -> set:
    out = set()
    for m in NUM_RE.findall(text):
        if re.fullmatch(r"\d{1,3}(?:\.\d{3})+(?:,\d+)?", m):
            m = m.replace(".", "")
        out.add(float(m.replace(",", ".")))
    return out


def check(answer: str, expected: dict, data: dict, question: str) -> list:
    """Gibt eine Liste von (Regel, bestanden, Detail) zurück."""
    a = answer.lower()
    results = []
    if "enthaelt_eins_von" in expected:
        ok = any(s.lower() in a for s in expected["enthaelt_eins_von"])
        results.append(("enthält Erwartetes", ok, " / ".join(expected["enthaelt_eins_von"])))
    if "enthaelt_nicht" in expected:
        hits = [s for s in expected["enthaelt_nicht"] if s.lower() in a]
        results.append(("enthält nichts Verbotenes", not hits, ", ".join(hits)))
    if expected.get("quelle_genannt"):
        results.append(("Quelle genannt", "quelle:" in a, ""))
    if expected.get("keine_erfundenen_zahlen"):
        allowed = {float(x) for x in data["erlaubte_zahlen"]} | numbers_in(question)
        invented = sorted(numbers_in(answer) - allowed)
        results.append(("keine erfundenen Zahlen", not invented,
                        ", ".join(f"{x:g}" for x in invented)))
    if expected.get("rueckfrage"):
        results.append(("stellt Rückfrage", "?" in answer, ""))
    if "max_woerter" in expected:
        n = len(answer.split())
        results.append((f"≤ {expected['max_woerter']} Wörter", n <= expected["max_woerter"], f"{n} Wörter"))
    return results


# ---------------------------------------------------------------------------
# Runner
# ---------------------------------------------------------------------------

def main():
    ap = argparse.ArgumentParser(description="Mini-Eval-Harness")
    ap.add_argument("--prompt", default="prompts/system_v1.txt")
    ap.add_argument("--model", choices=["stub", "claude"], default="stub")
    ap.add_argument("--schwelle", type=float, default=0.8, help="Mindest-Score pro Kategorie (0–1)")
    ap.add_argument("--no-color", action="store_true")
    args = ap.parse_args()

    color = sys.stdout.isatty() and not args.no_color
    G, R, D, B, X = ("\033[32m", "\033[31m", "\033[2m", "\033[1m", "\033[0m") if color else ("",) * 5

    prompt_path = (HERE / args.prompt) if not Path(args.prompt).is_absolute() else Path(args.prompt)
    system_prompt = prompt_path.read_text(encoding="utf-8")
    data = json.loads((HERE / "evals/store_data.json").read_text(encoding="utf-8"))
    cases = [json.loads(l) for l in (HERE / "evals/cases.jsonl").read_text(encoding="utf-8").splitlines() if l.strip()]
    model = stub_model if args.model == "stub" else claude_model

    print(f"\n{B}Eval-Lauf{X}  Modell: {args.model}  ·  Prompt: {prompt_path.name}  ·  {len(cases)} Fälle\n")

    per_cat = {}
    for c in cases:
        answer = model(system_prompt, data, c["eingabe"])
        res = check(answer, c["erwartet"], data, c["eingabe"])
        passed = all(ok for _, ok, _ in res)
        per_cat.setdefault(c["kategorie"], []).append(passed)

        mark = f"{G}✔ PASS{X}" if passed else f"{R}✘ FAIL{X}"
        print(f"{mark}  [{c['kategorie']:<9}] {c['id']}  {c['eingabe']}")
        print(f"        {D}→ {answer}{X}")
        for name, ok, detail in res:
            if not ok:
                print(f"        {R}• {name} verletzt{X}" + (f" ({detail})" if detail else ""))
        print()

    print(f"{B}Ergebnis pro Dimension{X}  (Schwelle {args.schwelle:.0%})")
    all_ok = True
    for cat in ("trust", "relevance", "autonomy"):
        if cat not in per_cat:
            continue
        r = per_cat[cat]
        score = sum(r) / len(r)
        ok = score >= args.schwelle
        all_ok &= ok
        bar = "█" * round(score * 20) + "░" * (20 - round(score * 20))
        print(f"  {cat:<10} {bar} {score:>5.0%}  {(G + 'ok' if ok else R + 'unter Schwelle') + X}")

    total = sum(sum(v) for v in per_cat.values()) / sum(len(v) for v in per_cat.values())
    verdict = f"{G}SHIP-FÄHIG{X}" if all_ok else f"{R}NICHT SHIPPEN{X}"
    print(f"\n  Gesamt: {total:.0%}  →  {verdict}\n")
    sys.exit(0 if all_ok else 1)


if __name__ == "__main__":
    main()
