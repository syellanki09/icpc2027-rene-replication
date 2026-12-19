# Replication artifact: evidence in programming language workshops, PPIG and PLATEAU 2024-2025

Artifact for "Twelve Years Later: An AI-Assisted Replication Study of Evidence Quality and Classification
Reliability in Programming Language Design" (S. K. Yellanki and N. K. Birudurath, ICPC 2027 ReNE track, submitted).
It replicates Stefik et al., ICPC 2014 (DOI 10.1145/2597008.2597154) on 42 PPIG and PLATEAU papers
from 2024 and 2025.

**Who coded:** no human coded the corpus. Two independent AI coding passes (A and B) and an AI
adjudication pass were run as separate agent sessions of Anthropic's Claude in Claude Code on
19 December 2026. Agreement between the passes is agreement between AI runs, not human inter-rater
reliability. Human validation is pending.

## Contents
| Path | What it is |
|---|---|
| `protocol/coding-manual.md` | Coding manual v1.1 (fields F1-F9), built from the published 2014 paper only; rules tagged [2014] or [new] |
| `protocol/inclusion-exclusion.md` | Corpus rules and exclusion codes |
| `data/included-papers.csv` | The frozen corpus of 42 papers with source URLs |
| `data/excluded-papers.csv` | The 29 excluded listing items with reasons |
| `coding/prompts/` | Exact instructions given to the coders (`common.md` + `webfetch.md` for PPIG, `viewer.md` for PLATEAU), the adjudicator (`adjudicate.md`), each batch's paper order, and the adjudication inputs |
| `coding/passA/`, `coding/passB/` | One JSON line per paper per pass: every code with page/section evidence and a one-line paraphrased rationale |
| `coding/adjudication/` | AI adjudication of every field on which the passes differed |
| `scripts/analyze.py` | Computes every number in the paper |
| `results/` | Script output: `agreement.csv` (Table II), `results_by_venue.csv` (Table III), `agreement_by_venue.csv`, `adjudication_summary.csv`, `design_categories.csv`, `final_codes.csv`, `disagreements.json` |

## Reproduce the numbers
```
python3 scripts/analyze.py coding data/included-papers.csv results
```
Python 3 standard library only.

## How the papers were read
Shell downloads from both archives were blocked in the computing environment. PPIG PDFs were read
through a web-fetch tool in which a helper model answers questions about the document (no verbatim
text). PLATEAU PDFs (CMU KiltHub) were read page by page as text in the Google Docs viewer in a cloud
browser, with screenshots where the text layer failed. Pages not read are logged in each record's
`notes`.

## Not included
The papers themselves (get them from https://ppig.org/papers/ and the PLATEAU collections on
https://kilthub.cmu.edu/) and the 2014 paper. Evidence strings are short paraphrases, not quotations.

## License
Data and documentation: CC BY 4.0. Code: MIT.
