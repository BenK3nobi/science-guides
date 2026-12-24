# 1.2 Eine Suche aufbauen

> **English:** [Building a search](../../en/01-literature/02-building-a-search.md)  
> **Teil von:** [Literaturrecherche](README.md)

**Kurzfassung**
- Zerleg deine Frage in Begriffe, verbinde Synonyme mit OR und Begriffe mit AND.
- Notiere jeden endgültigen Suchstring mit Datenbank, Datum und Trefferzahl, damit du die Suche wiederholen und angeben kannst.

**Wann:** Monate 1–6; wiederhole deine gespeicherten Suchen, bevor du das Literaturkapitel schreibst.

---

**Sieben Schritte**

1. Schreib deine Frage in einem Satz auf.
2. Zerleg sie in 2–4 Begriffe.
3. Sammle für jeden Begriff Synonyme und Schreibvarianten.
4. Verbinde: Synonyme mit `OR`, Begriffe mit `AND`.
5. Nutze Trunkierung (`accelerat*`) und Phrasen (`"ion acceleration"`).
6. Teste, sieh dir die ersten 20 Treffer an, verfeinere.
7. Speichere den Suchstring und das Datum (du brauchst sie wieder).

**Mit bekannten Artikeln testen**

Bevor du einer Suche vertraust, prüfe, ob sie die drei bis fünf wichtigen Artikel findet, die du schon kennst. Fehlt einer, sieh dir Titel, Abstract und Schlagwörter an: Sie zeigen dir, welches Synonym deiner Suche fehlt.

**Die Schlagwörter der Datenbank nutzen**

Manche Datenbanken erschließen Artikel mit einem kontrollierten Vokabular, etwa den Thesaurus-Begriffen von Inspec oder MeSH in PubMed. Such mit diesen Begriffen und mit deinen eigenen Freitextwörtern. Wenn du vergleichst, was beide finden, entdeckst du fehlende Synonyme (Bramer et al. 2018).

**Durchgerechnetes Beispiel**

*Frage:* Welche Targetarten liefern bei laserbasierter Ionenbeschleunigung die höchsten Protonenenergien?

| Begriff | Synonyme und Varianten |
|---------|------------------------|
| laserbasiert | `"laser-driven"`, `"laser-plasma"`, `"laser-induced"`, `"high-intensity laser"` |
| Ionenbeschleunigung | `"ion acceleration"`, `"proton acceleration"`, `TNSA`, `"radiation pressure acceleration"` |
| Target | `target*`, `foil*`, `"thin film"`, `nanostructur*` |

*Dieselbe Suche in verschiedenen Datenbanken* (Syntax Stand 2026; gesucht wird auf Englisch):

- **Web of Science** (Feld `TS=` durchsucht Titel, Abstract, Schlagwörter):
  `TS=(("laser-driven" OR "laser-plasma" OR "high-intensity laser") AND ("ion acceleration" OR "proton acceleration" OR TNSA) AND (target* OR foil* OR nanostructur*))`
- **Scopus**:
  `TITLE-ABS-KEY(("laser-driven" OR "laser-plasma" OR "high-intensity laser") AND ("ion acceleration" OR "proton acceleration" OR TNSA) AND (target* OR foil* OR nanostructur*))`
- **Google Scholar** (die Hilfeseite nennt keinen Trunkierungsoperator, also Wortformen ausschreiben; kurze Anfragen funktionieren am besten):
  `"proton acceleration" laser target "maximum energy"`
- **arXiv** (erweiterte Suche, Feld „abstract“, ein Begriff pro Zeile):
  `proton acceleration` AND `laser` AND `target`

*Dann verfeinern:* zu viele Treffer → einen Begriff ergänzen oder Jahre eingrenzen; zu wenige → Synonyme ergänzen oder den unwichtigsten Begriff weglassen. Notiere den endgültigen Suchstring, die Datenbank, das Datum und die Trefferzahl.

**Häufige Fehler**

- Mit einer einzigen Phrase suchen, die nur deine eigene Formulierung trifft.
- Zu früh trunkieren: `ion*` findet auch „ionic“ und „ionisation“.
- Die Syntax einer Datenbank in eine andere kopieren, wo sie scheitert oder stillschweigend etwas anderes bedeutet.
- Den endgültigen String nicht speichern, sodass du die Suche später nicht wiederholen kannst.

**Quellen** (geprüft im Dezember 2026):
- Bramer W. M., de Jonge G. B., Rethlefsen M. L., Mast F., Kleijnen J. (2018). A systematic approach to searching: an efficient and complete method to develop literature searches. Journal of the Medical Library Association 106(4): 531–541. https://doi.org/10.5195/jmla.2018.283
- Google-Scholar-Suchhilfe: https://scholar.google.com/intl/en/scholar/help.html

---

← Zurück: [1.1 Wo suchen](01-where-to-search.md) · [Übersicht](README.md) · Weiter: [1.3 Zitationsverfolgung und auf dem Laufenden bleiben](03-citation-chaining-and-keeping-up.md) →
