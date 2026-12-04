# Final manuscript binding and independent review checklist

Date: 2026-12-04.

## Bound version and result

**PASS: no mathematical defect remains in the reviewed scope.**

The reviewed manuscript is `research/NARAYANAN_01_ROUND51.md`, SHA256

    dfcbaab45bd674161ba398e4fa364e06578771fab83e2b524633f0a4dc7ad4a1

Its exact bytes were frozen as `ROUND51_circle_count_reviewed.md` before
the final section-by-section review. The live manuscript was read again
after that review and still had exactly the same SHA256. The earlier
review version is preserved separately as
`ROUND51_pre_final_review_6c4ac605.md`; its requested qualification and
historical-scope clarifications were checked in the final version.

The bound review covers section 14, the mathematical statements and
remaining-obligation language of section 15, and compatibility with
sections 8--13. Section 15.2 was read for scope and attribution; its
reported Lean/compiler/CI executions belong to the independent formal
audit and were not rerun or independently certified by this reviewer.

## Final checklist

- [x] Exact graph retained: twelve core vertices, `N_F(x) intersect C`
  exactly `{0,5,10}`, odd ordinary-clique size, four single-bridge C5s.
- [x] Original R21 `K>=1` admission retained; actual W alone never admits
  a rejected inverse; complete W and all unchanged old traffic retained.
- [x] Original R25 geometry gives one selected core support, four retained
  satellites, and `m in {3,4,5,6}`. Possible support lengths are not
  asserted to be realized individually.
- [x] All satellite K and actual I contributions are zero for every
  relevant pool or receiving inverse, not just for selected repair rows.
- [x] No original R25 source has `t=0` on the current `q>=1` graph.
- [x] `t>=2m` implies strictly `A>m`, hence every actual original gate is
  below one and the actual originally qualified pool load is zero.
- [x] The stronger criterion
  `Phi(E)>m-(2m-4)/(B-1)` follows from `r_Q>=2m-4`; its inequality is
  strict, and its zero-load assertion is scoped to actual R25 pools.
- [x] The q=9 four-C4 example is an actual original R25 cover and its
  specified legal inverse has exact `K=W=7/8`. Legal and admitted
  inverse notions are distinguished explicitly.
- [x] The refined row counts, `b_m=14-2m`, good-root counts, per-edge
  increments, complete receiver K/W bound, and physical-column sum agree
  with the independent proof in `CIRCLE_COUNT_REVIEW.md`.
- [x] All four even thresholds `128,130,124,108`, positive factorizations,
  strict all-length arguments, and exact lambda=130 margins are correct.
- [x] The uniform minimum-130 corollary has no circle-count restriction
  and guarantees receiving margin at least `1/1184`.
- [x] The old minimum-128 / at-most-five domain and the new domains use
  one physical loss and one ordinary-root repair; shared `m,t` and length
  multiset permit choosing a valid estimate per receiving column.
- [x] Section 13 is explicitly historical; section 15 correctly excludes
  the already closed high-count and strict-profile cases from the next
  unproved domain.
- [x] The new scalar and graph-classification results are stated as
  analytic. The manuscript does not call their extra thresholds Lean
  theorems or infer them from the e=6 / N=60 diagnostics.
- [x] The specified short receiving class exists for every even `e>=6`,
  with exact `r=9`, correction counts `5,3`, degrees `34,30`, and all
  displayed K/W and normalized-weight formulae.
- [x] Every possibly affected original-qualified inverse at this short
  receiving class is included: T/V each have two directions; the 5x
  alternative has `r=10,K=1/A<1`, x0 is illegal, and all remaining block
  types cannot yield an R25 pool.
- [x] One shared four-direction missing reserve and the selected
  directions' own normalization slack pay all direct pool-loss arrivals
  at this class, with complete column at most `83/85`.
- [x] No positivity of actual V withdrawal, no deficient full-I cut,
  no necessary relay, and no whole short-circle source-union table is
  asserted. Later relay traffic must be charged to the same column.

There is one harmless editorial ambiguity in section 15.1: after listing
R and S_e, the sentence “They cover the entire graph” is understood as
referring to the complete target explicitly defined immediately before
it, including singleton, matching, and four satellites. “The target
covers the entire graph” would be a clearer subject. This does not affect
the mathematical verdict for the bound bytes.

## Evidence actually executed

- `python3 .../check_circle_count_bounds.py` completed with exit code
  zero. Its actual stdout is `check_circle_count_bounds.out`. The script
  uses exact rational and coefficient calculations, with no graph-order
  enumeration.
- `python3 .../check_next_profile.py` completed with exit code zero. Its
  actual stdout is `check_next_profile.out`. The only literal complete-row
  counts are the two named e=6 rows and their reversals. The script also
  checks the specified 5x gate and fixed core-block exclusions. The
  all-e extension is analytic and supported by exact coefficient
  identities; no additional e case was generated.

The full independent proofs are `CIRCLE_COUNT_REVIEW.md` and
`NEXT_PROFILE_REVIEW.md`. `AUDIT_SHA256SUMS.txt` seals the review artifacts
and frozen sources, and `REVIEWED_SOURCE_SHA256.txt` identifies the bound
main-source and snapshot bytes. No research manuscript, Lean source,
other agent's audit, branch, or remote object was modified by this reviewer.
No commit, push, Lean, Lake, or CI command was performed here.
