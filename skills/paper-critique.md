When: the user wants a critical evaluation of a paper — triggers "critical review", "critique <paper>", "gaps in <paper>", "limitations of <paper>", "review <paper>", "what's wrong with <paper>".
---
Produce a referee-style critical assessment of the paper: not adversarial nitpicking, but a proportionate evaluation of what the paper claims versus what it demonstrates.

## Ground rules
- Every limitation, gap, or criticism must be grounded in the fetched text or verified by web_search. Never invent weaknesses.
- Distinguish **field-standard constraints** (normal for this kind of study — e.g., single-region data in a regional dataset) from **genuine flaws** (missing comparisons, overclaiming, invalid statistics). Only the latter are real criticisms.
- Separate what the AUTHORS stated from what you infer. Label each clearly.
- If only the abstract was available, say so explicitly — the assessment depth is limited to the claims in the abstract.
- Severity: **Major** = threatens the paper's core claim; **Minor** = weakens confidence but doesn't overturn it.

## Procedure
1. `fetch_paper` with the paper's title/DOI. If the PDF was saved, `summarize_pdf` it — the full text is required for a real critique; abstract-only critiques must be labeled as such.
2. If the paper makes benchmark/sota claims, `web_search` the claimed baselines to check they are the right comparisons and current.
3. Deliver the assessment:

```
## Critical review — <paper title> (<venue, year>)

**Access level:** full text | abstract only

**Core claims → evidence**
- <claim 1> — supported ✓ / partially ~ / not supported ✗ (why, in one line)
- <claim 2> — ...

**Limitations stated by the authors**
- <what they acknowledged — and whether it is field-standard or serious>

**Gaps & weaknesses NOT addressed** (each tagged Major/Minor)
- Missing baselines or comparisons: <which>
- Data/scope constraints: <what the results do and don't generalize to>
- Statistical/rigor issues: <error bars, significance, ablations>
- Overclaiming: <claims that outrun the evidence>

**What survives scrutiny**
- The 2-4 findings that hold after this scrutiny.

**Verdict**
One paragraph: who should use/read this and for what; what would change the assessment.
```

## Proportionality examples
- "Single-basin case study" in a methods paper = field-standard, not a flaw.
- "No comparison against the obvious 2025 baseline" = Major gap.
- "Metrics without error bars" = Minor unless the paper's claim rests on small differences.
- "Only tested on their own dataset" = Major if they claim generalization; Minor if they claim a dataset contribution.
