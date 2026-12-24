# 3.9 Werkzeuge

> **English:** [Tools](../../en/03-thesis/09-tools.md)  
> **Teil von:** [Eine gute Abschlussarbeit schreiben](README.md)

**Kurzfassung**
- Wähle früh ein Schreibsystem und eine Literaturverwaltung und halte alles unter Versionsverwaltung mit Sicherungskopien.
- Erzeuge Abbildungen und Zahlen mit Skripten, damit neue Daten die Arbeit aktualisieren.

**Wann:** bevor du dein erstes Kapitel schreibst; bei einer Promotion im ersten Jahr einrichten.

---

**Schreibsystem**

LaTeX (mit BibLaTeX) ist in der Physik verbreitet und kommt gut mit Gleichungen, Querverweisen und langen Dokumenten zurecht. Word oder LibreOffice mit einem Plugin der Literaturverwaltung ist einfacher für Betreuende, die dort kommentieren. Online-Editoren wie Overleaf helfen, wenn mehrere zusammen schreiben (Stand Dezember 2026); manche Hochschulen betreiben eine eigene Instanz, prüfe also die Datenschutzregeln deiner Einrichtung. Im Allgemeinen gilt: Nutze, was deine Gruppe nutzt, außer du hast einen guten Grund dagegen.

**Literatur**

Führe eine Bibliothek für die ganze Arbeit in einer Literaturverwaltung und exportiere sie automatisch nach BibTeX, zum Beispiel mit Better BibTeX für Zotero oder mit JabRef (siehe [1.4](../01-literature/04-reference-management.md)).

**Versionsverwaltung**

Nutze git für Text und Code (Wilson et al. 2017). Committe oft mit kurzen Nachrichten, markiere die Fassung, die du an deine Betreuung schickst, mit einem Tag und pushe in ein entferntes Repository, zum Beispiel das GitLab deiner Hochschule (Perez-Riverol et al. 2016).

**Sicherungskopien**

Halte Kopien an mindestens zwei Orten außer deinem Laptop, einen davon außerhalb deines Büros, etwa auf dem Speicher der Hochschule. Ein git-Remote zählt als einer. Teste einmal, ob du deine Dateien wirklich wiederherstellen kannst.

**Abbildungen und Zahlen aus Skripten**

Skripte sollten jede Abbildung und Tabelle aus den Rohdaten erzeugen und in den Ordner der Arbeit schreiben. Bearbeite exportierte Abbildungen danach nicht von Hand; sonst kannst du sie nicht neu erzeugen, wenn sich die Daten ändern (siehe [3.7](07-figures-and-tables.md) und [3.16](16-research-data-management-and-fair.md)).

**Einfach bleiben**

Fang mit der Vorlage deiner Hochschule oder Gruppe an, richte in der ersten Woche eine funktionierende Umgebung ein und verbessere sie später nur dort, wo sie dich bremst.

**Häufige Fehler**

- Die ganze Arbeit in einer Datei auf einem Laptop.
- Literaturangaben von Hand in den Text kopieren.
- Exportierte Abbildungen von Hand bearbeiten.
- Das Schreibsystem in den letzten Monaten wechseln.

**Quellen** (geprüft im Dezember 2026):
- Wilson G. et al. (2017). Good enough practices in scientific computing. PLOS Comput Biol 13(6): e1005510. https://doi.org/10.1371/journal.pcbi.1005510
- Perez-Riverol Y. et al. (2016). Ten simple rules for taking advantage of Git and GitHub. PLOS Comput Biol 12(7): e1004947. https://doi.org/10.1371/journal.pcbi.1004947

---

← Zurück: [3.8 Wissenschaftlicher Stil](08-scientific-style.md) · [Übersicht](README.md) · Weiter: [3.10 Zusammenarbeit mit der Betreuung](10-working-with-your-supervisor.md) →
