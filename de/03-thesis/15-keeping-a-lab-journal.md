# 3.15 Ein Laborbuch führen

> **English:** [Keeping a lab journal](../../en/03-thesis/15-keeping-a-lab-journal.md)  
> **Teil von:** [Eine gute Abschlussarbeit schreiben](README.md)

**Kurzfassung**
- Halte fest, was du getan hast, womit und was herauskam, Fehlschläge eingeschlossen, und zwar während du arbeitest.
- Jemand anderes, oder du zwei Jahre später, muss die Arbeit anhand deiner Notizen wiederholen können.

**Wann:** von der ersten Messung oder Simulation, bis du die Gruppe verlässt.

---

**Warum das für deine Arbeit wichtig ist**

- Dein Methodenkapitel entsteht aus dem Laborbuch. Ohne es rekonstruierst du Parameter aus dem Gedächtnis und aus Dateinamen.
- Der DFG-Kodex verlangt, alles zu dokumentieren, was zur Überprüfung eines Ergebnisses nötig ist, auch Ergebnisse, die deine Hypothese nicht stützen (Leitlinie 12). Das Führen von Laborbüchern nennt er als Teil der forschungsbegleitenden Qualitätssicherung (Leitlinie 7, siehe [3.14](14-good-research-practice.md)).
- Bei Streit über Daten, Autorschaft oder einen vermuteten Fehler ist das Laborbuch dein Beleg.

**Was in einen Eintrag gehört**

- Datum (bei langen Messungen auch Uhrzeit), dein Name, ein kurzer Titel und die Projekt- oder Probennummer.
- Ziel: was du mit dieser Messung oder diesem Lauf herausfinden willst.
- Aufbau und Methode: Gerät, Einstellungen, Probe, Softwareversion oder ein Verweis auf ein schriftliches Protokoll plus alle Abweichungen davon.
- Was du getan und beobachtet hast, so wie es passiert ist, auch Überraschungen und was schiefging.
- Wo die Rohdaten liegen: Dateipfade oder Datensatz-IDs, Commit-Hash für Code.
- Erste Deutung und nächste Schritte, klar als Deutung gekennzeichnet.
- Notizen aus Besprechungen, Seminaren und Ideen gehören auch ins Laborbuch (Schnell 2015).

**Regeln, die ein Laborbuch vertrauenswürdig machen**

1. Schreib während der Arbeit, nicht am Ende der Woche.
2. Ordne chronologisch und führe ein Inhaltsverzeichnis oder Register.
3. Entferne nie etwas. Auf Papier: dokumentenechter Stift, einen Fehler mit einem Strich durchstreichen, sodass er lesbar bleibt, keine leeren Seiten, keine herausgerissenen Seiten. Elektronisch: ein System nutzen, das eine Versionsgeschichte speichert.
4. Halte gescheiterte und verworfene Läufe fest und warum du sie verworfen hast. Ergebnisse zu selektieren ist nicht erlaubt (DFG-Leitlinie 12).
5. Schreib für eine fremde Person: Abkürzungen erklärt, Einheiten angegeben, genug Details, um die Arbeit zu wiederholen.
6. Frag, wem das Laborbuch gehört. Meist gehört es der Einrichtung und bleibt dort, wenn du gehst; vereinbare früh, welche Kopie du behalten darfst.
7. Bewahre es zusammen mit den Daten auf: Rohdaten zu veröffentlichten Ergebnissen werden in der Regel zehn Jahre aufbewahrt (DFG-Leitlinie 17; zu Speicherung und Veröffentlichung siehe [3.16](16-research-data-management-and-fair.md)).

**Papier oder elektronisch?**

| | Papier-Laborbuch | Elektronisches Laborbuch (ELN) |
|---|---|---|
| Gut für | Nasslabor, Arbeit am Gerät, Skizzen | Rechnerische Arbeit, große Datenmengen, Teamprojekte |
| Suche | Nur über dein Register | Volltextsuche, Schlagwörter |
| Verweise auf Daten | Geschriebene Dateipfade | Direkte Links, Anhänge |
| Schutz vor Änderungen | Gebundene, nummerierte Seiten, unterschrieben | Versionsgeschichte, Zeitstempel, Signaturen in der Software |
| Risiken | Verlust, unleserliche Schrift, keine Sicherung | Abhängigkeit vom Anbieter, Datenspeicherung außerhalb der EU, Exportformate |

- Prüfe zuerst, was deine Gruppe und deine Einrichtung nutzen oder anbieten. Frag, ob deine Hochschule ein ELN für ihre Mitglieder betreibt.
- Stand Dezember 2026 ist eLabFTW ein Beispiel für ein freies Open-Source-ELN, das Einrichtungen selbst betreiben. Der ELN-Wegweiser von ZB MED (auf Deutsch und Englisch) vergleicht Produkte und nennt Kriterien für die Auswahl.
- Bevor du ein Cloud-ELN für unveröffentlichte oder personenbezogene Daten nutzt, prüfe, wo die Daten gespeichert werden (siehe [2.6](../02-ai/06-data-protection-and-confidentiality.md)).

**Rechnerische Arbeit**

- Führe ein datiertes Laborbuch neben Code und Ergebnissen, zum Beispiel eine Markdown-Datei im Projektordner, mit einem Eintrag pro Arbeitssitzung (Noble 2009).
- Halte für jedes Ergebnis, das in einer Abbildung landen könnte, Befehl, Parameter, Codeversion (Commit-Hash) und Eingabedaten fest.
- Schreib auf, woran du erkannt hast, dass ein Lauf gescheitert ist.
- Nutze Versionskontrolle für Code (siehe [3.9](09-tools.md)); das Laborbuch hält fest, *warum* du etwas laufen lassen hast, git hält fest, *wie* der Code aussah.
- Wenn du KI-Werkzeuge für Analyse oder Code nutzt, vermerke das im Laborbuch oder in deinem KI-Protokoll (siehe [2.8](../02-ai/08-keep-an-ai-log.md)).

**Häufige Fehler**

- „Wie gestern“, ohne zu sagen, welche Einstellungen gleich waren.
- Ergebnisse im Laborbuch, Rohdaten in einem unbenannten Ordner auf einem Laptop.
- Nur gelungene Läufe notiert, sodass später niemand weiß, wie viele Versuche es gab.
- Notizen auf losen Zetteln oder Klebezetteln, die nie ins Laborbuch kommen.

**Quellen** (geprüft im Dezember 2026):
- Schnell S. (2015). Ten Simple Rules for a Computational Biologist's Laboratory Notebook. PLOS Comput Biol 11(9): e1004385. https://doi.org/10.1371/journal.pcbi.1004385
- Noble W. S. (2009). A Quick Guide to Organizing Computational Biology Projects. PLOS Comput Biol 5(7): e1000424. https://doi.org/10.1371/journal.pcbi.1000424
- DFG-Kodex, Leitlinien 7, 12 und 17: https://zenodo.org/records/14281892
- NIH, Guidelines and Policies for the Conduct of Research in the Intramural Research Program (9. Aufl., 2025), Abschnitt „Scientific Record Keeping“: https://oir.nih.gov/system/files/media/file/2026-09/guidelines-conduct_research.pdf
- Adam B., Lindstädt B. (Hrsg.), ZB MED. Elektronische Laborbücher im Kontext von Forschungsdatenmanagement und guter wissenschaftlicher Praxis: ein Wegweiser für die Lebenswissenschaften, 2. Aufl. 2020: https://doi.org/10.4126/FRL01-006422868; englische Ausgabe 2021: https://repository.publisso.de/resource/frl:6425772
- eLabFTW: https://www.elabftw.net/

---

← Zurück: [3.14 Gute wissenschaftliche Praxis](14-good-research-practice.md) · [Übersicht](README.md) · Weiter: [3.16 Forschungsdatenmanagement und FAIR](16-research-data-management-and-fair.md) →
