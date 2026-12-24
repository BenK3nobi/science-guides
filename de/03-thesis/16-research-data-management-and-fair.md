# 3.16 Forschungsdatenmanagement und FAIR

> **English:** [Research data management and FAIR](../../en/03-thesis/16-research-data-management-and-fair.md)  
> **Teil von:** [Eine gute Abschlussarbeit schreiben](README.md)

**Kurzfassung**
- Schreib in den ersten Monaten einen einseitigen Datenmanagementplan und halte ihn aktuell.
- Leg die Daten hinter deiner Arbeit und deinen Artikeln in einem Repositorium mit DOI, README und Lizenz ab.

**Wann:** Monate 1–6 für den Plan; aktualisiere ihn, wenn sich das Projekt ändert und bevor du gehst.

---

**Was Forschungsdatenmanagement für dich bedeutet**

Forschungsdatenmanagement (FDM) umfasst alles, was du von der Planung bis zur Archivierung mit Daten tust: erheben, benennen, speichern, dokumentieren, auswerten, teilen und aufbewahren. Von Anfang an betrieben, spart es dir beim Schreiben Zeit und erlaubt dir, noch Jahre später die Frage „Wie bist du auf diese Zahl gekommen?“ zu beantworten. Eine Promotion in Mathematik oder den Naturwissenschaften dauert in Deutschland im Durchschnitt 4,6 Jahre (BuWiK 2025), lange genug, dass Laptops, Speichersysteme und Kolleg\*innen wechseln.

**Die FAIR-Prinzipien in Kürze**

Die FAIR-Prinzipien (Wilkinson et al. 2016) beschreiben, wie Daten aufbereitet sein sollten, damit Menschen und auch Maschinen sie finden und nachnutzen können. Die Prinzipien selbst nennen 15 Punkte; praktisch heißt das:

| Buchstabe | Bedeutung | Was du tust |
|-----------|-----------|-------------|
| F Findable (auffindbar) | Daten haben einen dauerhaften Identifikator und reichhaltige Metadaten und sind in einer durchsuchbaren Quelle verzeichnet | In einem Repositorium ablegen, das eine DOI vergibt; klaren Titel, Beschreibung und Schlagwörter schreiben |
| A Accessible (zugänglich) | Daten lassen sich über ihren Identifikator mit einem offenen Standardprotokoll abrufen; Metadaten bleiben verfügbar, auch wenn die Daten weg sind | Ein Repositorium nutzen statt „auf Anfrage erhältlich“; der Zugang kann bei Bedarf beschränkt werden |
| I Interoperable (interoperabel) | Daten nutzen gemeinsame Formate, Vokabulare und Verweise auf andere Daten | Offene, dokumentierte Formate bevorzugen (CSV, HDF5, NeXus, FITS); Einheiten angeben; auf zugehörige Artikel und Datensätze verweisen |
| R Reusable (wiederverwendbar) | Daten sind gut beschrieben, mit klarer Lizenz, Herkunft und Community-Standards | README, Lizenz (z. B. CC BY 4.0 oder CC0), Entstehung der Daten und den verarbeitenden Code angeben |

FAIR heißt nicht offen. Daten können FAIR und trotzdem zugangsbeschränkt sein, etwa personenbezogene oder vertrauliche Daten. Horizon Europe formuliert es als „so offen wie möglich, so geschlossen wie nötig“.

**Ein Datenmanagementplan (DMP) auf einer Seite**

Schreib ihn auch dann, wenn deine Förderorganisation keinen verlangt. Beantworte:

1. Welche Daten erzeugst oder nutzt du (Art, Format, ungefähre Größe)?
2. Wie benennst du Dateien und Ordner, und wie dokumentierst du sie (Laborbuch, README, Metadaten)?
3. Wo liegen die Daten während des Projekts, und wie werden sie gesichert (mindestens zwei Kopien, eine nicht auf deinem Laptop)?
4. Gibt es rechtliche oder ethische Grenzen (personenbezogene Daten, Verträge mit der Industrie, Exportkontrolle)?
5. Welche Daten veröffentlichst du, wo und unter welcher Lizenz?
6. Wo werden die Daten aufbewahrt, wenn du gehst, und wer ist dann verantwortlich? Der DFG-Kodex erwartet, dass Daten zu veröffentlichten Ergebnissen in der Regel zehn Jahre aufbewahrt werden (Leitlinie 17, siehe [3.14](14-good-research-practice.md)).

Werkzeuge wie RDMO (Research Data Management Organiser), das viele deutsche Hochschulen betreiben, führen dich durch diese Fragen. Fördergeber haben eigene Anforderungen: Die DFG erwartet in Anträgen eine Beschreibung des Umgangs mit Forschungsdaten und bietet dafür eine Checkliste an; Horizon Europe macht einen DMP für Projekte verpflichtend, die Daten erzeugen oder nachnutzen. Prüfe, was der Fördergeber deines Projekts verlangt.

**Alltagspraxis**

- Dateinamen: zuerst das Datum im ISO-Format, dann der Inhalt, keine Leerzeichen: `2026-12-03_sampleA_xrd_scan01.h5`.
- Ordnerstruktur: Rohdaten (nie bearbeitet), verarbeitete Daten, Code und Abbildungen trennen. Rohdaten sind schreibgeschützt.
- Dokumentation: eine README pro Datensatz mit wer, was, wann, wie, Einheiten und Bedeutung der Spalten; aus dem Laborbuch darauf verweisen (siehe [3.15](15-keeping-a-lab-journal.md)).
- Sicherungen: nach der 3-2-1-Idee (drei Kopien, zwei Medien, eine außer Haus) oder den verwalteten Speicher deiner Einrichtung nutzen, der meist schon für dich gesichert wird.
- Code zu den Daten: versioniere deinen Auswertungscode mit git (siehe [3.9](09-tools.md)) und archiviere die Version, die deine Abbildungen erzeugt hat, zusammen mit den Daten.
- Personenbezogene Daten: halte dich an die DSGVO und die Regeln deiner Einrichtung; frag früh deine Datenschutzbeauftragten (siehe [2.6](../02-ai/06-data-protection-and-confidentiality.md)).

**Wo du Daten veröffentlichst**

- Zuerst fachspezifische Repositorien, weil deine Community dort sucht. Du findest sie in re3data.org, einem Verzeichnis von Forschungsdaten-Repositorien (Stand Dezember 2026 mehr als 3.500 Einträge).
- Das institutionelle Repositorium deiner Hochschule, oft mit Langzeitspeicherung und DOI.
- Allgemeine Repositorien wie Zenodo (betrieben von CERN und OpenAIRE, jeder Eintrag bekommt eine DOI; Standardkontingent 50 GB pro Eintrag, Stand Dezember 2026).
- Zitiere deinen eigenen Datensatz in Arbeit und Artikeln mit seiner DOI, und zitiere fremde Datensätze wie Artikel.

**Hilfe in Deutschland**

- Die Bibliothek oder FDM-Stelle deiner Hochschule: Viele Hochschulen haben eine, mit Beratung und Speicherdiensten.
- forschungsdaten.info: deutschsprachiges Informationsportal zum FDM, betrieben von der baden-württembergischen Initiative bwFDM.
- NFDI (Nationale Forschungsdateninfrastruktur): 26 Konsortien, die fachspezifische Datendienste aufbauen. Für die Physik zum Beispiel FAIRmat (Physik der kondensierten Materie und chemische Physik fester Stoffe), PUNCH4NFDI (Teilchen-, Astroteilchen-, Hadronen- und Kernphysik, Astronomie) und DAPHNE4NFDI (Photonen- und Neutronenexperimente). Auf ihren Websites findest du Standards und Werkzeuge für dein Fach.

**Häufige Fehler**

- Daten nur auf dem Laptop oder in einem privaten Cloud-Konto.
- „Final_v2_neu.xlsx“: Dateinamen, die nichts über Inhalt oder Version sagen.
- Verarbeitete Daten behalten, Rohdaten gelöscht.
- Daten ohne README oder Lizenz veröffentlicht, sodass niemand sie rechtlich oder praktisch nachnutzen kann.
- Die Gruppe verlassen, ohne Daten, Code und Dokumentation zu übergeben.

**Quellen** (geprüft im Dezember 2026):
- Konsortium BuWiK (2025). BuWiK 2025. Bundesbericht Wissenschaftlerinnen und Wissenschaftler in einer frühen Karrierephase. Bielefeld: wbv, S. 154 (Nacaps-Daten, Promotionen der Abschlussjahrgänge 2018–2022). https://doi.org/10.25656/01:33111
- Wilkinson M. D. et al. (2016). The FAIR Guiding Principles for scientific data management and stewardship. Scientific Data 3: 160018. https://doi.org/10.1038/sdata.2016.18 (frei zugänglich: https://pmc.ncbi.nlm.nih.gov/articles/PMC4792175/)
- GO FAIR Foundation, FAIR-Prinzipien: https://www.gofair.foundation/fair-principles/
- DFG, Umgang mit Forschungsdaten: https://www.dfg.de/en/basics-topics/digital-topics/research-data
- Europäische Kommission, Horizon Europe Programme Guide (Version 5.1, 15. September 2025), Abschnitt zu Open Science und Datenmanagementplänen: https://ec.europa.eu/info/funding-tenders/opportunities/docs/2021-2027/horizon/guidance/programme-guide_horizon_en.pdf
- Science Europe (2021). Practical Guide to the International Alignment of Research Data Management, erweiterte Ausgabe: https://www.scienceeurope.org/our-resources/practical-guide-to-the-international-alignment-of-research-data-management/
- RDMO: https://rdmorganiser.github.io/
- re3data.org: https://www.re3data.org/
- Zenodo: https://zenodo.org/
- forschungsdaten.info: https://forschungsdaten.info/
- NFDI: https://www.nfdi.de/ ; FAIRmat: https://www.fairmat-nfdi.eu/ ; PUNCH4NFDI: https://www.punch4nfdi.de/ ; DAPHNE4NFDI: https://www.daphne4nfdi.de/

---

← Zurück: [3.15 Ein Laborbuch führen](15-keeping-a-lab-journal.md) · [Übersicht](README.md) · Weiter: [3.17 Open Science, Preprints und ORCID](17-open-science-preprints-and-orcid.md) →
