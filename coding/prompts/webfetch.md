## How to read the papers (WebFetch)
Each paper is a PDF on ppig.org. Shell downloads are blocked; use the WebFetch tool on the PDF URL.
WebFetch answers a prompt using a helper model and refuses to return verbatim text, so ask specific
structured questions. Make at least two WebFetch calls per paper, e.g.:
1. "List every page number of this PDF (count all pages, including references). For each page, say in a
   few words what it contains (intro, related work, method, participants, results data, discussion,
   references, appendix, figures/tables, grammar/formal rules, proofs). State the total page count."
2. "Did the authors collect data from people (who, how many, how: survey, interviews, think-aloud,
   experiment)? Are there two or more groups or conditions; was assignment random; is attrition/dropout
   reported (numbers); is baseline equivalence reported statistically? Are quantitative results reported
   (counts, statistics, charts)? Are qualitative data reported (quotes, themes, observations)? Does it
   contain a grammar, formal semantics, typing/inference rules, theorems or proofs? Give page numbers."
Add follow-up questions as needed to code every field. Page numbers = PDF page order (1 = first page).
