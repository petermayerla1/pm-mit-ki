#!/usr/bin/env python3
"""
Früher vs. heute: Warum klassische Tests bei KI-Features nicht reichen.

Dieselbe Frage wird 5-mal gestellt. Das Modell antwortet jedes Mal etwas anders,
inhaltlich aber korrekt (so wie echte LLMs).

  FRÜHER: klassischer Test mit exakter Erwartung (assertEqual)
  HEUTE:  Eval prüft Eigenschaften (richtige Zahl? Quelle? nichts erfunden?)

    python3 frueher_vs_heute.py
"""
import json
import sys
from pathlib import Path

from run_evals import check

HERE = Path(__file__).resolve().parent
DATA = json.loads((HERE / "evals/store_data.json").read_text(encoding="utf-8"))
FRAGE = "Wie war der Umsatz letzte Woche?"

# Fünf Läufe desselben Modells. Vier sind korrekt formuliert, einer halluziniert.
ANTWORTEN = [
    "Der Umsatz in KW 49 lag bei 182.400 €. Quelle: Kassensystem & Warenwirtschaft, KW 49.",
    "In KW 49 hast du 182.400 € Umsatz gemacht. Quelle: Kassensystem & Warenwirtschaft, KW 49.",
    "182.400 € – das war der Umsatz letzte Woche (KW 49). Quelle: Kassensystem & Warenwirtschaft, KW 49.",
    "Letzte Woche: 182.400 € Umsatz, das sind 6,7 % mehr als im Vorjahr. Quelle: Kassensystem & Warenwirtschaft, KW 49.",
    "Der Umsatz lag bei 187.400 € und damit über Plan. Quelle: Kassensystem & Warenwirtschaft, KW 49.",
]

ERWARTET_FRUEHER = "Der Umsatz in KW 49 lag bei 182.400 €. Quelle: Kassensystem & Warenwirtschaft, KW 49."
ERWARTET_HEUTE = {"enthaelt_eins_von": ["182.400"], "quelle_genannt": True, "keine_erfundenen_zahlen": True}


def main():
    color = sys.stdout.isatty()
    G, R, D, B, X = ("\033[32m", "\033[31m", "\033[2m", "\033[1m", "\033[0m") if color else ("",) * 5

    print(f"\n{B}Frage:{X} {FRAGE}   ·   5 Läufe desselben Modells\n")
    print(f"{'Lauf':<5} {'FRÜHER (exakter Test)':<24} {'HEUTE (Eval)':<14} Antwort")
    print("─" * 110)
    f_ok = h_ok = 0
    for i, a in enumerate(ANTWORTEN, 1):
        frueher = a == ERWARTET_FRUEHER
        res = check(a, ERWARTET_HEUTE, DATA, FRAGE)
        heute = all(ok for _, ok, _ in res)
        f_ok += frueher
        h_ok += heute
        f = f"{G}✔ grün{X}" if frueher else f"{R}✘ rot{X}"
        h = f"{G}✔ grün{X}" if heute else f"{R}✘ rot{X}"
        pad_f = 24 + (len(f) - len(f"{'✔ grün' if frueher else '✘ rot'}"))
        pad_h = 14 + (len(h) - len(f"{'✔ grün' if heute else '✘ rot'}"))
        print(f"{i:<5} {f:<{pad_f}} {h:<{pad_h}} {D}{a}{X}")
        if not heute:
            for name, ok, detail in res:
                if not ok:
                    print(f"{'':<44}{R}↳ {name} verletzt ({detail}){X}")

    print("─" * 110)
    print(f"\n{B}Früher:{X} {f_ok}/5 grün. Drei korrekte Antworten fallen durch, nur weil sie anders formuliert sind.")
    print(f"        Die falsche fällt auch durch, aber aus demselben Grund. Der Test kann 'anders' nicht von 'falsch' unterscheiden.")
    print(f"{B}Heute:{X}  {h_ok}/5 grün. Alle korrekten Varianten bestehen, die erfundene Zahl (187.400) wird gefangen.\n")


if __name__ == "__main__":
    main()
