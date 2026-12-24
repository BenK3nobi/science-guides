# 3.16 Research data management and FAIR

> **Deutsch:** [Forschungsdatenmanagement und FAIR](../../de/03-thesis/16-research-data-management-and-fair.md)  
> **Part of:** [Writing a good thesis](README.md)

**TL;DR**
- Write a one-page data management plan in your first months and keep it up to date.
- Put the data behind your thesis and papers in a repository with a DOI, a README and a licence.

**When:** months 1–6 for the plan; update it when the project changes and before you leave.

---

**What research data management means for you**

Research data management (RDM) covers everything you do with data from planning to archiving: collecting, naming, storing, documenting, analysing, sharing and keeping them. Done from the start, it saves you time when you write your thesis and lets you answer "how did you get this number?" years later. A doctorate in mathematics or the natural sciences in Germany takes 4.6 years on average (BuWiK 2025), long enough for laptops, storage systems and colleagues to change.

**The FAIR principles in brief**

The FAIR principles (Wilkinson et al. 2016) describe how data should be prepared so that people and also machines can find and reuse them. The principles themselves name 15 points; in practice:

| Letter | Meaning | What you do |
|--------|---------|-------------|
| F Findable | Data have a persistent identifier and rich metadata, and are registered in a searchable resource | Deposit in a repository that gives a DOI; write a clear title, description and keywords |
| A Accessible | Data can be retrieved by their identifier using an open, standard protocol; metadata stay available even if the data are gone | Use a repository rather than "available on request"; access can be restricted where needed |
| I Interoperable | Data use shared formats, vocabularies and references to other data | Prefer open, documented formats (CSV, HDF5, NeXus, FITS); state units; link to related papers and datasets |
| R Reusable | Data are well described, with a clear licence, provenance and community standards | Add a README, the licence (e.g. CC BY 4.0 or CC0), how the data were produced and which code processed them |

FAIR does not mean open. Data can be FAIR and still restricted, for example personal or confidential data. Horizon Europe puts it as "as open as possible, as closed as necessary".

**A data management plan (DMP) in one page**

Do it even if your funder does not ask for one. Answer:

1. Which data will you produce or reuse (type, format, rough size)?
2. How will you name files and folders, and how will you document them (lab journal, README, metadata)?
3. Where are the data stored during the project, and how are they backed up (at least two copies, one not on your laptop)?
4. Are there legal or ethical limits (personal data, contracts with industry, export control)?
5. Which data will you publish, where, and under which licence?
6. Where are the data kept after you leave, and who is responsible for them? The DFG Code expects data behind published results to be kept, generally for ten years (guideline 17, see [3.14](14-good-research-practice.md)).

Tools such as RDMO (Research Data Management Organiser), which many German universities run, guide you through these questions. Funders have their own requirements: the DFG expects proposals to describe how research data will be handled and offers a checklist for this; Horizon Europe makes a DMP mandatory for projects that generate or reuse data. Check what your project's funder asks for.

**Day-to-day practice**

- File names: date in ISO format first, then content, no spaces: `2026-12-03_sampleA_xrd_scan01.h5`.
- Folder structure: separate raw data (never edited), processed data, code and figures. Raw data are read-only.
- Documentation: a README per dataset with who, what, when, how, units and column meanings; link from your lab journal (see [3.15](15-keeping-a-lab-journal.md)).
- Backups: follow the 3-2-1 idea (three copies, two media, one off-site) or use your institution's managed storage, which is usually backed up for you.
- Code with data: version your analysis code with git (see [3.9](09-tools.md)) and archive the version that produced your figures together with the data.
- Personal data: follow the GDPR and your institution's rules; ask your data protection officer early (see [2.6](../02-ai/06-data-protection-and-confidentiality.md)).

**Where to publish data**

- Discipline-specific repositories first, because your community looks there. Find them in re3data.org, a registry of research data repositories (more than 3,500 listed as of December 2026).
- Institutional repository of your university, often with long-term storage and a DOI.
- Generic repositories such as Zenodo (run by CERN and OpenAIRE, every record gets a DOI; default quota 50 GB per record as of December 2026).
- Cite your own dataset in the thesis and papers with its DOI, and cite others' datasets like papers.

**Help in Germany**

- Your university library or RDM office: many universities have one, with consultations and storage services.
- forschungsdaten.info: German-language information portal on RDM, run by the Baden-Württemberg initiative bwFDM.
- NFDI (Nationale Forschungsdateninfrastruktur): 26 consortia building discipline-specific data services. For physics, for example FAIRmat (condensed-matter physics and chemical physics of solids), PUNCH4NFDI (particle, astroparticle, hadron and nuclear physics, astronomy) and DAPHNE4NFDI (photon and neutron experiments). Check their websites for standards and tools in your field.

**Common mistakes**

- Data only on a laptop or a personal cloud account.
- "Final_v2_new.xlsx": file names that say nothing about content or version.
- Processed data kept, raw data deleted.
- Data published without README or licence, so nobody can legally or practically reuse them.
- Leaving the group without handing over data, code and documentation.

**Sources** (checked December 2026):
- Konsortium BuWiK (2025). BuWiK 2025. Bundesbericht Wissenschaftlerinnen und Wissenschaftler in einer frühen Karrierephase. Bielefeld: wbv, p. 154 (Nacaps data, doctorates completed 2018–2022). https://doi.org/10.25656/01:33111
- Wilkinson M. D. et al. (2016). The FAIR Guiding Principles for scientific data management and stewardship. Scientific Data 3: 160018. https://doi.org/10.1038/sdata.2016.18 (open access: https://pmc.ncbi.nlm.nih.gov/articles/PMC4792175/)
- GO FAIR Foundation, FAIR principles: https://www.gofair.foundation/fair-principles/
- DFG, handling of research data: https://www.dfg.de/en/basics-topics/digital-topics/research-data
- European Commission, Horizon Europe Programme Guide (version 5.1, 15 September 2025), section on open science and data management plans: https://ec.europa.eu/info/funding-tenders/opportunities/docs/2021-2027/horizon/guidance/programme-guide_horizon_en.pdf
- Science Europe (2021). Practical Guide to the International Alignment of Research Data Management, extended edition: https://www.scienceeurope.org/our-resources/practical-guide-to-the-international-alignment-of-research-data-management/
- RDMO: https://rdmorganiser.github.io/
- re3data.org: https://www.re3data.org/
- Zenodo: https://zenodo.org/
- forschungsdaten.info: https://forschungsdaten.info/
- NFDI: https://www.nfdi.de/ ; FAIRmat: https://www.fairmat-nfdi.eu/ ; PUNCH4NFDI: https://www.punch4nfdi.de/ ; DAPHNE4NFDI: https://www.daphne4nfdi.de/

---

← Previous: [3.15 Keeping a lab journal](15-keeping-a-lab-journal.md) · [Overview](README.md) · Next: [3.17 Open science, preprints and ORCID](17-open-science-preprints-and-orcid.md) →
