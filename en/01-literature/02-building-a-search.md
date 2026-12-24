# 1.2 Building a search

> **Deutsch:** [Eine Suche aufbauen](../../de/01-literature/02-building-a-search.md)  
> **Part of:** [Literature research](README.md)

**TL;DR**
- Split your question into concepts, join synonyms with OR and concepts with AND.
- Note every final search string with database, date and number of hits, so you can repeat and report it.

**When:** months 1–6; rerun your saved searches before you write the literature chapter.

---

**Seven steps**

1. Write your question in one sentence.
2. Split it into 2–4 concepts.
3. Collect synonyms and spelling variants for each concept.
4. Combine: synonyms with `OR`, concepts with `AND`.
5. Use truncation (`accelerat*`) and phrases (`"ion acceleration"`).
6. Test, look at the first 20 hits, refine.
7. Save the search string and the date (you will need it again).

**Test with papers you already know**

Before you trust a search, check that it finds the three to five important papers you already know. If one is missing, look at its title, abstract and keywords: they show you which synonym your search lacks.

**Use the database's own subject terms**

Some databases index papers with a controlled vocabulary, for example Inspec's thesaurus terms or MeSH in PubMed. Search with these terms and with your own free-text words. Comparing what each finds is a good way to discover missing synonyms (Bramer et al. 2018).

**Worked example**

*Question:* Which target types give the highest proton energies in laser-driven ion acceleration?

| Concept | Synonyms and variants |
|---------|-----------------------|
| laser-driven | `"laser-driven"`, `"laser-plasma"`, `"laser-induced"`, `"high-intensity laser"` |
| ion acceleration | `"ion acceleration"`, `"proton acceleration"`, `TNSA`, `"radiation pressure acceleration"` |
| target | `target*`, `foil*`, `"thin film"`, `nanostructur*` |

*The same search in different databases* (syntax as of 2026):

- **Web of Science** (field tag `TS=` searches title, abstract, keywords):
  `TS=(("laser-driven" OR "laser-plasma" OR "high-intensity laser") AND ("ion acceleration" OR "proton acceleration" OR TNSA) AND (target* OR foil* OR nanostructur*))`
- **Scopus**:
  `TITLE-ABS-KEY(("laser-driven" OR "laser-plasma" OR "high-intensity laser") AND ("ion acceleration" OR "proton acceleration" OR TNSA) AND (target* OR foil* OR nanostructur*))`
- **Google Scholar** (its help page lists no truncation operator, so write out word forms; short queries work best):
  `"proton acceleration" laser target "maximum energy"`
- **arXiv** (advanced search, field "abstract", one concept per line):
  `proton acceleration` AND `laser` AND `target`

*Then refine:* too many hits → add a concept or restrict the years; too few → add synonyms or drop the least important concept. Write down the final string, the database, the date and the number of hits.

**Common mistakes**

- Searching with one phrase that only matches your own wording.
- Truncating too early: `ion*` also finds "ionic" and "ionisation".
- Copying one database's syntax into another, where it fails or silently means something else.
- Not saving the final string, so you cannot rerun it later.

**Sources** (checked December 2026):
- Bramer W. M., de Jonge G. B., Rethlefsen M. L., Mast F., Kleijnen J. (2018). A systematic approach to searching: an efficient and complete method to develop literature searches. Journal of the Medical Library Association 106(4): 531–541. https://doi.org/10.5195/jmla.2018.283
- Google Scholar search help: https://scholar.google.com/intl/en/scholar/help.html

---

← Previous: [1.1 Where to search](01-where-to-search.md) · [Overview](README.md) · Next: [1.3 Citation chaining and keeping up](03-citation-chaining-and-keeping-up.md) →
