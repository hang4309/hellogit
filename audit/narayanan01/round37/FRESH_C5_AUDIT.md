# Fresh independent verification: ROUND37 C5 sidecar

## Verdict and scope

**Approve the frozen C5 sidecar within its stated scope. P0: none found. P1: none found. P2: the finite/analytic/formal-verification limits below remain.**

This was an independent verifier role, not drafting or author self-review. Reviewed: `C5_ESCAPE_REVIEW.md`, its diagnostic and supplied outputs; original ROUND21/25/27 definitions, ROUND28 fixed-endpoint lemma, and ROUND35/36 cap arguments. The main ROUND37 manuscript was **not** reviewed or certified here. Only `audit/narayanan01/round37/FRESH_C5_*` files were written.

Observed branch/HEAD: `narayanan-01-20261201`, `5e092666c464e0a037bc4f7171c4aeac1610178e`. The arbitrary-n inequality `per(I+Adj(G)) >= H(G)` for simple undirected G, directed Hamilton vertex orderings with reversal distinct, remains open; F is the simple complement. No Lean/Lake/CI, GitHub mutation, refs, main/CRIM/PR #5 operation, or draft edit occurred.

## Handoff hashes checked before reading

All four matched the supplied SHA-256 values:

| Artifact | SHA-256 |
| --- | --- |
| `C5_ESCAPE_REVIEW.md` | `48a8f97cd172837e2f5387a4d7b73921fb8d1e117fba4e49ad5a40dcad672e99` |
| `C5_ESCAPE_check.py` | `6aa683809147b90fd6cfd188da01ec043fbe0f7fb3cd2f4cae1a70bb66a56a47` |
| `C5_ESCAPE_check.json` | `36167e3d779620701aee684649a839364da5fdab635fd2bb2fe9edcf45b5d4ea` |
| `C5_ESCAPE_dense_check.json` | `4e4280da0800d5e048638b8d45c78a8a5a213a207f5fa435f25b181a6a5043e2` |

## Analytic findings

For the induced family, `m=3e-1`, the correct **G** cross-edge count is `r_C=4m-4`, and `A_C=3(e+1)/5`. The five root degrees are `(4,4,4m,4,4)`. Thus `K=(m+4)/(3(e+1))=1`, `D=12(e+1)`, `w=1/[12(e+1)]`, and complete `W=1`. Spectator channels have zero legal outputs and zero positive-part K contribution. The main channel's double-G correction is zero; spectator channels must still be handled with their positive parts.

Exactly four root-v outputs collide: borrowing p leaves the alternating matching on induced D and the selector chooses U. Every other borrowed pair at v is illegal because c4 sees neither endpoint. The other three matching-complete roots have degree above four; c4's two matching neighbors occupy the same pair. These checks exhaust all roots/channels. Consequently `B=4w>0` and the ROUND27 deletion-only row test fails despite `K=W=1`.

The new C6 word is `100100`. Its original block has two qualified directions; the other usable block has `r'=8m-6`, raw K numerator `6-3m`, and K zero. Retained E cycles have no usable inverse. Qualified load is exactly `2w`. At every other U root the new-cycle word is `111000`, with no formal inverse.

For the dense noninduced variant, `m=3e-3`, one obtains `r_C=4m-6`, root counts `(4,8,4m,4,8)`, and again `K=W=1`, `D=12(e+1)`, `B=4w`. The root-v word `111111` gives twelve formal identities, but the six original-K numerators are exactly `7-3m, 8-3m, 5-m, m+4, m+6, 6-m`, over `m+6`. Only the original block qualifies for m>=6, leaving load `2w`. No same-root escape exists. Adding old-C5 chords alone preserves original K,D,W and exit nonexistence; broader inverse-table invariance is not claimed.

Arbitrary spectator odd lengths >=5 and all retained directions preserve support tests, adjacency, and qualification. Reversing the operated cycle permutes actual output choices without identifying reversal. This establishes the analytic all-parameter/direction extension; finite samples are not substituted for it.

For rootwise repair, the matching types are correctly `(n2,n1)=(0,2),(0,3),(1,2)` for d=2,3,4. Collision-pair bounds are 2,3,1. Matching-complete cyclic neighbors at **every** modified root/channel give eight, four, four legal escape outputs, respectively. Their remaining root degree is one or three, excluding every ROUND25 pool. Whole-row normalization once by W yields per-edge increments at most `2w/7,6w/7,2w/7`. These fit the shared single-missing cap w/2 or exclusive double-missing cap 2w. An induced old cycle of length >=5 improves the single cap to w. Actual-target claimant division and inverse reconstruction prevent duplicate row-edge/resource claims; every retained even-cycle baseline is included in the sum bounded by one.

The induced-long word `(1,0^(q-4),1,a,b)` has exactly two usable blocks at q=6 and one at even q>=8. Actual cyclic order therefore gives the claimed `H_R+3U_R <= 2q w_R`; qualification/normalization only decrease it.

## Executions and independent adversarial checks

These commands ran unchanged, exit zero:

```text
python audit/narayanan01/round37/C5_ESCAPE_check.py
python audit/narayanan01/round37/C5_ESCAPE_check.py --e 3 --dense
python audit/narayanan01/round37/FRESH_C5_independent_check.py
```

Public stdout, captured in `FRESH_C5_public_induced.json` and `FRESH_C5_public_dense.json`, matches supplied JSON byte-for-byte (`cmp`). The independent script imports no author code and uses exact fractions and the explicit path/alternating-matching/root/retained-cycle/connectivity/selector test.

| Named actual-F case | Executed coverage/result |
| --- | --- |
| Induced e=2 | All 128 actual direction rows; K=W=1,D=36,B=1/9; 256 new groups; all 2,048 other-U-root columns have zero formal inverse; root-v load 1/18 |
| Dense e=3 | All 256 actual direction rows; K=W=1,D=48,B=1/12; 512 groups; all 5,120 other-U-root columns have zero formal inverse; root-v load 1/24 |
| e=4 induced/e=5 dense, spectator lengths 5,7,9,11 | Two stated direction choices each; all generated group roots, formulas, and qualifications agree |
| All old-C5 chords, e=2 | All 128 direction rows preserve original counts and zero same-root escape |

Actual-F negative controls move a spectator first in the selector or add a chord in recovered U; both destroy the collision, and the latter preserves old K/W. Positive cases expressly contain ambient matching triangles.

Six named repair graphs each covered all 64 source directions: d=2 with two collision pairs; d=3; d=4; chorded shared w/2 cap; five collision channels; three roots on one C9. Every normalized repaired row has mass one. Every escape is legal and outside all pools. Every increased column counts all original-qualified raw inverse baselines from all target even cycles, including rows outside the sample; baseline plus sample increments is <=1. Actual word graphs at q=6,8,10,14 cover all a,b and both directions. No graph-order sweep occurred.

## Executed evidence hashes and P2 limits

| Evidence | SHA-256 |
| --- | --- |
| `FRESH_C5_independent_check.py` | `6b8d599eeabe99dc6c9894c3c9afa08cbada90f9590c52d0e32e4197a9b1ba69` |
| `FRESH_C5_independent_results.json` | `95aab35f247fe644fd0a19b21eeb1febe320f7a233fbc5bf099100d4c9f1cc70` |
| `FRESH_C5_independent_stderr.txt` (empty) | `e3b0c44298fc1c149afbf4c8996fb92427ae41e4649b934ca495991b7852b855` |
| `FRESH_C5_public_induced.json` | `36167e3d779620701aee684649a839364da5fdab635fd2bb2fe9edcf45b5d4ea` |
| `FRESH_C5_public_dense.json` | `4e4280da0800d5e048638b8d45c78a8a5a213a207f5fa435f25b181a6a5043e2` |

**P2:** Finite execution supplements the analytic proofs above. No formal proof was run. These examples refute local forcing but have direct group slack; they are not deficient Hall cuts. Dense nonuniversal occupied competition and unrestricted joint augmentation remain open. No final-manuscript certification is implied.
