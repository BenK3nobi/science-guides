# 3.15 Keeping a lab journal

> **Deutsch:** [Ein Laborbuch führen](../../de/03-thesis/15-keeping-a-lab-journal.md)  
> **Part of:** [Writing a good thesis](README.md)

**TL;DR**
- Record what you did, with what, and what came out, failures included, at the time you do it.
- Someone else, or you two years later, must be able to repeat the work from your notes.

**When:** from your first measurement or simulation until you leave the group.

---

**Why it matters for your thesis**

- Your methods chapter is written from the lab journal. Without it you reconstruct parameters from memory and file names.
- The DFG Code requires you to document everything needed to check a result, including results that do not support your hypothesis (guideline 12). It names keeping lab notebooks as part of continuous quality assurance (guideline 7, see [3.14](14-good-research-practice.md)).
- In a dispute about data, authorship or a suspected error, the journal is your evidence.

**What goes into an entry**

- Date (and time for long runs), your name, a short title and the project or sample ID.
- Aim: what you want to find out with this measurement or run.
- Setup and method: instrument, settings, sample, software version, or a reference to a written protocol plus any changes to it.
- What you did and observed, as it happened, including surprises and things that went wrong.
- Where the raw data are: file paths or dataset IDs, commit hash for code.
- First interpretation and next steps, clearly marked as interpretation.
- Notes from meetings, seminars and ideas also belong in the journal (Schnell 2015).

**Rules that make a journal trustworthy**

1. Write while you work, not at the end of the week.
2. Organise it chronologically and keep a table of contents or index.
3. Never remove anything. On paper: permanent ink, strike a mistake through with one line so it stays readable, no blank pages, no torn-out pages. Electronically: use a system that keeps a version history.
4. Record failed and discarded runs, and why you discarded them. Selecting results is not allowed (DFG guideline 12).
5. Write for a stranger: abbreviations defined, units given, enough detail to repeat the work.
6. Ask who owns the journal. It usually belongs to the institution and stays there when you leave; agree early what copy you may keep.
7. Keep it with the data: raw data underlying published results are generally kept for ten years (DFG guideline 17; see [3.16](16-research-data-management-and-fair.md) for storage and publishing).

**Paper or electronic?**

| | Paper notebook | Electronic lab notebook (ELN) |
|---|---|---|
| Good for | Wet lab, work at the instrument, sketches | Computational work, large data, team projects |
| Search | Only via your index | Full-text search, tags |
| Links to data | Written file paths | Direct links, attachments |
| Tamper protection | Bound, numbered pages, signed | Version history, time stamps, signatures in the software |
| Risks | Loss, illegible handwriting, no backup | Vendor lock-in, data stored outside the EU, export formats |

- Check first what your group and institution use or provide. Ask whether your university runs an ELN for its members.
- As of December 2026, eLabFTW is an example of a free, open-source ELN that institutions host themselves. The ZB MED guide on electronic lab notebooks (in German and English) compares products and lists criteria for choosing one.
- Before using a cloud ELN for unpublished or personal data, check where the data are stored (see [2.6](../02-ai/06-data-protection-and-confidentiality.md)).

**Computational work**

- Keep a dated journal next to your code and results, for example a Markdown file in the project root, with one entry per working session (Noble 2009).
- Record the command, parameters, code version (commit hash) and input data for every result that might end up in a figure.
- Write down how you know that a failed run failed.
- Use version control for code (see [3.9](09-tools.md)); the journal records *why* you ran something, git records *what* the code was.
- If you use AI tools for analysis or code, note this in the journal or your AI log (see [2.8](../02-ai/08-keep-an-ai-log.md)).

**Common mistakes**

- "Same as yesterday" without saying which settings were the same.
- Results in the journal, raw data in an unnamed folder on a laptop.
- Only good runs recorded, so later nobody knows how many attempts there were.
- Notes on loose paper or sticky notes that never reach the journal.

**Sources** (checked December 2026):
- Schnell S. (2015). Ten Simple Rules for a Computational Biologist's Laboratory Notebook. PLOS Comput Biol 11(9): e1004385. https://doi.org/10.1371/journal.pcbi.1004385
- Noble W. S. (2009). A Quick Guide to Organizing Computational Biology Projects. PLOS Comput Biol 5(7): e1000424. https://doi.org/10.1371/journal.pcbi.1000424
- DFG Code, guidelines 7, 12 and 17: https://zenodo.org/records/14281892
- NIH, Guidelines and Policies for the Conduct of Research in the Intramural Research Program (9th ed., 2025), section "Scientific Record Keeping": https://oir.nih.gov/system/files/media/file/2026-09/guidelines-conduct_research.pdf
- Adam B., Lindstädt B. (eds.), ZB MED. Elektronische Laborbücher im Kontext von Forschungsdatenmanagement und guter wissenschaftlicher Praxis: ein Wegweiser für die Lebenswissenschaften, 2nd ed. 2020: https://doi.org/10.4126/FRL01-006422868; English edition 2021: https://repository.publisso.de/resource/frl:6425772
- eLabFTW: https://www.elabftw.net/

---

← Previous: [3.14 Good research practice](14-good-research-practice.md) · [Overview](README.md) · Next: [3.16 Research data management and FAIR](16-research-data-management-and-fair.md) →
