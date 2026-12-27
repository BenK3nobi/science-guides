# 2.8 Ein KI-Protokoll führen

> **English:** [Keep an AI log](../../en/02-ai/08-keep-an-ai-log.md)  
> **Teil von:** [KI in Forschung und Schreiben](README.md)

**Kurzfassung**
- Notiere bei jeder KI-Nutzung für deine Arbeit Datum, Werkzeug, Zweck, Stelle und wie du das Ergebnis geprüft hast.
- Mit dem Protokoll schreibst du die Erklärung schnell und kannst deine Arbeit auch Jahre später erklären.

**Wann:** ab der ersten Nutzung; geh es durch, wenn du die Erklärung schreibst (siehe [2.4](04-disclosure-and-declarations.md)).

---

**Warum ein Protokoll**

- Erklärungen verlangen Werkzeug, Version, Zeitraum und Zweck (zum Beispiel DCU), und die DFG fragt, welche Modelle wofür und in welchem Umfang genutzt wurden (siehe [2.4](04-disclosure-and-declarations.md)).
- Die EU-Leitlinien bitten außerdem darum, zu beschreiben, wie du KI-Ergebnisse geprüft hast, und zu entscheiden, ob Prompts, Protokolle und Modellversionen aufbewahrt werden müssen, um die Arbeit zu reproduzieren oder zu beurteilen (Europäische Kommission 2026, Empfehlung 2).
- Eine Promotion dauert mehrere Jahre; wenn du die Erklärung schreibst, weißt du kaum noch, wie genau du im ersten Jahr ein Werkzeug genutzt hast.

**Was du festhältst**

| Datum | Werkzeug + Modell/Version | Zweck | Wo genutzt | Wie geprüft |
|-------|---------------------------|-------|------------|-------------|
| 2026-12-23 | … | Abstract-Entwurf umformulieren | Kapitel 1 | mit Original verglichen, Sinn unverändert |
| 2027-01-10 | … | Fehler im Fit-Skript finden | `fit.py`, Commit `a1b2c3d` | Test mit synthetischen Daten |

Vorlage zum Herunterladen: [KI-Protokoll (CSV)](https://benk3nobi.github.io/science-guides/templates/de/ai-log.csv), mit einer zusätzlichen Spalte dafür, wo du Prompt und Antwort vollständig gespeichert hast.

**Wie du es führst**

- Eine Tabelle oder eine Markdown-Datei in deinem Projektordner oder ein Abschnitt in deinem Laborbuch (siehe [3.15](../03-thesis/15-keeping-a-lab-journal.md)).
- Eine Zeile pro Sitzung, gleich dabei geschrieben.
- Speichere Prompts und Antworten vollständig, wenn sie eine Methode, eine Auswertung oder die Gliederung eines Kapitels beeinflusst haben.

**Häufige Fehler**

- Das Protokoll erst beginnen, wenn du die Erklärung schreibst.
- „ChatGPT“ notieren ohne Modell oder Version.
- Nicht festhalten, wie das Ergebnis geprüft wurde.
- Sich auf den Chatverlauf des Werkzeugs verlassen, den manche Dienste nicht speichern.

**Quellen** (geprüft im Dezember 2026):
- DCU, Guidance on declaring and reporting use of Gen AI tools, version 23/09/2026: https://www.dcu.ie/sites/default/files/registry_access/2026-09/guidance-for-doctoral-students-and-supervisors-on-reporting-use-of-gen-ai_september_2026.pdf
- DFG-Pressemitteilung Nr. 39 (21. September 2023) zu generativen Modellen: https://www.dfg.de/en/service/press/press-releases/2023/press-release-no-39
- European Commission, ERA Forum (2026). Living guidelines on the responsible use of generative AI in research, 4. Fassung, Oktober 2026: https://research-and-innovation.ec.europa.eu/research-area/industrial-research-and-innovation/artificial-intelligence-ai-science_en

---

← Zurück: [2.7 KI für Code und Datenauswertung](07-ai-for-code-and-data-analysis.md) · [Übersicht](README.md) · Weiter: [2.9 Fähigkeiten, die du nicht auslagern solltest](09-skills-you-should-not-outsource.md) →
