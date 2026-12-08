# Product Management mit KI – vom Prototypen bis zur fertigen Software

**Peter Mayer · Product @ aily labs**

> Wie verändert KI den Weg von der Produktidee zur nutzbaren Software?
> Und wie wird aus einem schnellen Experiment ein Produkt mit echtem Mehrwert?

Dieses Repo begleitet den Vortrag. Es gibt keine Folien.

👉 **Live-Demo „Vom Chat zum Intelligent UI“:** https://petermayerla1.github.io/pm-mit-ki/demo/intelligent-ui/
 Hier liegt alles, was ihr braucht, um die Methode selbst anzuwenden.

---

## Fünf Fragen aus der Praxis

Hier steht keine Theorie, sondern das, was wir beim Bau eines KI-Agenten für Enterprise-Kunden gelernt haben.

| Frage | Was wir erlebt haben | Was wir daraus schließen |
|---|---|---|
| **1. Wo macht KI uns wirklich schneller?** | Der PM baut den Prototyp heute selbst, ohne Umweg über ein Konzeptpapier. | Der Gewinn liegt nicht nur im Code, sondern in der Kommunikation. Ein Prototyp überzeugt schneller als jedes Konzept. |
| **2. Warum hat unser erster Ansatz nicht gereicht?** | Das Feedback war immer „zu detailliert, muss auf den Punkt kommen“. Wir haben gekürzt, Detailstufen gebaut und auf Tempo optimiert. Das eigentliche Problem war die Informationsarchitektur. | Nutzerfeedback beschreibt Symptome, nicht die Ursache. Die Lösung war Kontext: das Richtige zur richtigen Zeit für die richtige Person. |
| **3. Woran merken wir, ob es gut ist?** | Sicher wissen wir es nie. Erst die Nutzung zeigt es, und selbst die hängt davon ab, woran die Nutzer beim Kunden gemessen werden. | Evals sagen, ob eine Antwort *stimmt*. Ob sie *Wert* hat, entscheidet die Nutzung. Und jedes neue Eval drückt den Score erst einmal nach unten. Das ist gewollt. |
| **4. Wann sagen wir Nein?** | Jeder Kunde will eine andere Navigation. | Ein Navigationswunsch heißt meist „Ich finde nicht, was ich brauche“. Statt zehn Navigationen zu bauen, machen wir den Kontext so gut, dass Suchen überflüssig wird. |
| **Und statt Sonderlösungen? Instant Execution** | Wir schicken Kunden keine Rollout-Roadmaps mehr. Das Produkt muss sofort einsetzbar sein. Kunden definieren ihre Insights selbst, und das System merkt sich Präferenzen explizit (der Nutzer sagt es) und implizit (es lernt aus dem Verhalten). | Die Antwort auf zehn Kundenwünsche ist nicht zehn Projekte, sondern ein Produkt, das sich jeder Kunde sofort selbst passend macht, mit Agents, die Onboarding und Personalisierung übernehmen. Die eigentliche Herausforderung ist dabei nicht die Technik, sondern dass das eigene Team das Mindset übernimmt und sich konsequent danach ausrichtet. |
| **5. Wo bringt KI für uns selbst wirklich etwas?** | Unser Loop: Nutzerfeedback → automatisch in die Evals → regelmäßiger Lauf → ein Judge prüft „gelöst?“ → ein Autofix-Agent versucht einen PR → sonst Ticket, das nachgehalten wird. | Wer nur den eigenen Workflow mit einem Agenten beschleunigt, wird selbst schneller, nimmt dem Team aber keine Arbeit ab. Der echte Vorteil kommt erst mit dem **geschlossenen Loop**. |

## Der große Punkt: E2E Ownership, oder wo der AI-ROI wirklich herkommt

**Der ROI von KI kommt erst, wenn die Schichten dazwischen wegfallen**, also Übergaben, Abstimmungsrunden und Übersetzungsschleifen.

Bei uns heißt das **E2E Ownership**: Eine Person verantwortet ein Thema von Ende zu Ende, von der Idee über den Code bis zum Betrieb. Eine Kette aus Rollen, die sich gegenseitig Tickets reichen, gibt es dann nicht mehr. KI macht das erst möglich, denn eine Person kann heute Prototyp, Code, Evals und Fix selbst stemmen.

**Wie man das organisiert:** mit **Forward Deployed Engineers** in **Pods nach Industrie**. Die Branchenexperten sind schon im Sales dabei, bauen die Produktionsmodelle und integrieren neue Use Cases direkt in eine gemeinsame **Capability Map**. So wird aus jedem Kunden-Use-Case ein wiederverwendbarer Baustein für alle, statt einer Sonderlösung.

```
  ┌──────────────┐  ┌──────────────┐  ┌──────────────┐
  │  Pod Pharma  │  │  Pod Luxus   │  │  Pod …       │   Forward Deployed Engineers + Branchenexperten:
  │  FDEs +      │  │  FDEs +      │  │              │   Kunde, Sales, Produktionsmodelle, neue Use Cases
  │  Experten    │  │  Experten    │  │              │
  └──────┬───────┘  └──────┬───────┘  └──────┬───────┘
         └────────── Capability Map ──────────┘         neue Use Cases werden Bausteine für alle
  ┌──────────────────────────────────────────────────┐
  │  PLATTFORM-TEAMS                                 │   Latenz · State-of-the-Art-Modelle ·
  │                                                  │   Infrastruktur · Security
  └──────────────────────────────────────────────────┘
```

Die Pods verantworten den Kunden und den Wert. Die Plattform sorgt dafür, dass alles schnell, sicher und auf dem neuesten Stand läuft.

| | Viele machen | Der echte Effekt |
|---|---|---|
| Prototyp | KI hilft beim Konzept, danach geht es wie bisher durch Design und Entwicklung | Der PM baut selbst, die Übersetzungsschleife fällt weg (Frage 1) |
| Qualität | Jeder bekommt einen Agenten für die eigenen Tasks | Feedback → Eval → Fix → Ticket läuft als geschlossener Loop, die Abstimmungskette fällt weg (Frage 5) |
| Ergebnis | Einzelne Schritte werden schneller, der Gesamtprozess bleibt gleich langsam | Der Prozess selbst wird kürzer |

Wer KI nur in die bestehende Kette steckt, wird an einzelnen Stellen schneller. Die eingesparte Zeit frisst dann die Abstimmung. Schon auf der Just Product 2026 kam dazu eine Zahl aus einer Atlassian-Umfrage: 80 % der Teams shippen mit KI schneller, aber Kunden sehen keinen Mehrwert.

**Schlussfolgerung:** KI macht das Bauen schnell. Den Wert macht sie nicht automatisch. Der entsteht durch Kontext, durch Nutzung und erst dann, wenn ihr euch traut, die Schichten dazwischen abzuschaffen.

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
| [`talk/`](talk/) | Belege und Weiterlesen: die Talks von Just Product 2026, auf die sich der Vortrag bezieht |
| [`framework/`](framework/) | Templates: Inception, Prototyp→Produkt-Checkliste, Eval-Plan |
| [`prompts/`](prompts/) | Prompt-Bibliothek für jede Phase, zum Kopieren und Anpassen |
| [`demo/`](demo/) | **Intelligent UI** (HTML, im Browser öffnen): Chat vs. kontextabhängiges UI. **Evals** (Python): messen, ob ein KI-Feature gut ist |
| [`uebung/`](uebung/) | Hands-on: in 90 Minuten von der Idee zum evaluierten Prototyp |

## Schnellstart Demo

**Intelligent-UI-Demo direkt im Browser:** https://petermayerla1.github.io/pm-mit-ki/demo/intelligent-ui/  
(oder lokal `demo/intelligent-ui/index.html` öffnen)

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
5. **Baut eine Plattform, die Product ermöglicht.** Neue Features entstehen im Idealfall aus Bausteinen, die schon da sind. Wo das nicht reicht, passt ihr das Feature an. Neue Bausteine gibt es nur nach gemeinsamer Abstimmung mit Engineering und Plattform. Bauen ist billig geworden, Betreiben nicht. Sonst habt ihr zehn Prototypen statt eines Produkts.
6. **Baut Werkzeuge, nicht nur Features, und schließt damit den Loop.** Ein Agent für den eigenen Workflow ist nett. Echte Arbeit nimmt erst die Kette ab, die Nutzerfeedback automatisch zu Evals, Fixes und Tickets macht (AI for AI).
7. **E2E Ownership: Schafft Schichten ab, statt sie zu beschleunigen.** Der AI-ROI kommt erst, wenn eine Person ein Thema von der Idee bis zum Code verantwortet und Übergaben wegfallen, nicht wenn jede Station ein bisschen schneller wird.
8. **Instant Execution statt Rollout-Roadmap.** Das Produkt muss am ersten Tag Wert liefern. Kunden konfigurieren selbst, das System lernt über explizite und implizite Memories mit.
9. **Hört auf Symptome, löst Ursachen.** „Zu lang“ oder „andere Navigation“ heißt fast immer: nicht das Richtige zur richtigen Zeit.

## Weiterlesen

Die Talks von **Just Product 2026** (München, Oktober 2026), auf die sich der Vortrag bezieht, mit Kernaussage und Links: [`talk/just-product-anker.md`](talk/just-product-anker.md). Zum Einstieg in Evals besonders empfehlenswert: Catalina Turlea (lovelaice.com), Jens Rusitschka (kickboost.io) und das Makers Manifesto (makersmanifesto.org).

---

*Hinweis: Beispiele aus der Praxis sind anonymisiert. Kundennamen und interne Details sind bewusst weggelassen.*
