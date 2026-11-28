# Bounded novelty audit — refreshed 29 November 2026 (UTC+8)

## Supported status

The retrieved arXiv v2 and author-hosted draft still label the exact squared-gcd
six-value statement as Conjecture 4.2. The successfully retrieved arXiv history
lists v1 (18 May 2026) and v2 (27 May 2026). The author's current publication list places the exact paper under **SUBMITTED PAPERS**
and lists it as submitted to the Fibonacci Quarterly; it is not marked accepted or
to appear there. An earlier reading conflated it with a different item in the
preceding accepted/to-appear list. See the corrected [publication-status audit](../../audit/priority/PRIORITY_REFRESH.md).

A fresh independent agent issued 18 targeted searches by identifier, title,
authors, conjecture number, exact expressions, venue, and possible later version.
No independently authored exact later proof or refutation was located in those
results. This project's own repository was excluded as independent prior art.

Full web queries, primary URLs, retrieval limits, and dates:
[PRIORITY_REFRESH.md](../../audit/priority/PRIORITY_REFRESH.md).

A separate GitHub-first public-repository sweep on 29 November 2026 found no independent exact proof or refutation repository. The only direct code-search hit was an August 2026 theorem catalogue entry that labels the exact claim `open` and says no complete proof was supplied. Its search log and limitations are recorded in [GITHUB_PUBLIC_REPO_SWEEP.md](../../audit/priority/GITHUB_PUBLIC_REPO_SWEEP.md).

## Attribution and proposed contribution

Remark 4.1 of the original paper already proves k is in {3,4,6} using Vieta
descent. Theorem 1.2 treats the related +1 equation. These are known results
and are credited. Re-formalizing them does not make them new contributions.

The proposed contribution is a proof of the precise +2 normalized-gcd
classification, using primitive normalization, the divisibility bound
T divides 2(k+2), and congruences. A complete Lean proof now verifies the encoded
source statement, including all three per-k clauses and attainment. This
verification does not certify that the argument or result is original.

## Limits

The search is not an exhaustive MathSciNet, zbMATH, journal, seminar, email,
equivalent-formulation, or unpublished-work audit. Unversioned arXiv retrieval
failed through the search tool; the version history claim is confined to the
successfully retrieved primary page. An unindexed or more general prior proof
may exist. No author was contacted. No worldwide priority claim is made.

The original authors' mentoring and AI context is preserved in the detailed
report. Human review of source alignment, attribution, and priority remains
appropriate before describing this as a new research resolution.

## Fresh full-web and GitHub-first check (29 November 2026, UTC+8)

The exact source was re-opened in its official arXiv HTML version: [arXiv:2605.19083v2, Section 4.1–4.3](https://arxiv.org/html/2605.19083v2). The page identifies v2 as the 27 May 2026 revision and prints Conjecture 4.2 verbatim at Section 4.3: for positive integers satisfying `(a+2)/b+(b+2)/a=k`, the value `2(a+b)/gcd(a,b)^2` belongs to `{1,2,3,4,5,8}`, with the stated per-k refinements. The same page explicitly presents it as a conjecture, following Remark 4.1's already-known Vieta descent that restricts k to 3,4,6.

### GitHub-first exact searches

Queries included the arXiv identifier `2605.19083`, the exact paper title, `Conjecture 4.2` with the author surname, the normalized expression `2(a+b)/gcd(a,b)^2`, and issue searches for the paper identifier/title. No exact proof/refutation repository, Lean file, PR, or issue was found. The only relevant GitHub hits were a bibliography entry citing the arXiv paper and an RSS archive reproducing the abstract. Generic gcd/algebra matches were unrelated and discarded.

### Broader public-paper scan

Exact web searches for the normalized statistic, the `r=2` Vieta equation, and the per-k value sets returned the source paper and mirrors/summaries of that same paper, but no separate paper claiming the six-value result. This is a bounded search, not a comprehensive MathSciNet/zbMATH review. It does not exclude an equivalent formulation, an unindexed preprint, seminar work, or unpublished proof.

### Decision

The candidate remains viable as a proposed proof of a published conjecture, with a complete Lean compilation record already archived. The source's Vieta descent is not new; the submitted proof's substantive step is the primitive divisibility bound and residue classification. No global priority claim is justified yet. Before public promotion, compare against a systematic journal/database search and consider asking the authors whether they know of an unpublished resolution. No author contact has been made.
