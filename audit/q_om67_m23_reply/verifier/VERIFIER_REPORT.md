# Independent verification of four frozen O-M67 / O-M23 manuscripts

## Verdict

**ACCEPT all four exact frozen manuscripts, relative to the fixed accepted mathematical contracts at commit `40ef6b9aef3663d4e1efbb1dd70541d7291ef0de`.**

Severity classification: **P0: none; P1: none; P2: none.** No mathematical correction or missing endpoint argument was found. The stated open research boundaries are retained below; they are limitations already acknowledged by the manuscripts, rather than defects in their claims.

This verdict comes from a fresh verifier with no inherited author/reviewer conversation. The verifier read only the four hash-verified manuscripts and their cited mathematical sources at the pinned commit. No author scripts, author observations, author execution outputs, reviewer scripts, reviewer reports, or sibling working directories were read. The independent code was written and actually executed in the verifier's own directory. The research repository was read only.

## Frozen inputs

Every following SHA-256 was recomputed and compared with its supplied value before the manuscript's contents were read. The executable repeats those comparisons before decoding the files.

| Manuscript | SHA-256 |
|---|---|
| `CRIM4_Q_O_M67_TERMINAL_TWO_SUPPORT.md` | `e5a45d2d15167d7a0f9f2c43b22585b1f406eca9427b7a6f0f4a8c87ab70789e` |
| `CRIM4_Q_O_M67_EVEN_REPLY.md` | `11c0e70a7e360f92a2c1b205c3940a149fb2dd3d3deb2c0a37fcf9dc248b3c64` |
| `CRIM4_Q_O_M67_TERMINAL_CANDIDATE_OBSTRUCTIONS.md` | `ddb094e50841ac84e5438e7b5b6831f7afdec4f5c57c2919f15314f6ccb873f3` |
| `CRIM4_Q_O_M23_M67_SHARED_REPLY.md` | `aa1a7a34c60b18a2374353782ce93969ca635db159008fb215ca12152978e155` |

The same T2 companion bytes are used in every dependent manuscript. The shared-reply proof imports T2 only; its certificate contains no call to the separate even Y theorem, its S/R supports, T3, or the terminal-candidate A/B families.

## What was independently implemented and measured

The verifier represents every coordinate as an exact affine integer expression. It independently generates every legal positive-coordinate decrement, every adjacent merge, and final deletion for the named sources. Leading zeros are trimmed only when decrementing the first coordinate creates them. Internal and terminal zeros remain. It then compares those generated raw operations with the explicit manuscript move tables.

Duplicate groups are checked as full tuples. Every pair of distinct displayed rows is compared by solving all affine coordinate equalities simultaneously over the stated infinite parity domain. This is an exact equation calculation, not a numerical parameter sweep.

For every child, the verifier derives its canonical boundary word directly from its increments. The old automaton module is parsed using Python AST solely to obtain its literal transition tuple and accepting-state set. That module is never imported or executed. The verifier follows the exact finite orbit under `EE`, including any transient, and checks every printed seed, prefix, suffix, and final-state claim against this independently derived profile.

Positive values are accepted only through an exact old theorem contract, an already completed new mex certificate, a fixed conjugation to an accepted position, or the explicitly ranked induction for the odd terminal candidate. A rejecting DFA state has no positive-nimber rule. A reply certifies only that its immediate source avoids the reply's value. The mex certificates require complete option coverage, every value below the proposed mex, and exclusion of that mex from every option.

| Manuscript | Complete tables | Raw operations | Distinct rows | Pair equations | Complete mex certificates |
|---|---:|---:|---:|---:|---:|
| Terminal-two supports | 2 | 17 | 12 | 30 | 2 |
| Even first-decrement reply | 4 | 47 | 34 | 145 | 3 |
| Terminal-candidate obstructions | 2 | 22 | 16 | 56 | 2 |
| Shared M23/M67 reply | 9 | 82 | 60 | 182 | 9 |
| **Total** | **17** | **168** | **122** | **413** | **16** |

The V table in the second manuscript is completely reconstructed, but its asserted conclusion is only `G(V) != 2`; it is not counted as an exact mex certificate.

The execution also records 116 infinite-domain word profiles, six fixed L2 child words, three fixed conjugations, 66 context-specific theorem applications, and 44 explicit reply/chain edges. These are counts of the verifier's recorded mathematical objects, not independent sampled tests or globally unique game positions. Of the 413 pair checks, 397 are impossible by length or inconsistent equations; the other 16 have the sole possible parameter value zero, outside their positive domains. There is no extra endpoint collision.

## Source-contract verification

Fifteen cited source files were retrieved with `git show 40ef6b9aef3663d4e1efbb1dd70541d7291ef0de:research/<name>`. Their bytes, hashes, and actual read commands are retained in `run01/pinned_sources/`, `SOURCE_HASHES.json`, and `run01/verification.json`. Mathematical input never comes from current HEAD. HEAD is recorded for provenance, without requiring it to remain at the pinned commit on replay.

The exact contracts checked by reading their source statements include:

| Source | Contract and domain actually used |
|---|---|
| `CRIM4_COMPOSITION_GAME.md`, §§1–2 | Canonical increment/word encoding and the three complete legal move types. |
| `CRIM4_Q_TERMINAL_TWO_SUPPORT.md`, §2 (6) | F1 even positive = 1; F2 odd positive = 1 and even positive = 2; actual parameter-one bases are included in the source. |
| `CRIM4_Q_D4_U1_OBSTRUCTION.md`, §4 (4)–(5) | F3 odd positive = 2 and even positive = 1; F4 odd positive = 1 and even positive = 2. |
| `CRIM4_Q_FOUR_LEFT_ONES_REDUCTION.md`, Part III hook input | `(1,0^k,t)` has value 3 when `k+t` is even and 0 otherwise, for `k>=0,t>=1`. |
| Same source, Part III §2 (2.3) | `(1,0,0,c,0)=1` for positive even c. |
| Same source, Part I §6 | `(2,0,0,t)=3` for positive odd t, and 0 for positive even t. The new fixed positive call is exactly t=3. |
| Same source, Part I §7 | The C-prefix F theorem at even `c>=4`, `q=0`, `k=1`; no arbitrary-prefix lift and no c=2 extension. |
| Same source, Part I §§4.1, 4.3 | Uold `(3,0,c,1)=2` for even `c>=2`; Wold `(3,0,t,0,1)=2` for odd `t>=3`. |
| `CRIM4_Q_POSITIVE_AUXILIARY_LEMMAS.md`, Theorem 3 | The specific OAE-melded suffix `(t,1^n,0)` is one for odd `t>=3`, odd `n>=1`. |
| `CRIM4_Q_O_D6_FIRST_DECREMENT_OBSTRUCTION.md`, §4 (11), §6 (12) | A3 even `c>=2` = 2; the old T family odd `t>=3` = 2. |
| `CRIM4_Q_O_D6_FOUR_ZERO_REPLY_OBSTRUCTION.md`, §3 (3) | `(1,0,0,0,0,c,2)=1` for even `c>=2`, with its real c=2 argument. |
| `CRIM4_Q_TWO_LEFT_ONES_LEMMAS.md`, §§2.3–2.4 | The odd S2 rectangle and the bare/S2 terminal-two families at odd parameter at least 3; all fixed uses are exactly parameter 3. |
| `CRIM4_Q_ORIGINAL_D4_REDUCTION.md`, §7 | EvenL `(2,0,0,c,1)=1` only for even `c>=4`. |
| `CRIM4_Q_SECOND_ZERO_LAST_REPLY.md`, §2 (2) | Dold `(2,0,0,t,1)=2` for odd `t>=3`. |
| `CRIM4_Q_THREE_TWO_ZERO_ROW.md`, (1) | `(3,0,0,t)=2` for every positive odd t. |
| `CRIM4_Q_LEFT_ZERO_BOUNDARY.md`, §3 (4) | Mone `(1,2,0,t,1)=2` for odd `t>=3`. |
| `CRIM4_Q_D4_O_TWO_REDUCTION.md`, current update and §5; `CRIM4_Q_FAMILY_SYMBOLIC_REDUCTION.md`, §32 | The accepted six-row noncentral residual, real O1=2 base, central decreasing reply, and unchanged original-parent counts. |

The actual OAE prefix in the new R proof is `(2,0,0,0)`. Independent reconstruction gives top-to-bottom rows `(2,2,2,2)` and left-to-right column heights `(4,4)`. The required odd-indexed entries are even. The invoked suffix is exactly `(c-1,1,0)`, so the least application is odd parameter 3 and n=1. The argument does not assert that OAE prefixes preserve arbitrary positive values.

This verification checks the exact cited contracts and their substitutions. It does not re-audit every transitive proof behind those already accepted inputs.

## Endpoint and dependency findings

### Terminal-two supports

The complete certificates establish

`G(1,0,0,c,2)=1` and `G(1,0,0,0,c,2)=2` for every even `c>=2`.

The central child of the first family has the genuine transient printed in the manuscript. Prefix `ENNN` reaches state 3; the c=2 seed `E` reaches 6; one `EE` reaches 11; subsequent `EE` fixes 11. Suffix `NEEN` gives final state 5 at c=2 and 12 at every even c>=4. Both reject. The exclusion of value one instead uses the legal reply to F2(c−1)=1, including F2(1).

For the second family's central child, `ENNNN` reaches 7, the first E reaches 8, `EE` fixes 8, and `NEEN` ends at accepting state 2. This includes the actual parameter-one child at c=2. The T3 proof uses F3(2) and the newly completed T2(2); it does not invent a T2/T3 value at zero.

### Separate even Y proof

The all-P S certificate gives one; the R certificate then gives one; the complete Y certificate gives

`G(1,1,0,0,0,c,1,1)=2` for even `c>=4`.

All c=4 applications are within the exact old domains: odd T at 3, C-prefix F at 4, A3/F4 at 4, F3 at 5, and T3 at 4. There is no even-Y induction descending to c=2. The literal V D3 edge reaches Y and therefore excludes V from two. The additional stated P rows in the complete V inventory were also independently checked, although they are unnecessary for this one-edge exclusion.

### Terminal-candidate proofs

Both fixed conjugations were reconstructed independently in two ways: transpose the actual partition, and reverse/swap the canonical word.

`(1,0,1,0,0,1,1) ≅ (1,1,3,2)` and `(1,0,1,0,0) ≅ (3,2)`.

The accepted terminal-two contracts at parameter 3 give the actual A1 and fixed deletion target value two. The odd induction decreases parameter by exactly two and rank `(t−1)/2` by exactly one; the first step reaches A1. The even B proof at c=2 invokes that same A1 through its actual decrement. Its central zero child uses the exponent-one DFA seed. These certify the stated A odd-positive and B even-positive formulas without an even-A value assumption.

The two terminal obstructions are source-specific one-step replies from the candidates. They remain two-edge paths from V and do not themselves give a direct V value-two option.

### Shared M23/M67 reply

The new fixed base is valid:

`(2,0,0,1,1) ≅ (1,1,3,0)`.

The source's bottom-to-top row lengths are `(2,2,2,3,4)`; the conjugate's are `(1,2,5,5)`. Both the partition transpose and boundary-word transformation give the manuscript's exact conjugate. The accepted odd S2 rectangle theorem at parameter 3 supplies value two. The six-row fixed L2 mex then gives `G(2,0,0,2,1)=1`.

The later L call is an explicit exhaustive assembly: c=2 uses this new fixed proof, while even c>=4 uses the old EvenL theorem. The old theorem's lower bound remains 4.

The shared S theorem includes t=1. Its central child `(3,0,0,t−1,1,0)` has seed exponent zero: prefix `EEENNN` reaches 2, `EE` fixes 2, and suffix `NENN` ends at 2. The three internal zeros at t=1 remain present. The even B proof therefore has valid S1, T2, and L2 applications. The odd B proof at t=3 then legitimately uses B2. No B1 value or mutual parity induction is assumed.

The final shared A certificate proves

`G(1,2,0,0,c,1,1)=2` for even `c>=4`.

Its c=4 central reply is B3, supported by the actual L2 → B2 → B3 chain. I and Q use old EvenL only at c>=4. No shared-A value at c=2 is asserted or needed.

## Exact scope after combining the accepted results

For odd d>=3, both actual O children have a single legal move to the shared value-two family at c=d+1:

`(1,2,0,0,1,d,1,1) --M56--> (1,2,0,0,d+1,1,1)`;

`(1,1,1,0,0,d+1,1,1) --M23--> (1,2,0,0,d+1,1,1)`.

Thus the newly closed noncentral O rows are exactly **M23 and M67**. M67 also has the independently established D3 reply to even Y. These two justifications do not count as two different O rows.

Starting from the six-row accepted residual, the combined remaining noncentral rows are **D2, D8, M12, M89**. At an arbitrary fixed odd d>=3 the central child remains a fifth condition. At d=3 its actual O1=2 reply resolves that central condition, leaving four. At larger d, the reply to O(d−2) remains conditional on that smaller O value being proved first. The separate even-Y manuscript's five-row list is its valid intermediate reduction before adding the shared proof.

No O=2 theorem, original D4 exclusion, original-parent equality, general Q=3 theorem, or staircase formula follows from these manuscripts. Original-parent counts remain **13/18** for odd d>=5 and **12/18** at d=3.

## Actual execution and replay

There was one mathematical-verifier execution, with no failed development run:

- Start: `2026-11-30T20:38:10.171864+00:00`.
- End: `2026-11-30T20:38:10.309127+00:00`.
- Exit status: `0`.
- stdout: 4,351 bytes, SHA-256 `d989396984859b77607c34e67375a84ce3ebf499072d4f8c52b265ee462487f8`.
- stderr: 0 bytes, SHA-256 `e3b0c44298fc1c149afbf4c8996fb92427ae41e4649b934ca495991b7852b855`.
- `verify_om67.py`: SHA-256 `49e09a26c274fe26350738a87291bb88d19a67297fbfceb9cca102c6737f030e` before and after execution.
- `run_verification.py`: SHA-256 `ef952e918f4e67cf76084113daea694eac82ccf6bbd7e1cddd54ee331b46a7fe`.
- `run01/verification.json`: SHA-256 `dd7fd5cee66ec2fad5218bc191f1a1373977b4341f84950581be21cb00442acf`.

The exact executed wrapper command was:

```bash
python /workspace/scratch/41e6a1a96562/verifier_om67_fresh/run_verification.py --repo /workspace/scratch/41e6a1a96562/open-math-research --proof-dir /workspace/scratch/41e6a1a96562/om67_frozen_inputs --output-dir /workspace/scratch/41e6a1a96562/verifier_om67_fresh/run01
```

`run01/execution_record.json` records the actual absolute Python interpreter and child argv, stream hashes, timestamps, and exit status. `run01/verification.json` records every generated table, all pair equations, all canonical-word profiles, complete mex certificates, theorem-domain applications, fixed conjugations, and literal replies. Raw pinned source bytes are the saved stdout of the recorded `git show` commands.

For publication replay, preserve the two script bytes and their adjacency, then pass the actual final locations:

```bash
python FINAL_VERIFIER_DIR/run_verification.py --repo REPOSITORY_DIR --proof-dir REPOSITORY_DIR/research --output-dir NEW_EVIDENCE_DIR
```

The four mathematical manuscript files in `REPOSITORY_DIR/research` must retain the frozen bytes listed above. `NEW_EVIDENCE_DIR` should be a new directory outside the read-only input repository. The executable always reads old mathematical input with pinned `git show`, while recording whatever current HEAD it observes. It does not require current HEAD to equal the old input commit.

`SHA256SUMS.txt` binds the final scripts, this report, the source-hash ledger, and the single actual run directory. Temporary duplicate source copies used during reading are excluded and removed; the reproducible pinned source bytes remain under `run01/pinned_sources/`.

No SG evaluator, recursive game-tree expansion, parameter sweep, old mathematical checker/test execution, or CI was used.
