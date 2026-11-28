# GitHub public-repository prior-art sweep

**Checked:** 29 November 2026 (UTC+8)  
**Target:** Miller–Nikolakopoulos–Srinivasan, arXiv:2605.19083v2, Conjecture 4.2:
`(a+2)/b + (b+2)/a = k`, with
`T = 2(a+b)/gcd(a,b)^2` and the six-value, per-`k` classification.

## Result

**No independently authored GitHub repository containing a proof or refutation of this exact statement was located in this bounded search.**

One direct catalogue hit exists:
- Repository: [weiyangzen/awesome_theorems](https://github.com/weiyangzen/awesome_theorems)
- Claim ID: `S5-CLM-00006578`
- [Catalogue entry](https://github.com/weiyangzen/awesome_theorems/blob/32e5f75412a804463a0b0c6fff1362d4ab5275b3/Docs/catalog/v5/curation/oeis_v5_5/v1/support/parent-strict-compact.tsv)
- [Curation record](https://github.com/weiyangzen/awesome_theorems/blob/32e5f75412a804463a0b0c6fff1362d4ab5275b3/Docs/catalog/v5/curation/reviews/review-d.jsonl)

The curation record classifies it as `author_labeled`, `truth_apt`, `open`, with the note: “A standalone author-labeled proposition; the supplied evidence reports no complete proof of the full statement.” This is a catalogue record, not a proof. Its repository had only the `main` branch, no matching issue or PR, and its last push was 24 August 2026 (repository metadata checked 29 November). Its status is useful historical evidence, not a current authoritative mathematical determination.

## Search methods and exact queries

The following query families were sent to GitHub's public code/file search:
- `"2605.19083"`
- `"S5-CLM-00006578"`
- `"2(a+b)/gcd(a,b)^2"`
- `"Fibonacci Numbers and Vieta Jumping for a Rational Diophantine Equation"`
- `"(a+2)/b" "(b+2)/a"`
- `"a^2+b^2+2a+2b" "kab"`
- `"a^2 + b^2 + 2a + 2b = kab"`
- `"kxy-x^2-y^2"`
- `"T divides 2(k+2)"`
- `"2(k+2)xy" "gcd"`
- `"normalized-gcd classification" Fibonacci`
- `"2(a+b)" "square of the gcd" Vieta`

Additional GitHub repository searches:
- `"Fibonacci Numbers and Vieta Jumping"`
- `"2605.19083"`
- `"Miller Nikolakopoulos Srinivasan"`
- `"Diophantine Vieta Jumping gcd"`
- `"Conjecture 4.2 number theory proof"`

Issue, pull-request, and commit searches used the arXiv identifier, claim ID, exact statistic, and title. No relevant independently authored proof/refutation issue, PR, commit, or repository was returned. Exact-equation and key-divisibility searches likewise returned no relevant proof code.

### Related but non-matching GitHub material

[Hakkush-07/bariz](https://github.com/Hakkush-07/bariz) contains an archived Art of Problem Solving discussion from September 2020. It solves the different `+1` equation
`(a+1)/b + (b+1)/a = k`, including its `(a+b)/gcd(a,b)^2` values. A later comment proposes an unproved generalization with a parameter replacing the 1s. This is relevant background for Vieta descent and gcd recurrences, but it is not the `r=2` target and does not solve Conjecture 4.2.

## Interpretation and limitations

- A GitHub search hit is not proof: the only exact catalogue hit records the claim as open and provides no proof artifact.
- No proof/refutation repository was found in the returned public code, repository, issue, PR, and commit results.
- GitHub code search is index-bounded; private repositories, unindexed branches, renamed files, non-English statements, image/PDF-only proofs, and algebraically different formulations can be missed.
- Search-negative evidence cannot establish global novelty or prove that no prior solution exists.
- The current project repository `hang4309/open-math-research` is excluded from prior-art counts.

**Disposition:** no independent GitHub-hosted exact resolution located; global priority remains inconclusive. Human literature review and, if appropriate, author contact are still required. No author was contacted in this sweep.
