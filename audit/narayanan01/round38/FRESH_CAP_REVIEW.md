# Fresh independent audit: cyclic caps and selective cap-flow claims

## Scope and verdict

This verifier did not draft the reviewed document, did not read or import its
diagnostic, and did not modify an author file. The review applies the
adversarial-spec-verification skill to the shared cyclic missing-block ledger,
the exact selective withdrawal criterion, and the fixed-root-cap reduction in
`SELECTIVE_LEDGER_REVIEW.md`. Only that document and the needed definitions in
ROUND35 §7 and ROUND37 §§2–4 were read. Repository HEAD was
`eabf2d633bbf2084b5e18d83377278a647925631`.

**Scoped verdict: no P0 or P1 mathematical defect found in these claims under
their stated hypotheses.** The short-cycle aliases are harmless but substantive:
C4 has no two-claimant resource; C6 does, and attains the single-missing cap
`w/2` per old direction. The text's fixed shared-allotment and full-current-load
conditions are necessary scope conditions, not dispensable bookkeeping.

**P2 / scope limitation:** this is not whole-ROUND38 signoff. It does not verify
the source-family inverse classification, the gate K, collision-pair bounds,
the common-fault-vertex family's complete inventory, target-spectrum
exclusions, or the unrestricted Narayanan conjecture. Finite checks below are
diagnostics; the arbitrary-even-q argument is given separately.

## Hashes verified before reading

| File | SHA-256 |
| --- | --- |
| `SELECTIVE_LEDGER_REVIEW.md` | `b91a12e87084d53c981493b33cc4e0b09cb848e8fcc32a07c9ab46a4f509a5f4` |
| `research/NARAYANAN_01_ROUND35.md` | `880f94064298a8f3e36108e4fc5873147aac85bfd311fd104a46ec81c9972255` |
| `research/NARAYANAN_01_ROUND37.md` | `b959cf1e39643eb8d3c81a19d8dcc75b6e82f5b120c7d77fd0769a9c87c84e86` |
| adversarial-spec-verification `SKILL.md` | `582f30cdf5752f852515392d2b189296d67eb1c12851a0df1ff84393fb277708` |

The three mathematical source hashes were recomputed after testing and were
unchanged. The supplied expected ledger hash matched. The skill was located by
installation metadata, hashed, and only then read.

## 1. Independent cyclic argument

Normalize `w=1` temporarily. For an actual directed cyclic word of even length
`q>=4`, usable block j has `eps[j-1]=eps[j+2]=1`. Missing endpoint j can claim
only resource j+1; missing endpoint j+1 can claim only resource j-1. Each
claimed resource is invalid by substitution in its usability test.

Conversely, an invalid resource k can have claimants only at blocks k-1 and
k+1. Those two blocks are distinct for every q under review. Let their
structurally usable claimant count be c. Dividing the resource as `1/c` to each
actual old direction of each claimant spends at most `c*2*(1/c)=2`. This retains
both possible actual old directions; it does not silently discard a competing
qualified source. Deleting one or both orientations by qualification only
reduces the load. A one-missing-endpoint claimant therefore has at least `1/2`
per-direction increment capacity.

For a double-missing block j, the claimed resources j-1 and j+1 are distinct
because q does not divide 2. The competing block j+2 is unusable because its
test includes `eps[j+1]=0`, and j-2 is unusable because its test includes
`eps[j]=0`. Thus both resources are exclusive, giving `1+1=2` per old
direction, or 4 across both directions. This argument is valid for all even
q>=4, independently of the finite check.

Every usable block has baseline at most 2, and every invalid block has total
increment charge at most 2. Therefore baseline plus all allowed increments is
at most `2q`. Rescaling gives `2q*w_R`; summing the stated spectral weights
gives the claimed total column budget. This step depends on actual unchanged
I edge weights being at most their original baselines, or on the explicit
full-current-column residual certificate S22. Prior increments or other
traffic cannot receive another copy of a resource.

### C4 aliases

The two alternative competitors j+2 and j-2 coincide, but the two resources
j+1 and j-1 do not. In the double-missing case that coincident competitor is
unusable, so exclusivity survives.

In fact c=2 is impossible at q=4. For resource k, claimant k-1 needs
`eps[k-2]=1`; claimant k+1 would need `eps[k+2]=0`. These are the same cyclic
coordinate. Thus the actual single-missing allotment is always w per
direction at q=4; the stated w/2 remains a valid conservative bound.

### C6 aliases and a tight negative control

For `eps=110110`, blocks 0 and 3 are invalid, and blocks 1,2,4,5 are usable.
Resource 0 has claimants 1 and 5; resource 3 has claimants 2 and 4. Each
claimant has one missing endpoint. Baseline is 8w; increments at w/2 per
direction total 4w; the total is exactly the 12w formal budget.

The two zeros are three cyclic steps apart, so the blocks invalidated by
either zero coincide as a pair. Counting missing adjacencies as independent
resources would be wrong. The implemented negative control giving a full w
per direction to each claimant charges resource 0 by 4w against its actual
2w budget. This detects an unshared-cap mutant; it is not a defect in S19.

## 2. Selective withdrawal, insertion bounds, and scope

With full current column load H, insertion h, good mass A, and per-edge caps
`h*f`, any safe column must withdraw at least
`delta=max(H+h-1,0)`. The total withdrawal cap is hA. Hence `delta<=hA` is
necessary. If delta=0, no withdrawal is needed. If delta>0 and the inequality
holds, A>0 and assigning `x=(delta/A)*f` to each good edge withdraws exactly
delta within every edge cap. This is a complete continuous proof; no grid
assumption is used.

Since `0<=A<=H<=1` and `0<=h<=1`, the stated equivalent forms, including
`(1-h)*(1-H)>=h*(H-A)`, are correct. Formula S24 follows by solving
`h*(1-A)<=1-H`; the exceptional `A=H=1` value is 1. If H=1>A, only h=0 is
allowed by this restricted design. Failure says nothing about whether a
frozen edge could legally move in a less restricted construction.

S25 is sufficient with the same fixed, shared, already valid capacities:
`h_t<=nu_t<=eta_r` on every edge incident to root r implies root loss cap
at most `eta_r*F_r<=C_r`; also `h_t<=c_t^ins` implies the local column
inequality. Groupwise scaling is valid because the actual pools are
disjoint. S26 is only a sufficient bound for the stated normalized-I
baseline and does not cover arbitrary additional traffic without its load.

The local equivalence is not by itself a global restoration theorem. The
global assertion needs either the maximum-loss root certificate S15 and
the shared outside ledger, or the exact joint condition S26a.

## 3. Root-cap cut theorem S26a

Put `a_tr=h_t*f_st` on each actual good edge once and `D=sum_t delta_t`.
For source-side column set Z, a minimum cut may put each root on either side.
Putting root r on the source side costs C_r; putting it on the sink side
costs `sum_{t in Z} a_tr`. Thus the minimum cut for that column choice is

`D - sum_{t in Z} delta_t + sum_r min(C_r, sum_{t in Z} a_tr)`.

Every cut has capacity at least D exactly when S26a holds for every actual
column subset Z. A flow saturating all source-to-column arcs then supplies
the required withdrawal totals, and every root receives at most C_r.
Proportional restoration is safe because the outside-edge allotments were
fixed and shared before forming this network. A zero-cap root receives zero.

Under S15, `C_r>=sum_all_columns a_tr`; every minimum chooses its second
argument. All subset inequalities are then sums of their singleton
inequalities, which are exactly S6. This reduction is sound.

Without S15, singleton tests can miss a shared-root bottleneck: two columns
with demand 1 each, each joined by capacity 1 to one root of capacity 1,
satisfy both singleton tests but fail their joint cut `2<=1`. Independent
enumeration found 17,926 such singleton-only false positives in its stated
finite range. The document explicitly uses S26a outside the S15 domain.

Also, S7's proportional withdrawal need not respect smaller root caps when
S15 is absent. With root-by-column edge capacities `[[1,1],[1,0]]`, demands
`[1,1]`, and root caps `[1,1]`, proportional column withdrawal gives root
loads `[3/2,1/2]`; the feasible network withdrawal is `[[0,1],[1,0]]`. Section
6.3 calls for a saturating flow, so this is an additional negative control,
not an inconsistency in the reviewed theorem.

Section 7 correctly distinguishes failure of a fixed frozen-edge/cap recipe
from an unrestricted Hall obstruction. No unrestricted deficient cut is
established by these tests. The full-neighborhood formulation S27 has the
usual finite Hall interpretation only with actual deduplicated rows, the
declared complete legal relation, and actual remaining column capacities.

## 4. Executed independent diagnostics

`FRESH_CAP_DIAGNOSTIC.py` uses only the Python standard library, constructs
cyclic claims independently, and never imports author code. It checks both
old directions at every usable block, every claimed-resource load, distinct
and exclusive double resources, and the simultaneous baseline-plus-increment
column budget. Root-flow feasibility is independently obtained by enumerating
every permitted integer allocation, not by implementing the cut formula as
the feasibility solver.

| Check | Observed result |
| --- | --- |
| All binary words for q=4,6,8,10,12,14,16,18 | 349,520 words; no assertion errors |
| Maximum claimants per resource | 1 for q=4; 2 for every tested q>=6 |
| Minimum single-missing cap / w per direction | 1 for q=4; 1/2 for every tested q>=6 |
| Double-missing cap / w per direction | Exactly 2 in every tested occurrence |
| Baseline plus all allotments | At most 2q*w in every word; bound attained |
| Exact two-edge local withdrawal grid | 588 cases; 350 feasible; 183 equality cases |
| Three-column, two-root networks, edge/root capacities and demands 0..2 | 177,147 network-demand cases; 43,941 feasible |
| Flow feasibility versus every subset cut | Identical in all 177,147 cases |
| S15 reduction | 6,075 demand cases on 225 networks; exact equivalence |
| Deliberately unshared resource mutant | Caught: 4w charged to a 2w resource |
| Proportional S7 without S15 mutant | Caught: 3/2 load at a root capped at 1 |

The execution exited 0 with no stderr or assertion failure. There were no
failed test executions or corrections to the independent diagnostic.

### Exact execution commands and artifact hashes

Working directory for these commands:
`/workspace/scratch/e98c3f1b2b18/open-math-research`.

```bash
sha256sum audit/narayanan01/round38/FRESH_CAP_DIAGNOSTIC.py
python3 audit/narayanan01/round38/FRESH_CAP_DIAGNOSTIC.py --max-q 18 > audit/narayanan01/round38/FRESH_CAP_RESULTS.json
sha256sum audit/narayanan01/round38/FRESH_CAP_RESULTS.json
cat audit/narayanan01/round38/FRESH_CAP_RESULTS.json
sha256sum audit/narayanan01/round38/SELECTIVE_LEDGER_REVIEW.md research/NARAYANAN_01_ROUND35.md research/NARAYANAN_01_ROUND37.md
```

| Generated artifact | SHA-256 |
| --- | --- |
| `FRESH_CAP_DIAGNOSTIC.py` | `2f099090a15d923c5839b1edcf840f2bc8e393296f530ecd86396b6ebb277d89` |
| `FRESH_CAP_RESULTS.json` | `136490aac730594ec42c0e60ab071e82e8e96d1849283df4e5347732b34f4b78` |

No remote state, main/HANDOFF, author report, or research text was changed.
