# Narayanan 0/1 — round 5 evidence index

Date: 2026-12-02 (UTC+8). Branch: `narayanan-01-20261201`.
Continuation baseline: `f0b4e7074e90e1d1d0e66e43ea56c4e147850555`.

**The original target for every n>=1 and every simple undirected G remains unfinished.** This checkpoint adds actual two-odd-cycle positive capacity, proves joint Hall on precise unbounded source domains, settles the complete-F one-odd total-capacity pressure at every odd size, and locates the need for further positive layers when the negative domain is enlarged. None of these statements replaces the original symmetric 0/1 conjecture with a density or source-domain restriction.

## 1. Exact manuscripts

The three research files are byte-exact copies of the independently reviewed author manuscripts.

| Published proof | SHA256 |
|---|---|
| [Direction-preserving odd split](../../../research/NARAYANAN_01_ODD_SPLIT.md) | `70eeb3ecc09261f56efe1497397b7e506eaa21e5320f991a6194a28cfd9c536c` |
| [Joint two-odd capacity](../../../research/NARAYANAN_01_TWO_ODD_JOINT_HALL.md) | `c2b55f3dfabdabb49eabf9631075bb30bb257e85d38402ca01642938010b87c2` |
| [Complete-F total capacity and layer obstruction](../../../research/NARAYANAN_01_TWO_ODD_TOTAL_CAPACITY.md) | `5b3094911bfbaa6fa9a1b6720dad1a9f5815016a2831fa077a77b933cc3924cd` |

The split proof uses the reduced common weight `1/D*`, with `D*=2ab+a+b+3[a=3]+3[b=3]`, so its row estimates leave explicit capacity for even-cycle contraction and two-transposition conversion. It proves an internal-degree sufficient condition `L>=17(2 ceil(δ/2)+3)` and, for a complete odd support, every odd `L>=23`. Neither condition limits the original conjecture.

The joint manuscript proves the new row criterion `K+S+C+P>=1` for the full union of eligible sources. Its all-even normalization contains the entire old Φ-qualified domain. In the original round-4 MAIN range, a precise inverse-preimage exclusion permits the source union `S0 union U` without spending T4/T6/T44 twice. It does not merge the separate Δ=4,k=6 T33 supplement.

The capacity manuscript proves that T0 union T2 is sufficient in total for ALL one-odd sources in complete F at every odd n>=7. It provides a deterministic global rank injection and inverse; that map is not direction-preserving and is not a proof of local Hall for arbitrary F. For ALL negative sources, restricting positive odd-cycle count to at most 2r fails at every odd n>=6r+7. Thus zero/two-odd positives fail for that enlarged source domain from n=13 onward.

These are separate, compatible scope statements. The total-capacity manuscript does not silently certify all sources for the joint local certificate. Standalone author-note discussions of remaining combined obligations must be read with the exact joint-domain theorem, not as a claim that the whole local Hall problem has been finished.

## 2. Role-separated independent reviews

Each reviewer began in a fresh context, checked its frozen input hashes before reading, wrote its own diagnostic program, actually ran it, and did not edit the author manuscript. The author and reviewer roles were separated. These are internal same-model checks, not external peer review, priority certification, Lean proof or CI.

- [Split review](review_split/review.md), [independent code](review_split/check.py), [actual stdout](review_split/stdout.log). It reviews the split/recovery, the weighted missing-chord budget and the complete-support estimates. It does not claim to certify the separate joint theorem. An initial query incorrectly imported an old auxiliary density hypothesis into the original problem; the reviewer explicitly withdrew it after checking the unrestricted target scope.
- [Joint review](review_joint/review.md), [independent code](review_joint/check.py), [actual stdout](review_joint/actualstdout.log). It reviews every channel, combined inverse capacity, the source criterion, new unbounded examples and exact preservation of the old main target pools. Old lemmas are used within their original scopes; their proofs and tests were not rerun.
- [Capacity review](review_capacity/review.md), [independent code](review_capacity/check.py), [actual stdout](review_capacity/check.stdout.log). It reviews the formal recurrence, all-size positivity, exact ranking/recovery and positive-layer cutoff, with the one-odd and all-negative source domains kept distinct.

No P0 or P1 was found in the frozen manuscripts' stated claims. The published reviews state their precise limits. The original all-graph objective, sources below the new criterion, multiple odd negative cycles and nonempty residual paths remain open. Existing limitations recorded as P2 are not silently promoted into proved results.

## 3. What was executed, and what proves the unbounded claims

The reviewer scripts attack bookkeeping and recovery on fixed local objects, exact algebra and finite implementations of the counting recurrences. They do not enumerate larger graph orders, re-run the first four research rounds or infer a theorem from successful finite tests.

| New diagnostic | Actual observation |
|---|---|
| Equal-length split inverse | 18 predecessors for a=3,b=3; 50 for a=5,b=5, exactly 2ab |
| Joint complete T33 target | 18 split, 6 contraction and 6 pair-conversion inverse sources; total weight 1 |
| Joint complete T35 target | 30 split, 8 contraction and 3 pair-conversion inverse sources; total weight 1 |
| Joint complete T55 target | 50 split and 10 contraction inverse sources; total weight 1 |
| Missing-edge and equal-length tests | Forward and reverse legality, no repeated actual output, and chord-budget overlap checked on prescribed templates |
| Complete odd support, L=23 | Exact row `5877719/5675648`; uniform proved lower bound `3574218890419/3460705836588>1` |
| Complete-F pressure, n=7 | T0+T2−S1 equals 1 |
| Complete-F pressure, n=13 | T0+T2−S1 equals 136740033; T0+T2−S_odd equals −3203199 |

The capacity reviewer also checked rank/ inverse-rank implementation against an independently ordered small permutation oracle and checked selected large-count block boundaries. Its full diagnostic scope is recorded in the review and raw stdout. These are checks of the implementation of an already explicit general recurrence, not a new table of graph cases and not the proof of the all-size result.

Universal claims rest on the manuscript arguments: exact inverse reconstruction, a single target-column bound across all origins, weighted missing-edge majorization, and a formal generating-function recurrence with an analytic induction. No new Lean/Lake or CI execution occurred.

## 4. Public reproduction

From a checkout root, using Python 3 and its standard library:

```bash
python3 audit/narayanan01/round5/review_split/check.py \
  --draft research/NARAYANAN_01_ODD_SPLIT.md \
  --baseline research/NARAYANAN_01_EVEN_SKELETON_HALL.md

python3 audit/narayanan01/round5/review_joint/check.py

python3 audit/narayanan01/round5/review_capacity/check.py \
  --draft research/NARAYANAN_01_TWO_ODD_TOTAL_CAPACITY.md
```

The split and capacity optional path arguments check the frozen proof hashes. The joint script models the local relations independently. None needs the original scratch paths. The programs write diagnostics to stdout; redirecting them is optional and should not overwrite the archived reviewer logs.

A separate fresh [publication verification](verify_bundle/) records actual execution of these public commands, byte preservation of all frozen inputs, scope/link checks, permitted changes and historical HANDOFF preservation. Its input manifest is [REVIEW_INPUT_SHA256SUMS.txt](REVIEW_INPUT_SHA256SUMS.txt). The final [PUBLICATION_SHA256SUMS.txt](PUBLICATION_SHA256SUMS.txt) binds the delivered files, including the verification output and unchanged Lean source, while excluding itself.

Reviewer-directory checksum files are provenance records relative to those directories; the capacity INPUT manifest also records its original reviewed paths. The final publication manifest is repository-root relative and is the portable delivered-byte check. Older rounds' manifests remain tied to their historical commits and cannot validate current HANDOFF/STATUS bytes.

## 5. Repository, issue and Lean evidence

[initial_state.json](initial_state.json) records the exact latest-issue and protected-ref queries. The research head was the given fourth-round baseline; the issue query returned 20 records with no later relevant update, and #20 comments were empty. No issue was commented on, closed or otherwise modified.

The original Lean obligation remains

```lean
def Conjecture : Prop :=
  ∀ n : ℕ, 1 ≤ n → ∀ G : SimpleGraph (Fin n),
    hamiltonCount G ≤ (loopedAdjacency G).permanent
```

It is a definition of an open proposition, not a theorem. `Narayanan01.lean` remains at SHA256 `7f94301256a63220bdb1a581c5526f2e8bd76602a8e0899ff48fc2fc6fc230a9`. Actual compilation evidence remains confined to the round-1 interpretation/boundary lemmas. No round-5 structural result is Lean-verified, and #20's CI evidence gap was not replaced with a success claim.

Only HANDOFF, Narayanan STATUS, the three new proof files and round5 evidence are changed. Main, CRIM, Draft PR #5, Lake, workflows and prior proof/evidence files are outside the change set. The retained main HANDOFF historical tail is exactly 16619 bytes, SHA256 `1791c4e6d0f0ef09ceffb5e297e3a596acf4c97ae1da5e2e76565fcfc43641b4`.

## 6. Exact continuation point

The first unbounded incomplete family is a triangle plus an arbitrary 2r-cycle, m=0,r>=3: the current common row is `2r/(14r−1)<1` even for complete F. Reallocate its shared T_(3,2r−1) target against all other inverse origins, and coordinate a new odd/even merge with the actual all-even capacity. A T35-only endpoint is already ruled out by exact source/target ratios.

Separately, a chordless odd cycle has no T2 target at all. Releasing a root and pairing alternating path edges gives actual all-even outputs, but recovering the original source and allocating shared T0 capacity remain missing. The old K4–bridge–triangle collision with its nonempty-path competitor is still unpassed.

This checkpoint is a handoff for continuing the original objective, not a solution announcement or a decision to stop the research.
