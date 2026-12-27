# 2.8 Keep an AI log

> **Deutsch:** [Ein KI-Protokoll führen](../../de/02-ai/08-keep-an-ai-log.md)  
> **Part of:** [AI in research and writing](README.md)

**TL;DR**
- For each AI use in your thesis, note date, tool, purpose, place and how you checked the output.
- The log makes the declaration quick to write and lets you explain your work years later.

**When:** from the first use; go through it when you write the declaration (see [2.4](04-disclosure-and-declarations.md)).

---

**Why a log**

- Declarations ask for tool, version, dates and purpose (for example DCU), and the DFG asks which models were used, for what and to what extent (see [2.4](04-disclosure-and-declarations.md)).
- The EU guidelines also ask you to describe how you checked AI output, and to decide whether prompts, logs and model versions need to be kept to reproduce or assess the work (European Commission 2026, recommendation 2).
- A doctorate takes several years; by the time you write the declaration, the details of how you used a tool in the first year are hard to recall.

**What to record**

| Date | Tool + model/version | Purpose | Where used | Checked how |
|------|----------------------|---------|------------|-------------|
| 2026-12-23 | … | rephrase abstract draft | chapter 1 | compared with original, meaning unchanged |
| 2027-01-10 | … | find bug in fit script | `fit.py`, commit `a1b2c3d` | test with synthetic data |

Template to download: [AI log (CSV)](https://benk3nobi.github.io/science-guides/templates/en/ai-log.csv), with an extra column for where you saved the full prompt and answer.

**How to keep it**

- A spreadsheet or a Markdown file in your project folder, or a section in your lab journal (see [3.15](../03-thesis/15-keeping-a-lab-journal.md)).
- One line per session, written at the time.
- Save prompts and answers in full when they influenced a method, an analysis or the structure of a chapter.

**Common mistakes**

- Starting the log only when you write the declaration.
- Writing "ChatGPT" without model or version.
- Not noting how the output was checked.
- Relying on the tool's chat history, which some services do not keep.

**Sources** (checked December 2026):
- DCU, Guidance on declaring and reporting use of Gen AI tools, version 23/09/2026: https://www.dcu.ie/sites/default/files/registry_access/2026-09/guidance-for-doctoral-students-and-supervisors-on-reporting-use-of-gen-ai_september_2026.pdf
- DFG press release No. 39 (21 September 2023) on generative models: https://www.dfg.de/en/service/press/press-releases/2023/press-release-no-39
- European Commission, ERA Forum (2026). Living guidelines on the responsible use of generative AI in research, 4th version, October 2026: https://research-and-innovation.ec.europa.eu/research-area/industrial-research-and-innovation/artificial-intelligence-ai-science_en

---

← Previous: [2.7 AI for code and data analysis](07-ai-for-code-and-data-analysis.md) · [Overview](README.md) · Next: [2.9 Skills you should not outsource](09-skills-you-should-not-outsource.md) →
