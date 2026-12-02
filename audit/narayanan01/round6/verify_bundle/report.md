# Round 6 publication verification

Date: 2026-12-02. Role: fresh-context publication verifier.

**Verdict: APPROVED within the frozen partial-result publication scope. No P0 or P1 publication blocker was found. The original all-graph Narayanan objective remains UNFINISHED.**

This report verifies the frozen publication claims, reproduction commands, and repository boundaries. It does not independently re-audit the whole mathematical history or replace the three mathematical reviews. The verifier did not author the manuscripts or their reviews. This is same-model internal role separation, not external peer review, different-model certification, priority certification, Lean verification, or CI evidence.

The inspected snapshot is branch `narayanan-01-20261201`, with HEAD and continuation parent both `be77b0319971dd60082dd3390b81e31191ef9334`. At this snapshot, the current publication files were working-tree additions/edits and the final publication manifest and copied verifier report were prospective release artifacts. The verifier made no repository edits or network requests.

## 1. Frozen-input gate

Before reading the handed-off artifact contents, the verifier ran from the repository root:

```bash
sha256sum audit/narayanan01/round6/REVIEW_INPUT_SHA256SUMS.txt
sha256sum -c audit/narayanan01/round6/REVIEW_INPUT_SHA256SUMS.txt
```

The manifest SHA256 was exactly

```text
94fd24d77db2e4cda7f4257aa8094cb3fc1deb7d9c07c3c61d9257efac785718
```

Both commands exited 0. **All 27 frozen entries matched before their contents were read.** A final input-only recheck also exited 0 with all 27 entries unchanged. The three reviewer-directory manifests were checked from their respective directories with `sha256sum -c SHA256SUMS.txt`; all nine bound report/script/stdout files matched.

The three manuscript identities were:

| Manuscript | SHA256 |
|---|---|
| `NARAYANAN_01_TRIANGLE_EVEN_RESIDUAL.md` | `7e32c82e61a6fba81f394080c0d8e8e26dce85d48627cff5f02e602ce55f8d6b` |
| `NARAYANAN_01_MERGE_AND_MATCHING.md` | `28a97152f45a707cacbfa71af34dd6b470376d2ccc1b7b2629fe251d5b07e316` |
| `NARAYANAN_01_NEAR_UNIVERSAL_REDUCTION.md` | `16aa80c2818df0916d2a636b4450d72670547bbe314d1b8eb7aedf542dbeefc5` |

The manuscripts retain their original drafting-status sentences. The [evidence index](../README.md) correctly explains that completed review status belongs to the separate reports rather than being retroactively inserted into the frozen author manuscripts.

## 2. Exact public reproduction

The following three commands were extracted from the frozen README and actually executed, unchanged, from the checkout root `/workspace/scratch/narayanan-round3-20261201/open-math-research`:

```bash
python3 audit/narayanan01/round6/review_main/check.py \
  --draft research/NARAYANAN_01_TRIANGLE_EVEN_RESIDUAL.md \
  --merge research/NARAYANAN_01_MERGE_AND_MATCHING.md

python3 audit/narayanan01/round6/review_merge/check.py \
  --draft research/NARAYANAN_01_MERGE_AND_MATCHING.md \
  --main research/NARAYANAN_01_TRIANGLE_EVEN_RESIDUAL.md \
  --repository-root .

python3 audit/narayanan01/round6/review_vertex/check.py \
  --draft research/NARAYANAN_01_NEAR_UNIVERSAL_REDUCTION.md
```

Each command ran once for this verifier. Standard output and standard error were captured without editing or overwriting the archived reviewer logs. The interpreter was Python 3.12.16; optimization was disabled (`sys.flags.optimize == 0`, `__debug__ == True`), so Python assertions were active.

| Command | Exit | Stderr bytes | Stdout bytes | Exact comparison with reviewer stdout |
|---|---:|---:|---:|---|
| Main capacity | 0 | 0 | 2,229 | Byte-identical |
| Merge/matching | 0 | 0 | 2,988 | Byte-identical |
| Vertex reduction | 0 | 0 | 6,915 | Byte-identical |

The respective stdout SHA256 values were:

```text
main    678f8b2f35ad36a2a5606ea7ef89b7cc573303bfb9c73dfc821c07fd3a54b516
merge   0cf526ecc5defa48e4b7f94cae9b3b0edc3e43f7ce83f8347337298597efe5d3
vertex  6b16559f9bfbdf4226ca3596ddf4621f1cd839f6c68e0bf2034b0c6ba53d81d4
```

Full outputs, exact commands, exit codes, and guard observations are in [raw_run.log](raw_run.log). [results.json](results.json) includes the output text and hashes, all frozen-input identities, per-file parent comparisons, and the structured verdict.

### What the printed results actually establish

The outputs contain observed values and reconstruction checks, not only a success label:

- The main run prints the ten exact positive polynomial coefficients, the complete-support coarse row sum `141/70`, D/C/M forward and inverse counts for the named objects, old-source eligibility, actual normalized residuals, and the K9 row `Theta=801/238`.
- The merge run prints the fixed-length and all-length inverse counts, direction recovery, repeated even-support recovery, missing-edge losses, the `31/28` harmonic threshold value, the factorial matching burden, and the named isolated-component collision checks. Its example retaining four positive odd cycles is explicitly separated from the argument allowing arbitrarily many such cycles.
- The vertex run prints 17 named map/count cases, 884 cycle-cover objects, 539 pair-map sources, and 486 restricted hereditary identities on four named complement-core examples. Empty paths, singleton exceptions, internal occurrence of the nonneighbor, and the P5 correction `-2` are visibly exercised.

The verifier read these captured outputs. A separately delegated fresh-context read-only inspector also verified the same input gate, read all three scripts in full, and mapped their calculations to the corresponding reports and stdout. That inspector did not execute scripts or modify files. The exact public executions and repository guards above were performed by this verifier.

The scripts use only standard-library imports, exact integer or rational arithmetic, deterministic named objects, and read-only document hashing. They have no repository imports, network/subprocess calls, or filesystem writes. README's explicit arguments remove dependence on the authors' original scratch paths. Some printed threshold statements summarize elementary consequences proved in the reviews; they are not additional parameter sweeps. These programs provide diagnostic evidence for local counting and algebra, not an all-graph proof.

## 3. Publication-scope comparison

The current HANDOFF, STATUS, and README were compared with the three frozen manuscripts and their separate [main](../review_main/review.md), [merge](../review_merge/review.md), and [vertex](../review_vertex/review.md) reviews. No new theorem scope or completed obligation was introduced by the publication summaries.

| Publication claim | Verified scope correspondence |
|---|---|
| Original target | Every integer `n>=1`, every simple undirected graph, `C(G)=per(I+Adj(G))`, directed Hamilton vertex orderings with reversals separate, no final-to-first edge condition, and `H(K1)=1`. The internal empty-graph convention does not alter this target. |
| Old certificate retained | `O=U5`, or `S0 union U5` only under the original MAIN assumptions and existing target-spectrum separation. MAIN is used on S0 and fifth-round weights on U5 minus S0. The separate T33 supplement is not silently included. |
| General new Hall statement | Normalize each actual old row; compute actual column residuals; admit only the A_e sources with exact new row `Theta>=1`. D/C/M use distinct actual target spectra and complete legal inverse slots. This is one joint weighted relation. |
| Whole unbounded triangle family | Empty residual path, one directed triangle, one even e-cycle, no transpositions; even `e>=max(6,5Delta+2)` with `Delta(G)<=Delta`. Complete F includes every even `e>=6`. The no-(e-1)-cycle corollary is separately stated without a degree bound. |
| Four complete competing families | Full old-competitor eligibility is claimed only under the old split theorem's displayed sufficient range, or complete F with even `e>=24`. Smaller ineligible old competitors are not advertised as covered. |
| Recovery | Inverse slots support the degree count and a deterministic global matching table. Publication does not upgrade this to a slot-free local injection. |
| Merge and matching limits | Fixed odd length costs at most `2c` slots per concrete c-cycle; all odd lengths cost `c(c-4)`. The harmonic and factorial obstructions restrict selected target pools or recovery rules; they are not counterexamples to the original inequality. |
| Odd-component compatibility | The existing direction-root operation is credited to prior work. New compatibility concerns identifiable entire chordless odd components and full covers with empty residual path. Already covered sources are removed, and arbitrary even numbers of exterior odd cycles are retained. |
| Vertex reduction | Exact complement-degree-zero/one defect recurrences, complete path-pair inverse, unique singleton exception, and hereditary complement 2-core equivalence. The endpoint condition allows x internally. The negative P5 correction is an obstruction to a nonnegative correction shortcut, not to the original target. |
| Evidence | Written arguments support the unbounded conclusions; fixed/template computations diagnose bookkeeping risks. Same-model role separation, old dependencies, and historical Lean evidence are explicitly distinguished. |

The three fresh-context mathematical reports accept their respective frozen partial claims and record no P0/P1 findings. This publication verifier confirms that the summaries stay within those accepted scopes. It does not convert those reports into a new independent certification of all old results.

### Remaining obligations are explicit

The publication retains the uncovered `Q5+R_e` family and the need to share its single-long-even columns with the already admitted `A_(e+2)` family at the same total order. Its direct matching replacement has inverse burden eight and source/target ratio `8/5`; the publication does not spend a fresh `2c` budget separately for every original odd length.

The general `Theta<1` triangle sources, multiple odd negative cycles, unrestricted positive layers, nonempty residual paths, and the K4-bridge-triangle benchmark remain unresolved. The complement 2-core reduction is supplementary; its two-nonneighbor signed correction can be negative. None of these gaps is replaced by a stronger claim in HANDOFF, STATUS, or README.

## 4. Repository and exact-target guards

The parent tree has 233 tracked files. The verifier obtained its exact blobs through `git ls-tree -rz --full-tree` and `git cat-file --batch`, compared worktree bytes directly, and checked executable/symlink modes. **All 231 protected tracked files matched the parent byte for byte and in mode.** The only changed parent-tracked files were the authorized HANDOFF and Narayanan STATUS.

Untracked additions were confined to `audit/narayanan01/round6/**` and the three named new manuscripts. There were no extra indexed additions and no unauthorized changes. All per-file comparisons are retained in results.json. This comparison includes old research/evidence files, Lean source, Lake configuration, workflows, and every other tracked file, without rerunning their proofs or programs.

The exact STATUS section from `## 1. Exact fixed target` to immediately before `## 2.` was byte-identical to the parent:

```text
bytes:   1237
SHA256:  9811081f9a210cc6b37fc58f57c14f67929c889a4eeeab9291965e91c5990581
```

The protected `Narayanan01.lean` hash remained:

```text
7f94301256a63220bdb1a581c5526f2e8bd76602a8e0899ff48fc2fc6fc230a9
```

No new Lean run was made. The unrestricted `Conjecture` remains an obligation definition, and the publication retains the historical round-1 interpretation/counting and n=1 evidence without claiming new structural formalization or CI.

The historical HANDOFF tail, beginning at the final `## Current live state` and ending at EOF, matched both the parent and the supplied protection values:

```text
bytes:   16619
SHA256:  1791c4e6d0f0ef09ceffb5e297e3a596acf4c97ae1da5e2e76565fcfc43641b4
```

No main, CRIM, PR #5, issue, or network mutation was performed by this verifier. Frozen `initial_state.json` records the publisher's initial remote observations. This verifier did not independently refresh those external states and does not claim that local file comparison proves remote state.

## 5. Relative links and severity findings

The relative-link check covered nine current publication/manuscript/review Markdown files and 48 relative-link occurrences. It found no unexpected missing link in current content.

| Severity/status | Finding | Disposition |
|---|---|---|
| P0 | None. No frozen publication claim was shown false within this verification scope. | No redraft requested. |
| P1 | None. Public commands reproduce exactly, and no unauthorized mutation or undisclosed scope expansion was found. | No blocking correction. |
| P2, acknowledged scope | Old mathematical inputs remain dependencies; the all-graph target and stated frontier obligations remain unfinished. | Retain the explicit limits. |
| P2, inherited wording | The byte-retained target section says “left-hand permanent count” although the displayed inequality is `H(G)<=C(G)`. The definitions and target inequality are unambiguous and unchanged. | This is inherited editorial wording, not a new round-6 result or target drift; no repository edit was made. |
| P2, inherited historical links | `research/CRIM4_COMPOSITION_GAME.md`, `research/CRIM4_ONE_DOMINO_OPTIONS.md`, and `research/CRIM4_T_FAMILY_OPTION_AUDIT.md` are missing links within the immutable historical HANDOFF tail. | Recorded without repairing the tail or restoring CRIM. |
| Prospective assembly artifacts | README links to `verify_bundle/report.md` and `PUBLICATION_SHA256SUMS.txt` were intentionally prospective at this snapshot. | They are expected publisher assembly steps, not broken current mathematical content. |

## 6. Delivery and limits

The verifier wrote only this bundle outside the repository: `report.md`, `results.json`, `raw_run.log`, and `SHA256SUMS.txt`. The bundle manifest binds the first three files, excluding itself. The publisher is responsible for copying the exact bundle into the round-6 evidence directory and creating the final publication manifest binding the delivered files, including verifier outputs and unchanged Lean source, excluding that publication manifest itself.

This report does not claim that the prospective release manifest already existed, that a commit was created, or that a remote release was read back. Those are later publication steps. Historical manifests retain their historical meaning and were not treated as current seals for edited HANDOFF/STATUS.

No old-round suite, Lean/Lake command, CI workflow, growing graph-order enumeration, new optional test campaign, or network operation was run. Once the exact reproduction and bounded guards succeeded, verification stopped. The result supports publication of the stated partial checkpoint, with the original mathematical objective still unfinished.
