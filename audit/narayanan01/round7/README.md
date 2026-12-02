# Narayanan 0/1 — round 7 evidence index

Date: 2026-12-02 (UTC+8). Branch: `narayanan-01-20261201`.
Continuation baseline: `5f9b536e552348c1f17a76c5ef75c8cc7a8edfaa`.

**The original all-n, all-graph inequality remains unfinished.** This checkpoint proves one actual shared-column Hall certificate covering a new unbounded pentagon/long-even domain, a stronger same-order triangle/even/transposition domain, and a separate exact reduction for two nonneighbors with comparable external neighborhoods. The short vertex branch supplements the main capacity work.

## 1. Frozen manuscripts and mathematical scope

| Manuscript | SHA256 |
|---|---|
| [Pentagon and competing source joint residual](../../../research/NARAYANAN_01_PENTAGON_JOINT_RESIDUAL.md) | `120d56f743f56c0e4d823ec3e57851a36e1104a1e32d054ad3c95a8a07ed6c4b` |
| [Four-cycle capacity and inverse identities](../../../research/NARAYANAN_01_PENTAGON_FOUR_CYCLE_CAPACITY.md) | `c5fdf1befe49d689a40fb3818e4d90cd9b987affff5ca63bb0dfbd3a1b8a0e28` |
| [Comparable two-nonneighbor correction](../../../research/NARAYANAN_01_NESTED_TWO_NONNEIGHBORS.md) | `4be9d91adae05c6fa57e00c381ba23fff11f6f146ccf85ba2866b9690ba24012` |

These are byte-exact copies of the final frozen inputs to fresh-context review. Draft-status wording in their headers is retained; completed reviews are recorded separately, rather than silently rewriting frozen input bytes. In the technical manuscript, the integrator revised only the §6 frontier discussion to acknowledge the author's later B-family extension. Its reviewer first verified the final hash, then checked that replacing precisely those paragraphs reconstructs the original `0dc00e20867098e7b82d655fc6198b8463833321c9a8a0fb4efe534bd93c4c7c` hash. No mathematical derivation changed in that revision. The technical review does not certify the separate B theorem; the main review covers it.

At n=e+5, e even and at least six, write A=Q3+R_(e+2), P=Q5+R_e, and B=Q3+R_e+one transposition, all full negative covers with empty residual paths. Normalize the old actual rows q to one, form the sixth-round triangle allocation, and normalize the admitted triangle actual rows Θ to one. The resulting actual residual σ is shared over P's four target spectra D/V/M/C and B's fifth spectrum J. Their new actual rows are Ψ and Ξ. The one fractional table proves Hall for every mixed subset of O union A* union P* union B*, where each star means actual row at least one.

For Δ(G)<=Δ and e>=8Δ+6, every A and P source qualifies. For e>=24Δ+20, every B source qualifies too. Positive-coefficient polynomial identities prove both unbounded parameter ranges. The first conclusion includes every even e>=6 when G is empty, without a finite-order endpoint. The same table admits chord-rich pentagons in the stronger h5 and h4 ranges, with the precise triangle-coverage qualification retained.

The V target has root+C4+C_e. Both old I identities are counted: Q3+R_e+one transposition has old whole row strictly below one in every graph, while the Q_(e−1)+C4+one-transposition identity must pay its actual eligible and normalized load. This yields a genuine V residual, not a permanently reserved pool. The e=6 C target contains two concrete five-cycles; both identities give ten inverse slots. A fixed chordless C5 component instead gives actual D inverse degree two and row 5/2. Removal of already-covered sources preserves compatibility with the earlier component map and arbitrarily many exterior odd cycles.

The vertex manuscript proves the exact correction

    D(G)=Σ c_X(S)D(B−S)+Σ d(T)d(W−T)+2Σ h_xy(T)H(B[W−T]),

with g_z(empty)=0 only for the auxiliary endpoint function. Comparable external neighborhoods make all d(T) have the same sign. An explicit three-branch residual injection preserves path directions and recovers its branch from the output. The xy edge adds a nonnegative direct term to this correction, not necessarily to the entire D(G). Hereditary deletion and the new induced-minimal-counterexample restriction follow. The bridge/C4-block corollary is credited as a new deletion derivation of an already solved old class.

## 2. Role-separated mathematical review

Three reviewers began from fresh contexts, verified frozen hashes before reading, derived the new claims independently and wrote diagnostic programs. They did not edit the manuscripts or rerun previous verification suites. These are same-model internal checks, not external peer review, priority certification, Lean proofs or CI.

- [Joint allocation review](review_joint/review.md), [checker](review_joint/check.py), [actual stdout](review_joint/stdout.txt): actual whole-row normalization, all five spectra, inverse recovery, old eligible source identities, the shared single-even and retained-transposition columns, both unbounded ranges, structural polynomial identities and admitted-source scope.
- [Four-cycle technical review](review_contract/review.md), [checker](review_contract/check.py), [actual stdout](review_contract/stdout.txt): both old I identities, actual eligibility filtering, four-slot V, eight-slot D, ten-slot equal-five C, degree-range algebra, and a deliberately witnessed component collision before the covered-source removal.
- [Nested-neighbor review](review_nested/review.md), [checker](review_nested/check.py), [actual stdout](review_nested/stdout.txt): exact exceptional-family decomposition, directions and empty segments, all three residual branches and inverse identities, xy toggle, P5 correction, and hereditary leaf-C4 deletion with correct historical attribution.

Acceptance applies to the stated partial claims. Review limitations retain old-certificate assumptions, actual-row qualification, global matching-table recovery, and the component/empty-path scope. No report certifies all graphs, the low-row sources, nonempty residual paths or the old bridge collision. The main review alone covers the B extension; the technical review's cross-reference is not a second proof of that theorem.

## 3. Executed diagnostics and their limits

The unbounded mathematics rests on common-column double counting, explicit reconstruction, exact polynomial positivity and hereditary induction. Reviewer scripts use fixed named local templates and exact integer/rational arithmetic with Python's standard library. They do not sweep graph orders or turn bounded cases into universal statements.

The nested diagnostic exercises 11 named formula cases. In its strict-inclusion example, all three map branches are nonempty, all 72 bad inputs have distinct outputs, and both inverse identities hold; the twelve unused singleton outputs equal the convolution. Adding xy changes the exceptional correction by exactly 2H(W), while the entire D can decrease because its first-line defect sum also changes. P5 still has correction −2 and incomparable neighborhoods. A bridge/two-C4 template validates the specified deletion predicates; the induction, not that example, establishes the unbounded class statement.

The technical checker explicitly exposes the excluded e=4 inverse multiplicity of eight, the allowed e=6 double-five multiplicity of ten, actual noneligible and eligible old sources, and the actual component-image collision before covered-source removal. These are targeted controls for identified proof risks, not an expanded finite conjecture table.

The main author's symbolic check initially compared expanded and unexpanded SymPy expressions by structural equality and stopped on an assertion. Replacing that check by expansion of their difference verified the same unchanged formulas. This is an author check-method correction, not independent or Lean evidence. Separately, the technical review's first attempted run stopped at its frozen-hash guard after the authorized §6 scope edit; it ran no mathematical checks. The final-hash run succeeded. Actual final stdout, not predicted output, is archived.

No Lean, Lake, CI or earlier-round verification suite was run in this checkpoint.

## 4. Public reproduction and publication verification

From the repository root, using Python 3 and its standard library:

```bash
python3 audit/narayanan01/round7/review_joint/check.py \
  --draft research/NARAYANAN_01_PENTAGON_JOINT_RESIDUAL.md \
  --technical research/NARAYANAN_01_PENTAGON_FOUR_CYCLE_CAPACITY.md \
  --repository-root .

python3 audit/narayanan01/round7/review_contract/check.py \
  --draft research/NARAYANAN_01_PENTAGON_FOUR_CYCLE_CAPACITY.md \
  --repository-root .

python3 audit/narayanan01/round7/review_nested/check.py \
  --draft research/NARAYANAN_01_NESTED_TWO_NONNEIGHBORS.md
```

The proof arguments are hash-bound; successful stdout is path-neutral. No command requires the original scratch directory. Do not redirect into archived logs. Each review-directory manifest is relative to that directory.

A separate fresh-context [publication verifier](verify_bundle/report.md) first checks the [frozen review input manifest](REVIEW_INPUT_SHA256SUMS.txt), actually runs the public commands, compares stdout bytes, and checks release scope, the unchanged target, protected files and historical HANDOFF bytes. The final [publication manifest](PUBLICATION_SHA256SUMS.txt) binds the delivered files and unchanged mathematical inputs, excluding itself. Historical manifests bind their own historical commits, not the new HANDOFF or STATUS.

## 5. Repository and Lean scope

[initial_state.json](initial_state.json) records exact branch, HANDOFF, protected main/PR5 and issue queries. The remote head matched the supplied sixth-round SHA. The latest-issues query returned 20 records and no newer relevant change; #20 remained latest with no comments. No issue was commented on or closed, and no external person was contacted.

The original Lean obligation remains:

```lean
def Conjecture : Prop :=
  ∀ n : ℕ, 1 ≤ n → ∀ G : SimpleGraph (Fin n),
    hamiltonCount G ≤ (loopedAdjacency G).permanent
```

This is the unrestricted open proposition's definition, not a theorem. `Narayanan01.lean` retains SHA256 `7f94301256a63220bdb1a581c5526f2e8bd76602a8e0899ff48fc2fc6fc230a9`. Its actual compiled evidence still covers the first-round interpretation/counting and n=1 result. No round-7 proof is Lean-verified; #20 remains an unfilled CI evidence gap.

Only HANDOFF, Narayanan STATUS, the three new manuscripts and round7 evidence change. Main stays at `f82d7321cad795548e12c22adcfe503092250e91`; PR5 remains open/draft/unmerged at `e9800af1bcff47dffb8afcf181f580f859370f96`. CRIM, root STATUS, all earlier proof/evidence files, Lean, Lake and workflows remain untouched. The immutable historical HANDOFF tail is 16619 bytes with SHA256 `1791c4e6d0f0ef09ceffb5e297e3a596acf4c97ae1da5e2e76565fcfc43641b4`.

## 6. First remaining obligation

Normalize admitted P* and B* rows by their actual Ψ and Ξ, then compute the new residual. Take remaining same-order B sources with Ξ<1 outside the old component extension. Their I and direct-release channels hit exactly the V and D pools now occupied by P. Direct B release has at most four legal inverse slots, not two: either output transposition can restore the triangle, with either direction. Prove a common mixed-source Hall bound or a reversible alternating-path rule paying for these sources and the old I simultaneously.

General Ψ<1 pentagons remain a main-family gap, and the earlier Θ<1 triangle obligation is not removed. Q7+R_e supplies another explicit unbounded frontier, but reserving a fresh single-even pool per odd length is forbidden by the old harmonic obstruction. The T35 overload, unbounded positive odd layers and K4–bridge–triangle mixed collision remain explicit. The comparable-neighborhood reduction does not solve the general incomparable correction. The highest goal remains unfinished; this is a continuation checkpoint.
