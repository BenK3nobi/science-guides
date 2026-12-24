# 2.7 AI for code and data analysis

> **Deutsch:** [KI für Code und Datenauswertung](../../de/02-ai/07-ai-for-code-and-data-analysis.md)  
> **Part of:** [AI in research and writing](README.md)

**TL;DR**
- Use AI-written code only when you understand it and have tested it on cases with known answers.
- Every result in your thesis must be reproducible without the AI tool.

**When:** from your first analysis script; check again before a figure goes into a paper or the thesis.

---

**Understand before you use**

You must be able to explain every line that produced a result, for example in your defence. Ask the tool to explain code it wrote, then check the explanation against the documentation.

**Test**

- Run the code on cases where you know the answer: an analytical solution, a simple limit, synthetic data with known parameters.
- Compare with an independent implementation or a calculation by hand.
- Try edge cases: empty input, a single value, values at the extremes of your range.

**Be wary of your own confidence**

In a study of security tasks, participants with an AI assistant wrote significantly less secure code than those without one, and were more likely to believe their code was secure (Perry et al. 2023). Analysis code carries the same risk: it can run without errors and still compute the wrong thing.

**Check suggested libraries**

AI tools sometimes suggest packages or functions that do not exist, or old versions. Check that a library exists and is maintained, and test it before you rely on it (Wilson et al. 2017).

**Version control and records**

- Keep your code in git (see [3.9](../03-thesis/09-tools.md)) and note AI-assisted parts in the commit message or your AI log (see [2.8](08-keep-an-ai-log.md)).
- The same prompt can give different code next time (European Commission 2026, recommendation 2). The code you ran is the record, so archive the version that produced your figures together with the data (see [3.16](../03-thesis/16-research-data-management-and-fair.md)).

**Data**

Never let AI create, alter or "correct" data; the EU guidelines name this explicitly as something researchers do not do (European Commission 2026). AI may suggest an analysis; you decide on it and justify it. Unpublished data belong only in tools your institution approves (see [2.6](06-data-protection-and-confidentiality.md)).

**Common mistakes**

- Copying code you cannot explain.
- Testing only on the data you want to analyse.
- Installing a package the AI suggested without checking it.
- No record of which code version produced which figure.

**Sources** (checked December 2026):
- Perry N., Srivastava M., Kumar D., Boneh D. (2023). Do users write more insecure code with AI assistants? Proceedings of ACM CCS '23: 2785–2799. https://doi.org/10.1145/3576915.3623157
- Wilson G. et al. (2017). Good enough practices in scientific computing. PLOS Comput Biol 13(6): e1005510. https://doi.org/10.1371/journal.pcbi.1005510
- European Commission, ERA Forum (2026). Living guidelines on the responsible use of generative AI in research, 4th version, October 2026: https://research-and-innovation.ec.europa.eu/research-area/industrial-research-and-innovation/artificial-intelligence-ai-science_en

---

← Previous: [2.6 Data protection and confidentiality](06-data-protection-and-confidentiality.md) · [Overview](README.md) · Next: [2.8 Keep an AI log](08-keep-an-ai-log.md) →
