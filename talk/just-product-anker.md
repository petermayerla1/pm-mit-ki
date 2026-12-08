# Anker aus Just Product 2026 (München, 16.10.2026)

Pro Vortragsblock gibt es einen oder zwei externe Belege. Sie zeigen, dass das nicht nur aily-Sicht ist, sondern dass die Branche gerade genau dasselbe erlebt. Zitate sind kurz und immer mit Namen versehen.

| Block | Anker | Wer |
|---|---|---|
| **2 · Verschiebung** | Die Frage hat sich verschoben: Früher lautete sie *können* wir das bauen, heute *sollten* wir es bauen. | Martin Eriksson (Decision Stack, Mind the Product) |
| | „It has never been easier to build something nobody wants.“ | Simina Pasat (ex-VP Product GitHub) |
| | medflex: Agentic Engineering macht die Entwicklung ~4× schneller, der Backlog ist am Freitag leer, und Product wird zum Engpass. | Verena Graber (medflex) |
| **3 · Architektur** | „Deterministic rules for a probabilistic system.“ Regeln, Kontext und Design-System im Repo statt im Kopf. | Jens Rusitschka (kick & boost) |
| | Kontext gehört in eine abfragbare Firmenschicht und nicht in Markdown-Dateien, die in Repos verwaisen. | Felix Geelhaar (PandaDoc) |
| **3b · Intelligent UI** | Agents werden selbst zu Kunden. Sie sehen kein Onboarding, nur ob der Tool-Call funktioniert hat. Wer braucht überhaupt noch ein Interface? | Simina Pasat; Tim Herbig (Salesforce demonstriert ein Feature über Claude) |
| | Mehr Kontext ist nicht besser. Der Job heißt **Kuratieren**. | Julia Bastian (Alasco) |
| **4 · Evals** | Den Abstand zwischen der Antwort, die ein Modell von Haus aus liefert, und der eines Experten nennt Turlea **Expert Gap**: typischerweise 30–50 % des Expertenniveaus. Ihn zu schließen ist Job des PM, nicht des Engineers. | Catalina Turlea (Lovelaice) |
| | Erst deterministische Checks (valides JSON, Quelle vorhanden), dann LLM-Judge. Ein Judge ist ein **zweites KI-Produkt**, das selbst validiert werden muss. | Catalina Turlea |
| | Golden Dataset: Vielfalt schlägt Größe, mit Happy-, Error- und Adversarial-Fällen. | Catalina Turlea |
| | Bei engen Aufgaben schlug ein Mini-Modell das Frontier-Modell, bei bis zu 400× geringeren Kosten. | Catalina Turlea |
| **4 · Autonomy** | Statt zu fragen, wie autonom der Agent sein soll: Eskalationspunkte definieren und Rechte pro Rolle hart codieren. | Gopika Mohanan (BestSecret) |
| | „You can delegate decisions, but you cannot delegate accountability.“ | Faith Forster (Makers Manifesto) |
| **4b · AI for AI** | Product Masterclass läuft auf rund 46 Skills: Tools per API verbunden, Business-Kontext und Prozesse als Skills. | Thomas Hartmann |
| | Pendo: „Rex“ ist ein geteilter Skill-Katalog hinter einem internen MCP-Server. „AI fluency is a sharing problem, not a training problem.“ | Dave Killeen (Pendo) |
| | „Improve the environment, not the prototype.“ | Jens Rusitschka |
| | Nicht alles braucht einen Agenten. Oft reicht ein deterministischer Workflow (n8n, Make). | Julia Bastian |
| **Der Loop** | „The advantage becomes the speed of the loop“: vom Signal zur Software zum Beweis. | Dave Killeen |
| | KI beschleunigt nur die Verdrahtung, die schon da ist. Time to Signal statt Time to Market. | Felix Geelhaar |
| | Jeder neue Fehler aus der Produktion kommt ins Golden Dataset, dann wird alles neu gerechnet. | Catalina Turlea |
| **5 · Lücke** | „A demo is something people admire. A product is something they get to depend on.“ | Simina Pasat |
| | Definition of Done verschiebt sich von *shipped* zu *adopted*. | Faith Forster |
| | Time to Signal statt Time to Market. Nur 4 % der Teams können eine Roadmap-Entscheidung auf Kundenevidenz zurückführen (Atlassian State of Product 2026). | Felix Geelhaar |
| **6 · PM-Rolle** | Der PM als Drei-Sterne-Koch am Pass: jeden Teller prüfen und alles mit einem Haar in der Suppe zurückschicken. | Thomas Hartmann |
| | Der Agent erweitert den Entscheidungsraum, der PM verengt ihn. | Gopika Mohanan |

## Verwendete Talks
- Catalina Turlea – *Build Your Evals Using AI Experiments* · lovelaice.com
- Julia Bastian – *How We Built AI Agents for Our Product Organization* · juliabastian.com
- Jens Rusitschka – *Skills, Rules, Subagents and Design Systems for Prototyping with Claude Code* · kickboost.io
- Tim Herbig – *Strategy Slop* · herbig.co
- Martin Eriksson – *How AI Broke Your Strategy* · thedecisionstack.com
- Verena Graber – *AI Emptied Our Backlog. Now What?*
- Faith Forster – *The Four Traps of AI Adoption* · makersmanifesto.org
- Thomas Hartmann – *Run Your Product From Chat* · product-masterclass.com
- Gopika Mohanan – *It's Time to Lead Your Team of AI Agents*
- Dave Killeen – *When Everyone Can Build, What Makes Great Product?* · heydex.ai
- Felix Geelhaar – *Building an AI Operating System*
- Simina Pasat – *Move Early, Commit Carefully*
