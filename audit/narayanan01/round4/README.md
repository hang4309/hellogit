# Narayanan 0/1 — round 4 evidence index

Date: 2026-12-02 (UTC+8). Branch: `narayanan-01-20261201`.
Continuation baseline: `1fe7efee57076d13514481855fd788df165677ed`.

**The original all-n, all-graph symmetric 0/1 target remains unfinished.** The new results are unbounded joint Hall theorems for precise source domains and strict obstructions to two restricted target choices. Fractional weights belong only to auxiliary Hall certificates. No new Lean/Lake or CI run, external peer review, or originality claim is made.

## 1. Final proof files and byte binding

The published files are exact byte copies of the final manuscripts reviewed below.

| Published proof | Original reviewer input | SHA256 |
|---|---|---|
| [User pentagon A/B lemma](../../../research/NARAYANAN_01_PENTAGON_AB.md) | `pentagon_verify/note.md` | `3d7fa0b20160026616405233dd7bee1827d19084d5e7a7d0697d4f18114d7c20` |
| [Joint S3/S5/S34 capacity](../../../research/NARAYANAN_01_MIXED_34_HALL.md) | `mixed34/note.md` | `db6c18d4eda0cd7d9929fe6610bc5d438df2a3b5e897c54edbaabd65b3a7c4dc` |
| [General even spectrum and target obstruction](../../../research/NARAYANAN_01_EVEN_SKELETON_HALL.md) | `even_skeleton/note.md` | `8ce1b62665642bc131c0044257aae50c7158f4fa88cfeaebbca95c2866c45fa4` |

The pentagon result proves a single mixed q=0/q>0 weighted Hall relation for Δ>=3,k>=Δ+2. Its “24 cycles” means all directed Hamilton pentagons on the same five-set, including different cyclic orders.

The main three-family result covers Δ>=5,k>=Δ+2, and sums S3/S34 on each T4 and S5/S34 on each T6. The T4 direct-release denominator uses the actual target matching, which closes the Δ=5 boundary with the lower-bound minimum 57/56. This value is the minimum of a relaxed analytic lower-bound expression; no extremal source attaining it is claimed. The manuscript also states precisely limited Δ=4 extensions.

The general spectrum theorem sums all possible modified-cycle identities at a target. Its qualifying condition does not reserve additional capacity for source families outside that theorem. It is a separate certificate; its matching cannot simply be overlaid on the three-family matching.

The all-even-target obstruction is proved for every odd n>=7 in the complete complement, with an unbounded source/target ratio. It disproves a target restriction, not Narayanan. In the empty original graph, longer residual paths cannot supply the missing capacity: positive objects containing two odd cycles are necessary.

## 2. Role-separated mathematical reviews

The main proof drafter did not run code. The executions below belong to the reviewers and must not be attributed to that drafter. Reviews used fresh contexts, checked input hashes before reading, and did not modify their input files. These are internal same-model role-separated checks, not external or formal certification.

- [Pentagon / even-spectrum review](review_spectra/review.md), [independent code](review_spectra/check.py), [actual stdout](review_spectra/stdout.log). It independently reviews both inputs and their unbounded arguments; it does not certify the separate three-family manuscript.
- [Three-family review](review_joint/review.md), [independent code](review_joint/check.py), [actual stdout](review_joint/check.log). It reviews the joint certificate, its L5 invocation, Δ=4 additions and old bridge limits. L5's full proof is covered by the preceding independent review.
- The original independent check of the user candidate is also archived: [fixed-template code](pentagon_verify/check_local.py), [actual stdout](pentagon_verify/check_local.log). The later pentagon reviewer did not read or run this code.
- Each reviewer directory retains its supplied SHA256 manifest. These are provenance records; [PUBLICATION_SHA256SUMS.txt](PUBLICATION_SHA256SUMS.txt) is the final root-relative publication manifest.

No P0 or P1 was found in the frozen mathematical claims. The joint review records the declared dependence on L5 and unresolved domains as P2 limits. The pentagon/spectrum review found no additional defect in its restricted claims. These verdicts do not assert that the original goal is complete.

## 3. Actual local observations

All universal claims rest on the symbolic proofs. Programs inspect fixed local direction/counting relations, prescribed missing-edge templates and exact formulas; they do not enumerate larger graph orders or replay earlier rounds.

| Fixed diagnostic | Observed result |
|---|---|
| Pentagon, full local target | 288 actual q=0 input edges, base total weight 12 |
| Pentagon, one missing internal chord | 144 q=0 plus 5 q>0 inputs, base total weight 11 |
| Existing 4+6 target spectrum | 8 triangle-source and 12 pentagon-source inverse neighbors; total load 19/30 at m−Δ=2 |
| Existing two-4-cycle spectrum | 16 inverse neighbors, including both new-cycle identities; total load 2/3 at m−Δ=2 |
| Joint T4 in complete fixed template | 8 S3 and 10 S34 direct-release sources, combined load 1 |
| Joint T44 in complete fixed template | 8 A plus 8 B inverse sources, combined load 1 |
| Joint T6 in complete fixed template | 12 S34 and 288 q=0 S5 sources, combined load 1 |
| Joint T6 in a specified missing-edge template | 168 q=0 plus 2 q>0 S5 sources, base S5 weight 9; combined load 41/57 |
| Legal target with a=0 | No direct-release S34 incoming edge and no division by zero |
| Old bridge example | Three S3 lifts degree 0; six S34 degrees (T44,T6,D,T33)=(0,0,3,4) |

The old nine-source definition is the historical A_D=(D union {(456)},empty), with D running over the six directed 4-cycles and three double transpositions on 0123. See the unchanged [local switching obstruction note](../../../research/NARAYANAN_01_LOCAL_SWITCHING_OBSTRUCTIONS.md). B has residual path [0,5] and remains outside the new source domain. Nonzero D/T33 outputs for some old sources are not a joint matching of the old collision.

## 4. Reproduction from the published checkout

Use Python 3 and its standard library, from repository root:

```bash
python3 audit/narayanan01/round4/review_spectra/check.py \
  --pentagon-note research/NARAYANAN_01_PENTAGON_AB.md \
  --even-note research/NARAYANAN_01_EVEN_SKELETON_HALL.md

python3 audit/narayanan01/round4/review_joint/check.py
```

The first command checks both supplied manuscript hashes before its diagnostics. The second is a self-contained independent local model; it reads no author implementation or files. Neither command changes the checkout or overwrites archived logs.

The [separate publication verification](verify_bundle/) records one actual execution of these public commands, its raw output and exits, frozen-input preservation, current scope, and historical HANDOFF-byte preservation. The review-input manifest was frozen before that pass. Its expected future output directory and the final publication manifest are completed only after the pass returns.

## 5. Git, issue and Lean scope

[initial_state.json](initial_state.json) records the exact latest-issue queries and their result counts. The first query returned 20 issues/PRs with no item newer than the round-3 check; #20 remains open and its comments remain empty. This round posted or closed no issue/comment and did not reconnect email.

The original all-domain Lean proposition remains unchanged. `Narayanan01.lean` still has SHA256
`7f94301256a63220bdb1a581c5526f2e8bd76602a8e0899ff48fc2fc6fc230a9`.
Only the genuinely compiled round-1 interpretation/boundary lemmas retain that historical compilation status. All round-4 structure proofs are unformalized.

The #20 CI configuration gap remains an evidence limitation. No Lake/CI or Main change was made to substitute for mathematical progress, and no Narayanan CI success is claimed.

Only HANDOFF, Narayanan STATUS, the three new research notes and round4 evidence are changed. Main, CRIM and Draft PR #5 remain outside the mutation scope. The historical main HANDOFF payload remains exactly 16619 bytes, SHA256 `1791c4e6d0f0ef09ceffb5e297e3a596acf4c97ae1da5e2e76565fcfc43641b4`.

Earlier publication manifests bind their historical commits and cannot validate the new HANDOFF/status bytes. The new publication manifest covers current handoff/status, the three exact proof copies, unchanged Lean source and round4 evidence, excluding itself.

## 6. Unfinished objective

The Δ=4,k=6 chordless-four-cycle S34 boundary, the low-Δ original mixed boundary, source spectra below the general Φ condition, other long-cycle combinations, multiple odd cycles, nonempty residual paths, and their target competition are still open in this work.

The next unbounded structure step recorded in HANDOFF is a joint 3+6 / 5+4 allocation using the same T35 layer, coordinated with the other actual output types. Its Hall inequality has not been proved here. This checkpoint is a continuation point for the original objective, not a declaration that research is finished.
