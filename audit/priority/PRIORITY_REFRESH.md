# Bounded priority and publication-status refresh

**Access window:** 2026-11-28, 17:23–17:25 UTC; 2026-11-29, 01:23–01:25 UTC+8.

**Target:** Conjecture 4.2 in Steven J. Miller, Dimitrios Nikolakopoulos, and Anitha Srinivasan, *Fibonacci Numbers and Vieta Jumping for a Rational Diophantine Equation*, arXiv:2605.19083v2. For positive integers a,b and integer k satisfying (a+2)/b+(b+2)/a=k, the target quantity is T=2(a+b)/gcd(a,b)^2, with T in {1,2,3,4,5,8} and the stated k-specific pairs.

This refresh independently checked primary sources and a bounded set of web searches. It does not assess the correctness of the proposed proof. No author was contacted and no external material was published.

## Findings

1. **Primary-source statement:** The retrieved arXiv v2 HTML explicitly labels the exact target Conjecture 4.2, with the square on gcd(a,b). The author's hosted PDF does likewise. Remark 4.1 already establishes k in {3,4,6} and the descent structure; these are prior results, not a contribution of the present project. [P2, P3]
2. **Version status shown by arXiv:** The retrieved primary v2 abstract page shows v1 submitted 18 May 2026 and v2 submitted 27 May 2026; its displayed submission history lists only those two versions. No newer version was located. The unversioned abstract and HTML URLs failed in this retrieval tool, so the precise supported claim is that v2 is the latest version shown by the successfully retrieved primary page. [P1]
3. **Additional publication-status information:** Miller's publication list, entry 260, identifies the paper as **to appear in the Fibonacci Quarterly**. This is an author-reported venue status; it does not establish that a journal version has appeared or that the conjecture has been resolved. [P4]
4. **Search-negative result:** The queries below located the original paper, its copies and descriptions, and related material, but no independent later proof or refutation of the exact target. This is evidence about these searches, not a proof that no such work exists.
5. **Originality remains unverified.** These observations support describing the work as a proposed proof of a statement called Conjecture 4.2 in the retrieved source. They do not justify “first proof,” “new resolution,” or “still open everywhere.” The elementary normalization/divisibility approach has not been certified as original.

## Primary sources actually inspected

| ID | Source | Observed evidence |
| --- | --- | --- |
| P1 | [arXiv v2 abstract and submission history](https://arxiv.org/abs/2605.19083v2) | Returned history: v1, 18 May 2026 20:16:28 UTC; v2, 27 May 2026 02:26:01 UTC. The later retrieval reported a same-day crawl. |
| P2 | [arXiv v2 HTML](https://arxiv.org/html/2605.19083v2) | Inspected Remark 4.1, Conjecture 4.2, Theorem 1.2, the introduction's mentoring/AI context, and references. |
| P3 | [Author-hosted PDF](https://web.williams.edu/Mathematics/sjmiller/public_html/math/papers/FibNumbVietaJumpRatDiophEq_MNS_v10.pdf) | Compiled 26 May 2026; Conjecture 4.2 on PDF page 14 retains the exact statement. |
| P4 | [Miller's publication list](https://web.williams.edu/Mathematics/sjmiller/public_html/math/papers/papers.html) | Under “SUBMITTED PAPERS”, item 35 lists the exact title and authors and says “submitted to the Fibonacci Quarterly” (retrieved at lines 283–326). The preceding accepted/to-appear list's item 260 is a different work. |
| P5 | [Lemmermeyer, arXiv:2601.15229](https://arxiv.org/abs/2601.15229), [v1 full text](https://arxiv.org/html/2601.15229v1) | The paper cited as reference [4] by Miller et al.; the retrieved history shows v1 dated 21 January 2026. Its inspected sections concern Vieta jumping, equations x^2-pxy+y^2=q, and small norms. This is relevant background, not an exact later resolution identified by this audit. |

All sources above were accessed during the window stated at the top. arXiv's unversioned abstract URL, unversioned HTML URL, and export.arxiv.org abstract URL were also attempted and failed to fetch. No failed fetch is treated as proof of absence.

## Search log: exact queries issued

All searches used **search engine 1**. A 365-day recency parameter was supplied except for queries 12 and 15, which had no date restriction. This is a targeted status refresh, not an exhaustive literature search.

| # | Query |
| --- | --- |
| 1 | `"2605.19083"` |
| 2 | `"Fibonacci Numbers and Vieta Jumping for a Rational Diophantine Equation"` |
| 3 | `"Nikolakopoulos" "Srinivasan" "Conjecture" "4.2"` |
| 4 | `"2605.19083" proof conjecture resolution` |
| 5 | `"Fibonacci Numbers and Vieta Jumping" "Conjecture 4.2"` |
| 6 | `"Miller" "Nikolakopoulos" "Srinivasan" proof "2(a+b)"` |
| 7 | `"2(a+b)" "gcd" "1,2,3,4,5,8"` |
| 8 | `"2605.19083" site:arxiv.org` |
| 9 | `"Nikolakopoulos" "Conjecture 4.2" proof` |
| 10 | `"2(a+b)" "gcd(a,b)" "Vieta" proof` |
| 11 | `"Fibonacci Numbers and Vieta Jumping" solution proof -site:hang4309.github.io -site:github.com` |
| 12 | `"a+2" "b+2" "gcd" Diophantine` |
| 13 | `"Conjecture 4.2" "Vieta" proof solution` |
| 14 | `"Fibonacci Numbers and Vieta Jumping" site:edu` |
| 15 | `"2(k+2)" "gcd" "Diophantine"` |
| 16 | `"Fibonacci Numbers and Vieta Jumping" site:fq.math.ca` |
| 17 | `"Fibonacci Numbers and Vieta Jumping" "Conjecture" solved` |
| 18 | `"2605.19083" "v3"` |

The result sets did not produce an independently authored exact resolution. The journal-domain query did not locate a journal-hosted version. Results from mirrors, aggregator summaries, and unrelated pages were not used as authority for the theorem's status. One mirror's snippet lost the square in the denominator; the primary HTML and author PDF settle that transcription issue. The repository `hang4309/open-math-research` is the current project's own work and must not be counted as independent prior art or independent verification. Query 11 excluded GitHub as one discovery pass; the other relevant searches did not impose that exclusion.

## Limits and review disposition

**Disposition: no independent exact resolution located; priority inconclusive.** The prior audit's cautious conclusion remains supported, with the added author-reported journal status. The introductory mentoring and AI context should remain part of the attribution record. [P2]

**P2 residual limitation:** this search does not cover unindexed journal versions, comprehensive MathSciNet/zbMATH citation searches, all equivalent algebraic formulations, conference or seminar circulation, or unpublished work. It neither proves the absence of a prior proof nor certifies the novelty of T dividing 2(k+2). No P0/P1 contradictory prior-art finding was established in this bounded check; proof correctness was outside its scope.

An unqualified public claim of priority would exceed the evidence recorded here. A factual description supported by this audit is: “A proposed proof of Conjecture 4.2 as stated in Miller–Nikolakopoulos–Srinivasan, arXiv:2605.19083v2; a bounded primary-source and web status check on 29 November 2026 (UTC+8) located no independent exact later resolution.”
