# How-to guides for early-career scientists

[![DOI](https://zenodo.org/badge/DOI/10.5281/zenodo.25616141.svg)](https://doi.org/10.5281/zenodo.25616141)

Practical guides for Master's students, PhD candidates and new postdocs in the natural sciences, in English and German with the same content. Three areas:

1. **Literature research**: finding, reading, organising and citing papers
2. **AI in research and writing**: what helps, what is risky, what to declare
3. **Writing a good thesis**: planning, structure, writing, submission and defence

Read them as a website at **https://benk3nobi.github.io/science-guides/** or as Markdown in [`en/`](en/00-start-here.md) and [`de/`](de/00-start-here.md).

## Structure

```
en/00-start-here.md          overview, thesis timeline, glossary
en/01-literature/            area README and one file per guide (1.1, 1.2, …)
en/02-ai/
en/03-thesis/
de/…                         the same files in German
templates/en/, templates/de/  literature matrix, AI log, AI declaration, note for a draft
tools/build_site.py          builds site/index.html from en/ and de/, copies templates/ to site/
tools/template.html          page template
tools/check_links.py         checks every web link
tools/check_parity.py        checks that en/ and de/ match (run by the build)
```

## Building the site

Requirements: Python 3 and pandoc 2.9.2.1 (newer pandoc versions are untested).

```bash
python3 tools/build_site.py
```

This writes `site/index.html`, a single page that works offline, and copies `templates/` to `site/templates/`. The build stops if the English and German guides differ in structure or facts (headings, bold labels, list items, table rows, numbers, web addresses or links; see `tools/check_parity.py`), if they differ in number, if the two template folders hold different files, if a guide links to a missing template, or on broken emphasis, wrong quotation marks (German „…“, English "…") or unescaped gender stars. A push to `main` builds and deploys the site through `.github/workflows/pages.yml`.

## Checking links

```bash
python3 tools/check_links.py
```

Checks every web link in `en/`, `de/`, `templates/` and this README (Python standard library only, about 5 seconds). DOIs are checked in the doi.org register. The report lists broken links, links that moved to another site, and links to sites that refuse scripts, which need a check in a browser. The exit code is 1 only if a link is broken. `.github/workflows/links.yml` runs the check on the 1st of each month and shows the report in the run summary.

## Conventions

- Every change is made in both languages in the same commit.
- Each guide has the same layout: summary, when to read it, body, common mistakes, sources with the month they were checked.
- Every cited source is checked to exist and to say what the guide claims.

## Licence

© 2026 Benedikt Schmitz.

The guides in `en/` and `de/` and the templates in `templates/` are licensed under [Creative Commons Attribution 4.0 International (CC BY 4.0)](https://creativecommons.org/licenses/by/4.0/); see [`LICENSE`](LICENSE). You may share and adapt them, also commercially, if you give appropriate credit, link to the licence and indicate if changes were made.

The build tools in `tools/` (the build script and the page template, including its JavaScript) are licensed under the MIT License; see [`tools/LICENSE`](tools/LICENSE).

Suggested credit when you reuse a guide:

> Benedikt Schmitz, "[guide title]", in *How-to guides for early-career scientists* (2026), CC BY 4.0, https://doi.org/10.5281/zenodo.25616141.

This DOI always points to the latest version. To cite a specific version, use its own DOI from the [Zenodo record](https://doi.org/10.5281/zenodo.25616141) (v1.0: 10.5281/zenodo.25616142; v1.1: 10.5281/zenodo.25649938; v1.2: 10.5281/zenodo.25709497).
