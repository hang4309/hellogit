# Exact partial result for the first central boundary case: (d,s)=(10,5)

**Status:** one central case of the expanded-draft Conjecture 5.18 is supported by an exact computational certificate, conditional on the source's polynomiality theorem and the correctness of the cited transfer implementations. This is not a proof of the uniform conjecture.

## Source statement

The inspected expanded manuscript identifies itself as *arXiv:2606.22614v3 [math.CO]*, dated 13 November 2026. Section 5 states Conjecture 5.18:

`deg_n B_d^(s)(n) <= d-s-1` for `d >= 4` and `2 <= s <= d-2`.

The manuscript says the remaining central range is `d >= 10` and `5 <= s <= d-5`. Thus `(d,s)=(10,5)` is the first central case, and the conjectured cap is degree at most four.

The canonical [arXiv v3 PDF](https://arxiv.org/pdf/2606.22614v3) was inspected directly, including Section 5, the central-range statement and the appendix tables. No author was contacted.

## Polynomiality and finite exact certificate

The source's Theorem 5.1 gives, for each fixed `d,s`, a Newton expansion

`B_d^(s)(n) = sum_{ell=0}^{d-3} beta_ell * binom(n-d+1, ell)`

for `n >= d-1`. At `d=10`, this is a polynomial of degree at most seven. Therefore the eight exact values at `n=9,...,16` determine every Newton coefficient.

The computation uses the author's public code pinned at commit `064e1a5551c1616ca7623a06f8989e742b2b31ee` and compares three transfer implementations for `E_10(5,n)`: Numba column transfer, the separate Python pair-DP, and the anchored full-polynomial transfer. They agree for every `n=9,...,18`. The high-region polynomial `p_10` is rederived from 25 unisolvent nodes.

For the literal Appendix-B formula in the inspected manuscript, the exact data are:

| coefficient | exact value |
|---|---:|
| `beta_0` | `275236874/5` |
| `beta_1` | `138879627/35` |
| `beta_2` | `-55332` |
| `beta_3` | `-14372` |
| `beta_4` | `2896` |
| `beta_5` | `0` |
| `beta_6` | `0` |
| `beta_7` | `0` |

| n | exact E_10(5,n) | printed p_10(5,n) | B_10^(5)(n) |
|---:|---:|---:|---:|
| 9 | 1,889,498 | -265789384/5 | 275236874/5 |
| 10 | 3,580,972 | -388040745/7 | 413107549/7 |
| 11 | 6,249,442 | -1983750282/35 | 2202480752/35 |
| 12 | 10,244,824 | -1978415279/35 | 2336984119/35 |
| 13 | 15,989,344 | -1909019146/35 | 2468646186/35 |
| 14 | 23,985,488 | -1757674573/35 | 2597166653/35 |
| 15 | 34,824,756 | -300696024/7 | 544469316/7 |
| 16 | 49,197,264 | -160312021/5 | 406298341/5 |
| 17 | 67,902,242 | -585817384/35 | 2962395854/35 |
| 18 | 91,859,480 | 137707679/35 | 3077374121/35 |

The two hold-out values `n=17,18` match the degree-seven Newton polynomial exactly. Since `beta_4 != 0`, this case has degree exactly four, matching the conjectured cap `d-s-1=4`.

## Discrepancy found and handled

The inspected Appendix-B text prints the coefficient of `(m+n)` in `p_10` as `-137300147/30`. The author's public interpolation code at the pinned revision returns `-137300147/210`. The two expressions differ by exactly

`p_10(interpolated) - p_10(printed) = 137300147/35 * (m+n)`.

This discrepancy is affine. For fixed `m=5`, changing between the two versions changes only `beta_0` and `beta_1`; `beta_2,...,beta_7` are identical. In particular, the conclusion `beta_5=beta_6=beta_7=0` and the exact degree-four conclusion are unaffected. The repository now uses the literal printed Appendix-B coefficient and makes the code/paper discrepancy an explicit CI assertion instead of silently hiding it. The author should be asked to clarify the discrepancy before any stronger publication claim.

## Reproduction

- [Pinned author's code](https://github.com/ChakshuGupta13/lab/tree/064e1a5551c1616ca7623a06f8989e742b2b31ee/math/gupta2026degseq/code)
- [Research computation](gupta_boundary_case_d10_s5.py)
- [p10 discrepancy checker](verify_p10_formula.py)
- [Workflow](../.github/workflows/gupta-d10-s5.yml)
- Strict successful run: [GitHub Actions 46197059543](https://github.com/hang4309/open-math-research/actions/runs/46197059543), commit `b64a0007869b2f3233b38b503e24c9d433d4bc77`. It ran the three-engine exact count, made `beta_5=beta_6=beta_7=0` a fatal assertion, checked both hold-outs, rederived `p_10` from the 25 unisolvent nodes, and passed the exact affine-discrepancy check.
- [Downloadable CI certificate artifact](https://github.com/hang4309/open-math-research/actions/runs/46197059543/artifacts/15283713532)

The workflow now runs only when the two research scripts or the workflow itself change, avoiding expensive duplicate reruns for documentation-only commits.

## Scope and limits

- This establishes one fixed `(d,s)` case only.
- The infinite-in-`n` step uses the source's Theorem 5.1 polynomiality statement; the finite exact values determine its coefficients.
- The three engines are distinct implementations in the cited author's public codebase, not three independent mathematical derivations.
- No Lean proof of this boundary case has been produced.
- No human peer review, author endorsement, novelty or priority certification is claimed.
- The central cases `d>=11` remain unresolved by this work.

## CI integrity correction (29 November 2026)

The earlier successful run 46194603338 correctly completed the three-engine transfer calculation and printed the Newton coefficients, including `beta_4=2896` and `beta_5=beta_6=beta_7=0`, with exact hold-outs at `n=17,18`. However, its second verification step raised a Python `TypeError` while trying to pass SymPy symbols into a `fractions.Fraction` helper. The workflow used `tee` without `pipefail`, so that failed audit step did not fail the job. That run is therefore not a valid end-to-end green result.

The audit script has been rewritten to compare the exact rational identity at all 25 unisolvent nodes, avoiding symbolic coercion. Both computational steps use `set -euo pipefail`, and the main script exits nonzero if the sharp target coefficients fail. The strict run 46197059543 passed all steps. The next run triggered by documentation changes is still in progress, but the proof-code commit itself has a clean end-to-end CI pass.
