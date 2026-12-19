# Coding manual

Version 1.1 (pre-pilot), 2026-12-11. Built from Stefik et al., ICPC 2014, Table 1 (p. 225),
Sec. 3.1-3.3 (pp. 225-228) and Table 2 (p. 227). Page numbers are 2014 proceedings pages.

Only the published 2014 paper is used. Unpublished 2014 materials (the "Literature Codes R1"
specification and coded data) are not used or requested.

Each rule is tagged:
- **[2014]** taken from the 2014 paper (page and section given);
- **[new]** added here where the 2014 paper is silent. Every [new] rule is a replication decision
  and is listed in documentation/research-decisions.md. The 2014 "Literature Codes R1" specification
  (p. 227) was not published and is not used here, so [new] rules may differ from what the
  2014 team did.

## General procedure

1. Rate each paper alone, in the order on your sheet, without looking at any other slot's sheet. **[new]**
2. Read the whole paper once before coding. Then code fields F1 to F9 in order. **[new]**
3. For every field record: the value; the page (number printed in the PDF footer); the section
   heading; and one line of rationale. "None found" is a valid rationale for a 0. **[new]**
4. Apply the lenient standard of 2014 wherever it is stated (F1, F2, F3, F6). **[2014, p. 225]**
5. If two values seem equally right, apply the tie-break given for that field, then add the field
   to `confidence_low_fields`. Never leave a field blank. **[new]**
6. Code only from the paper's text, figures and tables. Do not use what you know about the
   authors or their other work. **[new]**

## F0. Title, Authors, Conference, Year **[2014, Table 1]**

Pre-filled from data/included-papers.csv. Correct them only if the PDF differs, and note it.

## F1. Has Human Study (1/0)

- Definition: the paper included a study that involved humans. **[2014, Table 1]**
- Lenient: count it even if it is a work in progress or a highly informal pilot. **[2014, p. 225]**
- Code 1 when the paper reports data that the authors collected from people (participants,
  users, students, developers, interviewees, survey respondents), however small. **[new]**
- Code 0 for: studies of code, repositories or logs with no people as participants; tool
  descriptions with no evaluation; position papers; a planned study with no data yet. **[new]**
- Tie-break: if people took part but the paper reports no observation of them at all, code 0. **[new]**
- Edge cases to log: a single author trying their own tool (code 0 unless reported as a study);
  analysis of public forum posts written by people (code 1 only if the paper treats the posts as
  data from human participants; log as edge case). **[new]**

## F2. Quantitative Evidence (1/0)

- Definition: some form of quantitative evidence, e.g. graphs, statistics. **[2014, Table 1]**
- Lenient: count it even if the data is weak. **[2014, p. 225]**
- Code 1 for any reported count, percentage, measure, statistic or chart of collected data,
  from people or from artefacts. **[new]** (Table 1 does not limit F2 to human studies.)
- Code 0 for numbers that only describe the tool or setup (e.g. "the tool has 3 views"). **[new]**

## F3. Qualitative Evidence (1/0)

- Definition: some form of qualitative evidence, e.g. descriptions of interviews. **[2014, Table 1]**
- Lenient: count it even if the data is weak. **[2014, p. 225]**
- 2014 found this the hardest line to draw (anecdote vs qualitative research, kappa 0.507;
  pp. 228-229) and defined it broadly on purpose (p. 229).
- Code 1 when the paper reports non-numeric data collected from people or artefacts and presents
  it as data: quotes, observation notes, themes, open-ended responses, coded excerpts. **[new]**
- Code 0 for the authors' own opinions or experiences presented as motivation, and for
  hypothetical usage scenarios. **[new]**
- Tie-break: if the authors call it a study, interview, observation or case study and report at
  least one participant response, code 1 (follows the broad 2014 definition, p. 229). **[new]**

## F4. Programming Language Design Category

Legal values 0-10, 13, 14 (Table 2, p. 227). A paper may get several codes. **[2014, p. 225]**
Record all applicable codes in `design_codes`, and the single best fit in `design_primary`. **[new]**

| ID | Name | 2014 description (Table 2, p. 227, paraphrased) |
|---|---|---|
| 0 | Not Relevant | Not relevant to programming language design (e.g. programmer self-efficacy, anecdotal essays) |
| 1 | Type Systems | Alternative type systems (static vs dynamic, generics) |
| 2 | Syntax, Notation, and Abstraction | Alternative syntactic constructs or abstractions |
| 3 | Inheritance | Inheritance or alternative designs |
| 4 | API Design | Alternative APIs or design patterns |
| 5 | Functions | Calling or creating functions (closures, parameter passing) |
| 6 | Formal Methods | Verification techniques or language formalisms |
| 7 | Concurrency | Computing in parallel |
| 8 | Representations | Visual, tactile or auditory representations of programming |
| 9 | Education | Use of languages in the classroom |
| 10 | Program Comprehension | How humans understand programming artefacts |
| 13 | Programming Support | Impact of productivity tools (completion, highlighting, debugging) |
| 14 | Language Comparison | Languages compared as a whole |

Decision rules from Sec. 3.1.1 (pp. 225-226) **[2014]**:
- **2** covers anything related "in any way" to syntax, notation or abstraction mechanisms
  (e.g. OO vs functional), because the cause of an effect is often unclear.
- **8 vs 9**: 8 when the focus is a non-text tool or representation itself; 9 when the focus is
  classroom outcomes (grades, test scores, self-efficacy). A paper can be both.
- **10**: claims about human comprehension backed by empirical evidence, without controlling for
  particular language features. If a study controls a feature (e.g. closures vs none), code the
  feature's category (here 5) instead.
- **13**: studies of tool support for a language, not of the language itself.
- **14**: human factors of a language as a whole; a study that controls for syntax differences
  between languages is 2, not 14.

Added rules **[new]**:
- Code by what the paper studies or proposes, not by the venue or keywords.
- `design_primary` tie-break: prefer a code in 1-7 or 14 over 8-13 only when the paper's main
  claim is about that language feature; otherwise take the code that matches the main claim.
- AI-assisted programming tools (LLM assistants) are 13 unless the paper studies a language or
  notation for prompting, which is 2. Log each such paper as an edge case, since 2014 had none.
- Domain-specific language design papers: code by the feature studied (often 2); add 8 if the
  notation is visual.
- 0 only when no category applies at all.

Derived field (computed by script, not rated) **[2014, p. 228]**: `design_simple` = 1 if any
code is in 1-7 or 14, else 0. Kappa will be reported on `design_primary` and on `design_simple`.
How 2014 handled multiple codes in its kappa is not stated; this is a [new] choice.

## F5. Number of Pages

- The number of pages in the paper, excluding blank pages; integer > 0. **[2014, Table 1]**
- Count every non-blank page of the archived PDF, including references and appendices. **[new]**
- Do not count a cover page added by the archive (e.g. a KiltHub cover sheet). **[new]**

## F6. Number of Empirical Pages

- Pages with some empirical data; integer at most F5. **[2014, Table 1]**
- Includes methodological information, data, observations, interview responses, visualizations
  or other information relevant to a study. **[2014, p. 225]**
- Lenient: a page counts if it is at least arguably relevant to the study (upper bound). **[2014, p. 225]**
- A page counts once however much study content it holds. Reference-only pages do not count.
  If F1 = 0 and F2 = 0 and F3 = 0, F6 = 0. **[new]**
- List the counted pages in `num_empirical_pages_page` (e.g. "4-9, 11"). **[new]**

## F7. Formal Description (1/0)

- The paper includes some kind of grammar or mathematics related to programming languages,
  e.g. a context-free grammar. **[2014, Table 1; p. 225]**
- Code 1 also for formal semantics, typing rules or inference rules. Code 0 for code listings,
  pseudo-code or statistical formulas alone. **[new]**

## F8. Formal Reasoning (1/0)

- The paper includes formal proofs or mathematical deductions. **[2014, Table 1; p. 225]**
- Code 1 for a stated theorem, lemma or proof (sketches count). Code 0 for statistical tests. **[new]**

## F9. What Works Clearinghouse (0/1/2)

**[2014, Sec. 3.1.2, pp. 226-227]**, applying WWC Handbook v2.1:
- 2 = Meets Evidence Standards: randomization, acceptable attrition, control group.
- 1 = Meets Evidence Standards with Reservations: e.g. no randomization but equivalence shown
  statistically, or high or unequal attrition.
- 0 = Does Not Meet Evidence Standards.
- Randomization needs two or more groups and random assignment to groups.
- Attrition of 50% or more is a grey area; 60% or more is high and caps the code at 1;
  unequal attrition between groups past the WWC threshold also caps it at 1.
- Without randomization, or with failed attrition, equivalence must be shown in statistical
  terms; words alone do not count. Otherwise 0.
- No control group (or similar scientific control) means 0.

Fill the four helper fields first, then derive F9 **[new]**:

| Groups ≥ 2 | Random assignment | Attrition | Equivalence shown | F9 |
|---|---|---|---|---|
| no / NA | any | any | any | 0 |
| yes | yes | low | any | 2 |
| yes | yes | grey, high or unequal | yes | 1 |
| yes | yes | grey, high or unequal | no | 0 |
| yes | no or not reported | any | yes | 1 |
| yes | no or not reported | any | no | 0 |

- Not reported (NR) is treated as not met, the stricter reading. **[new]** 2014 notes raters had
  to decide case by case when reporting was sparse (p. 228); this rule removes that choice.
- Attrition NR with random assignment: treat as low, and log the paper. **[new]**
- Within-subjects designs with counterbalanced order: count as two groups with random
  assignment only if the order assignment is stated as random. **[new]**
- If F1 = 0, F9 = 0 with rationale "no human study". **[new]**
- Attrition thresholds: use the 2014 description (50% or more grey area, 60% or more high,
  unequal attrition caps at 1; p. 226). **[2014]** Note: the WWC v2.1 handbook itself does not set
  50% or 60% cutoffs. It judges overall and differential attrition together against a boundary
  (acceptable bias of 0.05 SD, optimistic or conservative assumptions chosen per topic area),
  shown only as a figure (handbook pp. 13-15); 60% appears only as a worked example (Appendix A,
  p. 33). This manual keeps the 2014 reading for fidelity to the original study. **[new]**
- Mark `attrition decided F9` in `rater_notes` whenever the attrition row changes the code, so
  results can be reported under both readings. **[new]**
- Equivalence "shown statistically": the reported baseline difference is under 0.25 SD, and if it
  is over 0.05 SD the analysis adjusts for it (e.g. regression adjustment, ANCOVA)
  (WWC v2.1 handbook p. 15). Code 1 only when the paper reports enough to check this. **[new]**
- Studies with no comparison group fail the WWC eligibility screen (handbook p. 10), which this
  manual codes as 0, as 2014 did (p. 227). **[2014]**
- Quasi-experimental designs can reach at most 1 (handbook p. 12), matching 2014 (p. 226). **[2014]**

Derived (by script) **[2014, p. 228]**: `wwc_simple` = 0 if F9 = 0, else 1.
Venue score **[2014, p. 228]**: WWC^c = Σ F9 / 2N.

## Worked example

To be added after the pilot, using one pilot paper with both slots' codes and the adjudicated
value. **[new]**

## Change log

| Version | Date | Change | Reason |
|---|---|---|---|
| 1.0 | 2026-12-11 | First draft from the 2014 paper | |
| 1.1 | 2026-12-11 | F9 checked against WWC handbook v2.1; equivalence thresholds added; attrition flag added | Handbook sets no 50/60% cutoffs |
