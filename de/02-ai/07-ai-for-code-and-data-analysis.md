# 2.7 KI für Code und Datenauswertung

> **English:** [AI for code and data analysis](../../en/02-ai/07-ai-for-code-and-data-analysis.md)  
> **Teil von:** [KI in Forschung und Schreiben](README.md)

**Kurzfassung**
- Nutze KI-geschriebenen Code nur, wenn du ihn verstehst und an Fällen mit bekannter Lösung getestet hast.
- Jedes Ergebnis in deiner Arbeit muss sich ohne das KI-Werkzeug reproduzieren lassen.

**Wann:** ab deinem ersten Auswerteskript; noch einmal, bevor eine Abbildung in einen Artikel oder die Arbeit kommt.

---

**Erst verstehen, dann nutzen**

Du musst jede Zeile erklären können, die zu einem Ergebnis geführt hat, zum Beispiel in deiner Disputation. Lass dir Code, den das Werkzeug geschrieben hat, erklären, und prüfe die Erklärung an der Dokumentation.

**Testen**

- Lass den Code auf Fällen laufen, deren Lösung du kennst: eine analytische Lösung, ein einfacher Grenzfall, synthetische Daten mit bekannten Parametern.
- Vergleiche mit einer unabhängigen Umsetzung oder einer Rechnung von Hand.
- Probiere Randfälle: leere Eingabe, ein einzelner Wert, Werte an den Rändern deines Bereichs.

**Misstraue deiner eigenen Sicherheit**

In einer Studie zu Sicherheitsaufgaben schrieben Teilnehmende mit KI-Assistent deutlich unsichereren Code als ohne, und sie hielten ihren Code häufiger für sicher (Perry et al. 2023). Für Auswertecode gilt dasselbe Risiko: Er kann fehlerfrei laufen und trotzdem das Falsche berechnen.

**Vorgeschlagene Bibliotheken prüfen**

KI-Werkzeuge schlagen manchmal Pakete oder Funktionen vor, die es nicht gibt, oder alte Versionen. Prüfe, ob eine Bibliothek existiert und gepflegt wird, und teste sie, bevor du dich auf sie verlässt (Wilson et al. 2017).

**Versionsverwaltung und Aufzeichnungen**

- Halte deinen Code in git (siehe [3.9](../03-thesis/09-tools.md)) und notiere KI-gestützte Teile in der Commit-Nachricht oder deinem KI-Protokoll (siehe [2.8](08-keep-an-ai-log.md)).
- Derselbe Prompt kann beim nächsten Mal anderen Code liefern (Europäische Kommission 2026, Empfehlung 2). Maßgeblich ist der Code, den du ausgeführt hast; archiviere also die Version, die deine Abbildungen erzeugt hat, zusammen mit den Daten (siehe [3.16](../03-thesis/16-research-data-management-and-fair.md)).

**Daten**

Lass KI niemals Daten erzeugen, verändern oder „korrigieren“; die EU-Leitlinien nennen das ausdrücklich als etwas, das Forschende nicht tun (Europäische Kommission 2026). KI darf eine Auswertung vorschlagen; entscheiden und begründen musst du sie. Unveröffentlichte Daten gehören nur in Werkzeuge, die deine Einrichtung freigibt (siehe [2.6](06-data-protection-and-confidentiality.md)).

**Häufige Fehler**

- Code kopieren, den du nicht erklären kannst.
- Nur an den Daten testen, die du auswerten willst.
- Ein Paket installieren, das die KI vorgeschlagen hat, ohne es zu prüfen.
- Keine Aufzeichnung, welche Codeversion welche Abbildung erzeugt hat.

**Quellen** (geprüft im Dezember 2026):
- Perry N., Srivastava M., Kumar D., Boneh D. (2023). Do users write more insecure code with AI assistants? Proceedings of ACM CCS '23: 2785–2799. https://doi.org/10.1145/3576915.3623157
- Wilson G. et al. (2017). Good enough practices in scientific computing. PLOS Comput Biol 13(6): e1005510. https://doi.org/10.1371/journal.pcbi.1005510
- European Commission, ERA Forum (2026). Living guidelines on the responsible use of generative AI in research, 4. Fassung, Oktober 2026: https://research-and-innovation.ec.europa.eu/research-area/industrial-research-and-innovation/artificial-intelligence-ai-science_en

---

← Zurück: [2.6 Datenschutz und Vertraulichkeit](06-data-protection-and-confidentiality.md) · [Übersicht](README.md) · Weiter: [2.8 Ein KI-Protokoll führen](08-keep-an-ai-log.md) →
