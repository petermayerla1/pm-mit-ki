# Vortrag – Leitfaden mit Sprechertext

**Länge:** ca. 45 Min. + 15 Min. Diskussion · **Zielgruppe:** Master-Studierende
**Format:** keine Folien. Gezeigt werden dieses Repo, die echte Architektur und eine **Live-Demo, wie wir bei aily ein Feature bauen**.

| # | Block | Min. |
|---|---|---|
| 0 | Einstieg: Frage ans Publikum | 3 |
| 1 | Wer spricht, was ist aily | 2 |
| 2 | Die Verschiebung: Bauen ist billig, Urteilen nicht | 3 |
| 3 | **Architektur: Wie ein KI-Produkt gebaut ist** | 7 |
| 3b | **Vom Chat zum Intelligent UI** | 5 |
| 4 | **Live: Wie wir ein Feature bauen** (inkl. Evals früher vs. heute) | 15 |
| 4b | **AI for AI: Agents, die beim Bauen helfen** | 5 |
| 5 | Die Lücke: Prototyp ≠ Produkt + neue Rolle des PM | 3 |
| 7 | Takeaways | 2 |
| 8 | Diskussion | 15 |

> `[PRÜFEN]` = vor dem Vortrag klären, ob es öffentlich gezeigt werden darf. Vor dem Push ins öffentliche Repo entfernen.

---

## 0 · Einstieg (3 Min.)

> „Wer von euch hat in den letzten drei Monaten mit KI etwas gebaut, das funktioniert hat?“ *(Hände)*
> „Und wer hat es danach jemand anderem gegeben, der es jede Woche benutzt?“ *(deutlich weniger)*

Genau um die Lücke zwischen diesen beiden Fragen geht es heute. Ich zeige euch zuerst, wie unser Produkt gebaut ist. Danach bauen wir live ein Feature, und zwar so, wie wir es im Alltag tun.

## 1 · Wer spricht (2 Min.)

Product bei **aily labs**: KI für Entscheider in großen Unternehmen, u. a. Pharma und Luxus. Ich verantworte den **Super Agent Core**, also den Kern, der für viele Kunden funktioniert und trotzdem pro Kunde passt.

## 2 · Die Verschiebung (4 Min.)

| Früher | Heute |
|---|---|
| Prototyp = Wochen | Prototyp = Stunden |
| *Können wir das bauen?* | *Sollten wir das bauen, und woran merken wir, dass es funktioniert?* |
| Spezifikation = Tickets | Spezifikation = **Kontext für einen Agenten** |
| Qualität = keine Bugs | Qualität = **nützliche, vertrauenswürdige Antworten** |

> **Anker:** Auf der Just Product 2026 in München war das der rote Faden des Tages. Simina Pasat, ehemals VP Product bei GitHub: *„It has never been easier to build something nobody wants.“* Bei medflex war der Backlog nach Einführung von Agentic Engineering am Freitag leer. Seitdem ist Product der Engpass. (Verena Graber)

Knapp sind jetzt drei Dinge: **Urteilsvermögen, Kontext, Messbarkeit.** Diese drei Begriffe tauchen gleich in der Architektur und in der Demo wieder auf.

---

## 3 · Architektur (10 Min.)

**Ziel:** Die Studierenden verstehen, dass ein KI-Produkt viel mehr ist als ein Modell mit Prompt. Das Modell ist eine der kleineren Komponenten.

**Zeigen:** das echte Architekturbild `[PRÜFEN]`. Als Fallback eignet sich die vereinfachte Version unten.

```
   Nutzer (Rolle, Situation, Historie)
              │
   ┌──────────▼──────────────────────────────────────┐
   │  KONTEXT-SCHICHT   Wer fragt? Was weiß ich?     │  ← größter Hebel
   │  Daten · Berechtigungen · Gedächtnis            │
   ├─────────────────────────────────────────────────┤
   │  SUPER AGENT CORE  für alle Kunden gleich       │
   │  Trust · Context/Relevance · Autonomy           │  ← hart evaluiert
   ├────────────────────────┬────────────────────────┤
   │  Branchen-Core Luxus   │  Branchen-Core Pharma  │
   ├────────────────────────┴────────────────────────┤
   │  Kunden-Konfiguration (kein Fork!)              │
   └─────────────────────────────────────────────────┘
        Modelle (austauschbar)      Evals (laufen bei jeder Änderung)
```

**Fünf Punkte, die du an der Architektur festmachst:**
1. **Das Modell ist austauschbar.** Der Wert steckt in Kontext, Core und Evals. Frage ans Publikum: *„Was passiert bei uns, wenn morgen ein besseres Modell rauskommt?“* Antwort: Die Evals laufen, und an den Zahlen sehen wir, ob es besser ist.
2. **Kontext schlägt Modell.** Die meisten schlechten Antworten liegen nicht am Modell. Das System wusste schlicht nicht genug über Nutzer und Situation.
3. **Die drei Swim Lanes sind Architektur, keine Folienbegriffe.** System Trust (Quellen, Belege), Context/Relevance (passt es zu mir, jetzt?), Autonomy (was darf der Agent allein?).
4. **Core schützen.** Jeder Kundenwunsch wird geprüft: Core, Branchen-Core oder Konfiguration. Wenn nichts davon passt, wird er nicht gebaut.
5. **Prompts und Evals sind Code.** Sie sind versioniert, reviewt und getestet wie alles andere.

> **Anker:** Jens Rusitschka bringt es auf eine Formel: *„deterministic rules for a probabilistic system“*. Genau das leisten Core, Swim Lanes und Evals.

**Überleitung:** *„Diese Architektur ist nicht vom Himmel gefallen. Angefangen haben wir wie alle: mit einem Chatfenster.“*

---

## 3b · Vom Chat zum Intelligent UI (6 Min.)

**Kernaussage:** *Am Anfang war nur die Antwort nicht-deterministisch, das UI war immer dasselbe. Heute wird auch das UI aus dem Kontext gerendert.*

### Stufe 1: ChatGPT-Style

```
  Frage (Text) ──▶ LLM ──▶ Antwort (Text) ──▶ immer dasselbe Chatfenster
```

- Die Antwort ist jedes Mal anders, aber das UI ist **immer gleich**: eine Textwand.
- **Der Nutzer muss wissen, was er fragen soll.** Gerade Entscheider wissen das oft nicht.
- Eine Zahl, ein Vergleich, eine Warnung, eine Aktion: Alles kommt als Fließtext. Ob ein Chart, eine Tabelle oder ein Button besser wäre, spielt keine Rolle.
- Vertrauen ist schwer: Quellen stecken irgendwo im Text, und zwei Antworten lassen sich kaum vergleichen.

### Stufe 2: Kontextplattform + Content-Delivery + dynamisches UI

```
  ┌────────────────────┐     ┌─────────────────────────┐     ┌──────────────────────┐
  │ KONTEXTPLATTFORM   │────▶│ CONTENT-DELIVERY        │────▶│ INTELLIGENT UI       │
  │ Wer? Rolle,        │     │ liefert Inhaltsbausteine│     │ rendert dynamisch    │
  │ Situation, Daten,  │     │ Insight · KPI · Vergleich│    │ die passende Form:   │
  │ Historie, Rechte   │     │ Warnung · Aktion        │     │ Karte, Chart, Tabelle│
  │                    │     │ jeweils mit Quelle      │     │ Button + Bestätigung │
  └────────────────────┘     └─────────────────────────┘     └──────────────────────┘
```

- **Kontextplattform:** Das System weiß, *wer* fragt und *in welcher Situation*, und kann proaktiv liefern, bevor jemand fragt.
- **Content-Delivery-Plattform:** Ausgeliefert werden strukturierte Bausteine statt Text, jeder mit Typ, Inhalt und Quelle.
- **Dynamisches UI:** Die Form folgt dem Inhalt und dem Nutzer. Eine kritische Warnung erscheint als Karte oben, ein Trend als Chart, eine Bestellung als Button mit Bestätigung.

### Früher vs. heute: UI-Design

| | Früher | Heute |
|---|---|---|
| Wer entscheidet die Form? | Designer, pro Screen, zur Designzeit | Das System, pro Moment, zur Laufzeit, innerhalb fester Regeln |
| Was wird designt? | Screens | **Bausteine + Regeln**, wann welcher Baustein passt |
| Was ist deterministisch? | alles | Bausteine und Regeln, die Auswahl dagegen nicht |
| Was wird getestet? | Klickpfade | auch: *Hat das System die richtige Form gewählt?* |

**Verbindung zu den Swim Lanes:**
- **Trust:** Jeder Baustein trägt seine Quelle, sie steckt nicht irgendwo im Text.
- **Context:** Die Kontextplattform entscheidet, was relevant ist.
- **Autonomy:** Aktions-Bausteine haben immer einen Bestätigungsschritt eingebaut.

**Sprechertext:**
Für PMs ist das ein echter Rollenwechsel. Ich spezifiziere keine Screens mehr. Ich spezifiziere Bausteine und die Regeln, wann welcher passt. Und ich brauche Evals nicht nur für den Inhalt, sondern auch für die Form.

> **Anker:** Julia Bastian (Alasco): *„More context is not always better. Your job is curation.“* Die Kontextplattform ist genau dieser Kuratierungsschritt. Simina Pasat geht noch weiter: Agents werden selbst zu Kunden und sehen gar kein UI mehr.

`[PRÜFEN]` Screenshots oder Live-Ansicht Stufe 1 vs. Stufe 2, falls zeigbar.

**Überleitung:** *„So viel zur Theorie. Jetzt bauen wir live ein Feature.“*

---

## 4 · Live: Wie wir ein Feature bauen (17 Min.)

**Ziel:** Die Studierenden sehen den echten Ablauf mit allen Rauheiten. Es geht nicht um eine polierte Demo.

### Ablauf

| Min. | Schritt | Was du zeigst | Was du sagst |
|---|---|---|---|
| 0–3 | **1 · Problem & Inception** | Die (vorbereitete) Inception: Persona, Situation, Hypothese, Erfolgskriterien | „Das hier ist der eigentliche Job des PM. Alles danach kann ein Agent beschleunigen, das hier nicht.“ |
| 3–4 | **2 · Core-Check** | Kurz an der Architektur einordnen: Wo lebt das Feature? | „Bevor eine Zeile Code entsteht: Ist das Core, Branche oder Kunde?“ |
| 4–10 | **3 · Agent baut** | Inception an den Coding-Agent geben, er arbeitet live | Während er arbeitet: erklären, was er tut. Hinweisen, wo er nachfragt und wo er etwas annimmt. |
| 10–14 | **4 · Erproben: früher vs. heute** | Zuerst `python3 demo/frueher_vs_heute.py` (1 Min.), dann die Evals des Features, dann eine Regel im Prompt brechen und zeigen, wie es rot wird | „Früher hätten wir einen Test geschrieben: Erwartet ist genau dieser Satz. Seht ihr: Drei richtige Antworten fallen durch, und der Test merkt nicht, welche falsch ist. Heute prüfen wir Eigenschaften. Ein Eval ist eine ausführbare Anforderung.“ |
| 14–17 | **5 · Was fehlt bis zum Produkt?** | Checkliste `framework/prototyp-zu-produkt-checkliste.md` live durchgehen | „Wir sind seit 15 Minuten dran und haben etwas, das läuft. Bis zum Produkt fehlen noch …“ |

### Hintergrund zu Schritt 4: Qualitätssicherung früher vs. heute

| | Früher (deterministische Software) | Heute (KI-Features) |
|---|---|---|
| Erwartung | exakter Wert: `assertEqual` | **Eigenschaften:** richtige Zahl, Quelle, nichts erfunden, passende Form |
| Ergebnis | einmal grün = grün | **Score** über viele Fälle und mehrere Läufe |
| Wer prüft? | Test-Code + manuelle QA vor dem Release | Regeln + LLM-as-Judge + Mensch zur Kalibrierung |
| Wann? | vor dem Release | bei **jeder** Änderung an Prompt, Modell, Kontext oder UI-Regeln, plus Monitoring live |
| Wer schreibt es? | Entwickler / QA | **PM definiert, was „gut“ heißt**, das Team macht es ausführbar |
| Rolle | Absicherung | **Spezifikation**: Das Eval *ist* die Anforderung |

> **Anker:** Catalina Turlea (Lovelaice, über 2.000 KI-Experimente mit mehr als 100 Produktteams) nennt den Abstand zwischen der Antwort eines Modells von Haus aus und der eines Experten den **Expert Gap**. Out of the box liegen Modelle bei 30–50 % des Expertenniveaus. Ihn zu schließen ist Job des PM. Ihre Reihenfolge: **erst deterministische Checks, dann LLM-Judge.** Ein Judge ist ein *zweites KI-Produkt*, das selbst validiert werden muss. Genau so ist auch die Demo hier aufgebaut.

### Demo-Regeln (Vorbereitung heute Abend)
- **Feature vorher einmal komplett durchspielen.** Den Startzustand als Branch sichern, z. B. `talk-demo-start`, und den Endzustand als `talk-demo-ende`.
- **Backup:** den Durchlauf heute als Bildschirmaufnahme speichern. Wenn WLAN oder Agent hängen, das Video zeigen und weiterreden.
- **Keine Kundendaten am Bildschirm:** Mock-Daten, keine echten Namen und keine internen URLs. Tabs und Benachrichtigungen schließen. `[PRÜFEN]`
- **Lesbarkeit:** Terminal und Editor auf mindestens 20 pt, helles Theme für den Beamer.
- **Agent-Laufzeit begrenzen:** Das Feature so klein schneiden, dass der Agent in höchstens 5 Minuten durch ist. Wenn er länger braucht, zum Endzustands-Branch wechseln: „So sieht's nach 20 Minuten aus.“
- **Fallback für Schritt 4:** `demo/run_evals.py` aus diesem Repo funktioniert immer und offline.

---

## 4b · AI for AI: Agents, die beim Bauen helfen (5 Min.)

**Kernaussage:** *Den größten Hebel bringt nicht das nächste Feature, sondern das Werkzeug, mit dem wir alle Features schneller und besser bauen.*

**Einstieg direkt aus der Demo:**
> „Ist euch aufgefallen, wie viele KI-Systeme gerade beteiligt waren? Einer hat gebaut, einer hat bewertet, und die Testfälle hat zum Teil auch einer vorgeschlagen. Wir bauen nicht nur KI für Kunden. Wir bauen genauso viel KI für uns selbst.“

### Ein Agent pro Phase

| Phase | Werkzeug / Agent | Was er abnimmt | Was beim Menschen bleibt |
|---|---|---|---|
| Verstehen | Research-Agent | Interviews, Tickets, Nutzungsdaten clustern | Entscheiden, welches Problem zählt |
| Prototyp | **Prototyp-Agent** | Aus einer Inception in Stunden einen klickbaren Prototyp bauen | Die Inception schreiben |
| Erproben | Eval-Generator + LLM-as-Judge | Testfälle vorschlagen, Antworten in Masse bewerten | Festlegen, was „gut“ heißt; den Judge kalibrieren |
| Umsetzen | Coding- und Review-Agents | Code, Tests, Doku, Migrationen | Architektur, Core-Entscheidungen |
| Betrieb | Monitoring-Agent | Auffällige Antworten im Live-Betrieb finden | Priorisieren, was daraus folgt |

`[MATERIAL: welche dieser Werkzeuge wir bei aily wirklich im Einsatz haben, gern mit einem kurzen Blick hinein]` `[PRÜFEN]`

### Was sich dadurch ändert
- **Die Schnittstellen zwischen Agents sind Dokumente.** Eine Inception ist der Input für den Prototyp-Agenten, Evals sind der Input für den Judge. Je präziser diese Artefakte sind, desto besser arbeitet die ganze Kette. Der PM schreibt damit die Schnittstellen.
- **Werkzeuge skalieren, Features nicht.** Ein besserer Prototyp-Agent beschleunigt jedes künftige Feature. Diese Investition ist deshalb oft wertvoller als das nächste Feature.
- **Wer prüft den Prüfer?** Ein LLM-as-Judge kann sich irren. Darum braucht es regelmäßig eine menschliche Stichprobe, um den Judge zu kalibrieren. Sonst bestätigt eine KI die nächste.
- **Der Mensch rückt an die Ränder der Kette:** Am Anfang steht die Frage, was das richtige Problem ist. Am Ende steht die Frage, ob das gut genug ist. Dazwischen arbeiten immer mehr Agents.

> **Anker:** Andere machen dasselbe. Product Masterclass läuft auf rund 46 Skills (Thomas Hartmann). Pendo teilt Skills über einen internen Katalog hinter einem MCP-Server, denn *„AI fluency is a sharing problem, not a training problem“* (Dave Killeen). Ein wichtiges Gegengewicht kommt von Julia Bastian: Viele überbauen Agents, oft reicht ein deterministischer Workflow.

**Meta-Moment (optional):**
> „Auch dieser Vortrag ist so entstanden. Ein Coding-Agent hat in unseren Repos die Architektur rekonstruiert und die Demo vorbereitet. Ich habe die Inception geliefert und am Ende entschieden, was ihr seht.“

---

## 5 · Die Lücke: Prototyp ≠ Produkt (3 Min., zusammen mit Block 6)

Hier knüpfst du direkt an Schritt 5 der Demo an.

| Dimension | Was wir gerade gebaut haben | Was das Produkt braucht |
|---|---|---|
| Daten | Mock, sauber | echt, unvollständig, verteilt |
| Kontext | im Prompt hardcoded | dynamisch: Rolle, Historie, Berechtigungen |
| Qualität | 10 Testfälle | Hunderte Fälle, automatisch, regressionsgesichert |
| Vertrauen | – | Quellen, Begründungen, Unsicherheit sichtbar |
| Autonomie | – | klar definiert, mit menschlicher Freigabe |
| Skalierung | ein Use Case | ein Core, viele Konfigurationen |

> **Anker:** *„A demo is something people admire. A product is something they get to depend on.“* (Simina Pasat) Faith Forster ergänzt: Die Definition of Done verschiebt sich von *shipped* zu *adopted*.

## 6 · Die neue Rolle des PM + Fallstricke

| Weniger | Mehr |
|---|---|
| Tickets schreiben | Inceptions und Kontext kuratieren |
| Screens spezifizieren | Bausteine und Regeln für das Intelligent UI spezifizieren |
| Abnahme nach Gefühl | Evals definieren und lesen |
| Übersetzer zwischen Business und Tech | selbst prototypen |

> **Anker:** Thomas Hartmann beschreibt den PM als Drei-Sterne-Koch am Pass, der jeden Teller der Agents prüft. Gopika Mohanan (BestSecret) sagt: Der Agent erweitert den Entscheidungsraum, der PM verengt ihn. Und Faith Forster: *„You can delegate decisions, but you cannot delegate accountability.“*

**Fallstricke:** Demo-Driven Development · Prototyp-Friedhof ohne Hypothesen · auf das nächste Modell warten statt Kontext bauen · Autonomie zu früh · synthetische statt echter Nutzer.

## 7 · Takeaways (2 Min.)

1. **Die Inception ist der neue Prompt.**
2. **Prototypen sind Fragen.**
3. **Ohne Evals kein Produkt.**
4. **Kontext schlägt Modell.**
5. **Schützt den Core.**
6. **Baut Werkzeuge, nicht nur Features.** AI for AI ist der größte Hebel.

→ Alles zum Nachmachen liegt in diesem Repo.

## 8 · Diskussion (15 Min.)

- Wenn jeder prototypen kann: Braucht es den PM noch?
- Wer ist verantwortlich, wenn ein Agent autonom falsch entscheidet?
- Woran würdet ihr messen, ob ein KI-Assistent euren Kontext versteht?
- Was hättet ihr an der Demo anders gemacht?
