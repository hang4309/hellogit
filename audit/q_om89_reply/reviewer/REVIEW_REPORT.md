# Q / O-M89 independent mathematical review

## Decision and exact handoffs

**ACCEPT all three exact frozen mathematical manuscripts below, relative to the accepted source commit `714b1451054e5e84dd2c3aa5712091d54ca929b8`. Unresolved findings: P0=0, P1=0, P2=0.**

| Manuscript | SHA-256 | Accepted scope |
|---|---|---|
| `CRIM4_Q_O_M89_FIXED_ENDPOINTS.md` | `e9950546eed561a6ff9838c2d78a4953838003666ec15dc7029f351d50e3ae8b` | Actual Q2=(2,0,0,2,2)=2 and R1=(2,0,0,0,1,2)=2; explicit disjoint-domain assemblies with the unchanged old Q/R theorems. |
| `CRIM4_Q_O_M89_EVEN_SUPPORT.md` | `c8a7961843868d179741bf0babf7267cf0da5e8b30c50125defb3a97b8918be0` | H=(3,0,0,0,c,2)=1 and L=(1,2,0,0,0,c,2)=2, even c>=2; actual D5 reply excludes the displayed C_c from two. |
| `CRIM4_Q_O_M89_REPLY_TWO.md` | `e1226d68188656651ff6f6c11dfb147c45410340b1533a86d041a72cecfe210c` | S=(3,0,0,1,d,2)=1, W=(1,2,0,0,1,d,2)=2, V=(1,1,1,0,0,1,d,2)!=2 for odd d>=3; O=2 by the actual O1 base and strict central descent; original D4 and D5 both avoid two. |

Tuple `=k` notation in this report means Grundy value k. Local letters do not identify similarly named positions in other manuscripts.

Reviewer: `/root/recover_od2_review`, not a drafter of any of these three texts. Each manuscript's supplied hash was verified before reading. I did not read the author checker, author observations, or the fresh Verifier's program or results. I independently wrote the reviewer program from the three mathematical texts, the game rules, literal DFA data, and fixed-pin original source contracts. No mathematical manuscript was repaired by this reviewer.

This acceptance is mathematical only. Navigation, assembly, publication, remote branch state, and the separate fresh-context Verifier are not certified by this report. Any later navigation inspection remains a separate artifact and does not alter this acceptance.

## Independent construction and evidence

The checker regenerates every positive-coordinate decrement, every adjacent merge, and final deletion for each explicitly named source. It trims newly leading zeros only, preserves internal/final zeros, and compares every raw operation to the manuscript's full child tuple. The displayed groups form an exhaustive, nonoverlapping partition of these operations.

Distinct-row collisions are solved from all affine coordinate equations using exact rational arithmetic, with integer/parity/lower-bound intersection. Fixed rows receive fixed-coordinate comparisons. This is a full-domain check, not a parameter sweep.

For every affine child the program independently constructs the literal `u E^(x+b) v` word, derives the actual minimum exponent, computes prefix and seed states, and verifies the EE fixed-point and suffix identity against every published profile cell. Fixed endpoint children are checked by their exact finite canonical words. Only accepting states justify zero; all positive values are supplied by precise accepted contracts or newly established complete mex arguments.

Sixteen original source files are read by real `git show 714b…:research/FILE` commands. Their complete byte hashes and argv are recorded in `run_001/observations.json`; no old executable checker is run. Sixteen positive old contracts, their source sections and textual anchors, and 32 exact contract uses are recorded. I read the relevant original passages to establish their meaning and scope; text-anchor matching in code is only an identity check, not a claim that string matching proves old theorems. Accepted old results and the adopted DFA remain inputs; their entire transitive histories are not re-proved here.

| Mathematical component | New tables | Raw moves | Within-table rows | Affine pairs | Fixed pairs | EE profiles | Fixed words | Direct mexes |
|---|---:|---:|---:|---:|---:|---:|---:|---:|
| Actual Q2 and R1 | 2 | 17 | 12 | 0 | 30 | 0 | 12 | 2 |
| Even H and L | 2 | 20 | 14 | 43 | 0 | 14 | 0 | 2 |
| Odd S, W and V inventory | 3 | 36 | 30 | 139 | 0 | 30 | 0 | 2 |
| Total | **7** | **73** | **56** | **182** | **30** | **44** | **12** | **6** |

The 56 rows are summed inside their own tables, not globally unique positions. There are 29 specified reply/application/context edges (8 in the even-support manuscript and 21 in the main manuscript). V is an inventory with a unique value-two option, not a seventh direct mex proof. The subsequent O induction reuses the accepted complete O criterion and is counted separately. Neither the old O table nor the old 18-row original-parent table is inflated into a new table count.

## Endpoint and contract review

Q2 has exactly six distinct children. Its D1 child uses the old T2 theorem `(1,0,0,c,2)=1` whose domain explicitly includes even c=2. Its D5 child uses the separately proved fixed old L2=(2,0,0,2,1)=1. The remaining four children are zero by their literal DFA words. Thus its exact option-value set is {0,1} and Q2=2.

R1 likewise has six distinct children: four are literal zero positions, while M56 and drop use the old `(2,0,0,0,t)=1` theorem at t=3 and t=1. The original source explicitly proves the actual t=1 base before its odd induction. Its option-value set is {0,1} and R1=2. The endpoint manuscript's combined Q-even>=2 and R-positive-odd statements are legitimate disjoint unions of these fixed values with old Q-even>=4 and R-odd>=3 domains.

For even H, five rows are zero and the final-decrement child has a legal reply to the accepted `(3,0,0,0,c,0)=1`. The old statement is originally indexed as E_d=(3,0,0,0,d-1,0), odd d>=3. The check uses the exact substitution old d=c+1, whose least call is 3, so the new c=2 use is justified without extending a domain.

For even L, the full table supplies zero and H=1, and its other six children each have a single reply to value two. The endpoint-sensitive calls are all covered: at c=2, R_(c-1) is actual R1, Q_c is actual Q2, the old odd-M call uses its explicit M1=(1,2,0,0,0,1,1)=2, T3 uses T3(2), and the short even-R calls are at 2 and 4. No L0, L1, W1, or smaller-L premise occurs.

The main W-D6 child uses L_(d-1), whose least parameter is exactly 2 at d=3. The old Q call in the separate W-M56 row uses d+1>=4. All unshifted odd calls remain at least 3, and upward odd calls at least 5. New endpoint support is not confused with the differently named old central O child.

## W and V: complete successors and actual replies

S's complete eight-row table contains seven zero rows and one child with a legal terminal decrement to the accepted `(3,0,0,1,d,0)=1`. This gives S=1 directly, with no new S induction.

W has 12 raw operations and ten distinct rows. Its D1 child is zero and its M12 child is S=1. The other eight children each have a legal value-two reply to an exact old contract or the accepted new L theorem. Both zero-merging replies are actual M34 operations on the displayed children. Every child excludes two, and zero/one occur, so W=2 on the entire odd d>=3 domain.

V has 14 raw operations and twelve rows. Six rows are zero. Its M23 row is exactly W=2; its other five nonzero rows each have a verified legal value-two reply and thus cannot themselves be two. The strong stated inventory claim is therefore correct: **W is the unique value-two option in this complete V table.** In particular V --M23--> W proves V!=2. No exact V value is asserted or derived. The two-step O -> V -> W path is not treated as a direct option of O.

The new dependency graph is acyclic. Fixed endpoint values precede their assembled domains; even H/L and odd S precede W; W precedes V's exclusion; O is proved only afterward. No support uses an O equality.

## O induction and both original-parent closures

At the accepted pin, Q Section 36.3 gives exactly

`G(O_d)=2 iff [G(B_d)!=2 and G(V_d)!=2]`,

for odd d>=3, with `B_d=(1,1,1,0,0,1,d-1,1,1)`. The new main manuscript uses this current two-condition criterion, not the superseded historical nine-condition wording elsewhere in the preserved O note.

The accepted O note Section 5 supplies actual O1=(1,1,1,0,0,1,1,1,1)=2 and the exact central reply `B_d --D7--> O_(d-2)`. At d>=3 that coordinate is d-1>=2, so the move is legal. The rank `(d-1)/2` drops by one; the first call reaches exactly O1. V!=2 is independently proved throughout the whole step domain. Thus induction establishes O_d=2 for every odd d>=3, with the old d=1 base retained. The central condition is discharged at each step, not dropped.

For the original parent `P_d=(1,1,1,1,1,1,d,1,1)`, the two actual sources and replies are:

| Parent source row | Full child | Actual reply |
|---|---|---|
| D4 | (1,1,1,0,1,1,d,1,1) | D5 -> O_d=2 |
| D5 | (1,1,1,1,0,1,d,1,1) | D4 -> O_d=2 |

Both original parent-to-child identities and both child-to-O moves were checked. The two sources are distinct. Therefore exactly two previously open original-parent rows close, on odd d>=3 including d=3.

The accepted old ledger is 13/18 for odd d>=5 with open {D3,D4,D5,M23,M45}, and 12/18 at d=3 with D7 additionally open. Removing exactly D4 and D5 gives:

| Domain | Closed | Open full row labels |
|---|---:|---|
| odd d>=5 | **15/18** | D3, M23, M45 |
| d=3 | **14/18** | D3, D7, M23, M45 |

The three general residual full tuples are `(1,1,0,1,1,1,d,1,1)`, `(1,2,1,1,1,d,1,1)`, and `(1,1,1,2,1,d,1,1)`. The additional fixed d=3 residual is `(1,1,1,1,1,1,2,1,1)`. Their identities were checked, but no new value is assigned. The original-parent equality, general Q=3, and staircase formula remain unproved.

## Actual run and frozen evidence

One actual independent mathematical execution was performed; there are no failed or discarded mathematical runs in this review.

```bash
python /workspace/scratch/bd9537b63cd9/om89_review/record_run.py --script /workspace/scratch/bd9537b63cd9/om89_review/verify_om89.py --repo /workspace/scratch/41e6a1a96562/open-math-research --run /workspace/scratch/bd9537b63cd9/om89_review/run_001
```

The recorder refuses to overwrite a run directory. The verifier refuses to overwrite its result file. Reproduction requires a new output/run path, while keeping the frozen mathematical inputs and script bytes unchanged.

- Actual UTC start: `2026-11-30T23:58:08.619521+00:00`.
- Actual UTC end: `2026-11-30T23:58:08.765457+00:00`.
- Actual exit: **0**; stderr empty.
- Reviewer script before/after SHA-256: `7f72d334d573468d07078f0ebfa8fe56bdace7cfc3cceece924ccaada1e8bd3a`.
- Recorder SHA-256: `225e12ee27961b410866a9a5aefc71e00cebc620e8866fe1e8a3427f492c881e`.
- Raw stdout SHA-256: `41435318e17bddf28f95a23f7db39e919ce9be89132a686d0c7e950bb9990863`.
- Observations SHA-256: `4c65ebb09334981981eb388f832ae9d3dd201a53a6f732494c40347c2c644275`.

`run_001/` contains the execution record, exact pre-execution script snapshot, raw stdout/stderr, and observations. `MATH_SHA256SUMS.txt` binds this report and these precise mathematical-review files, excludes itself, and intentionally excludes any later navigation-review files. No SG evaluator, recursive game tree, parameter sweep, author checker, old executable checker, or CI was used; no proof-assistant formalization is claimed. The independent fresh Verifier remains a separate required gate.
