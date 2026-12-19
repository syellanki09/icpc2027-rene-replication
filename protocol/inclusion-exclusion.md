# Corpus inclusion and exclusion rules

Version 1.0, written 2026-12-11, before any paper was rated. Any later change is logged in
documentation/research-decisions.md with its date and reason.

## Sampling frame

- PPIG annual workshop, 2024 (35th) and 2025 (36th): every entry on ppig.org/papers for those years.
- PLATEAU workshop, 2024 (14th) and 2025 (15th): every slot on the official program pages
  (2024.plateau-workshop.org/program, 2025.plateau-workshop.org/program), checked against the
  KiltHub (Carnegie Mellon) PLATEAU collections for those years.
- 2026 editions are listed separately in data/corpus-metadata-2026.csv. They are outside the
  main window and are used only for the pilot.

The frame is the complete listing of each venue, not a search. No paper was chosen or dropped
by topic, method, authors or expected findings. The rules below look only at what kind of
item it is and whether the venue itself published its full text.

## Inclusion rule

An item is included when both hold:

1. **I1, research contribution.** It is a paper presented in the research programme
   (a talk, paper, short paper or workshop paper), not a keynote, demo, panel or other slot.
2. **I2, venue-archived full text.** The venue's own archive publishes its full text openly:
   a PDF under ppig.org/files for PPIG, or an item in the KiltHub PLATEAU collection for that year.

Rationale for I2: the 2014 study coded the PPIG papers "the workshop organizers provide online"
(Stefik et al. 2014, p. 224, Sec. 1; restated as a threat on p. 230, Sec. 3.6). Using the venue's
own archive keeps the same rule, gives every reader the same text, and avoids author preprints
that may differ from what was presented.

## Exclusion codes

| Code | Meaning | Count (2024-2025) |
|---|---|---|
| E1 | Keynote, doctoral keynote or keynote abstract | 6 |
| E2 | No full text in the venue's own archive (abstract only on ppig.org, or not deposited in KiltHub) | 18 |
| E3 | Labelled by the venue as a demo or demo abstract | 1 |
| E4 | Programme slot that is not a paper (feedback session, panel, community session) | 4 |

Every excluded item, its code, and the evidence for the code is in data/excluded-papers.csv.

## Flagged but included

- PPIG24-jain (2 pages, no type label): included under I1 and I2; flagged as short.
- PPIG25-beckmann (labelled "Workshop" in the programme): included, since it is a workshop paper
  with full text; flagged for the type sensitivity check below.
- PLAT24-tsl: the KiltHub item by the same first author carries a different title from the
  program. Matched by first author and session; check the PDF before rating.

## Result

| Venue | Year | Listed items | Included | Excluded |
|---|---|---|---|---|
| PPIG | 2024 | 19 | 17 | 2 (E1 1, E3 1) |
| PPIG | 2025 | 16 | 9 | 7 (E1 4, E2 2, E4 1) |
| PLATEAU | 2024 | 22 | 9 | 13 (E2 11, E4 2) |
| PLATEAU | 2025 | 14 | 7 | 7 (E1 1, E2 5, E4 1) |
| **Total** | | **71** | **42** | **29** |

PPIG 2025 has 15 entries on ppig.org plus the Industry Panel from the proceedings programme.
Corpus frozen as data/included-papers.csv (42 rows) on 2026-12-11.

## Planned sensitivity checks

1. **E2 exposure.** 16 of 32 PLATEAU talks have no archived full text. Report this as a
   coverage limit. Where an author preprint exists, it is not rated in the main analysis.
2. **Type.** Repeat descriptive results without PPIG25-beckmann and PPIG24-jain.

## Pilot pool

Pilot papers come from PPIG 2026 so that no corpus paper is used up in training.
Method: the 28 PPIG 2026 slugs are sorted alphabetically and shuffled with
Python random.Random(20261211); the order is walked and the rules above are applied;
eligible items are taken in order up to 10, stopping early at the first item the rules
do not cover. The walk gave 9 papers (data/pilot-papers.csv). It skipped one abstract-only
item (E2) and one demo (E3), and stopped at a doctoral consortium paper, a type with no
counterpart in 2024-2025. Script: scripts/build_2026_and_pilot.py.
