# 3.9 Tools

> **Deutsch:** [Werkzeuge](../../de/03-thesis/09-tools.md)  
> **Part of:** [Writing a good thesis](README.md)

**TL;DR**
- Choose a writing system and a reference manager early, and keep everything under version control with backups.
- Produce figures and numbers with scripts, so that new data update the thesis.

**When:** before you write your first chapter; in a doctorate, set it up in year one.

---

**Writing system**

LaTeX (with BibLaTeX) is common in physics and handles equations, cross-references and long documents well. Word or LibreOffice with a reference manager plugin is easier for supervisors who comment there. Online editors such as Overleaf help when several people write together (as of December 2026); some universities run their own instance, so check your institution's data protection rules. In general, use what your group uses unless you have a strong reason not to.

**References**

Keep one library for the whole thesis in a reference manager and export it to BibTeX automatically, for example with Better BibTeX for Zotero or with JabRef (see [1.4](../01-literature/04-reference-management.md)).

**Version control**

Use git for the text and the code (Wilson et al. 2017). Commit often with short messages, tag the version you send to your supervisor, and push to a remote repository, for example your university's GitLab (Perez-Riverol et al. 2016).

**Backups**

Keep copies in at least two places besides your laptop, one of them outside your office, such as university storage. A git remote counts as one. Test once that you can actually restore your files.

**Figures and numbers from scripts**

Scripts should make every figure and table from the raw data and write them into the thesis folder. Do not edit exported figures by hand afterwards; you cannot regenerate them when the data change (see [3.7](07-figures-and-tables.md) and [3.16](16-research-data-management-and-fair.md)).

**Keep it simple**

Start from your university's or group's template, get a working setup in the first week, and improve it later only where it slows you down.

**Common mistakes**

- The whole thesis in one file on one laptop.
- Copying references into the text by hand.
- Editing exported figures manually.
- Switching the writing system in the final months.

**Sources** (checked December 2026):
- Wilson G. et al. (2017). Good enough practices in scientific computing. PLOS Comput Biol 13(6): e1005510. https://doi.org/10.1371/journal.pcbi.1005510
- Perez-Riverol Y. et al. (2016). Ten simple rules for taking advantage of Git and GitHub. PLOS Comput Biol 12(7): e1004947. https://doi.org/10.1371/journal.pcbi.1004947

---

← Previous: [3.8 Scientific style](08-scientific-style.md) · [Overview](README.md) · Next: [3.10 Working with your supervisor](10-working-with-your-supervisor.md) →
