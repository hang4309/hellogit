# Independent Verifier verdict: the O terminal-reply manuscript

## Verdict and exact acceptance boundary

**ACCEPT for the mathematical statements and domains below. P0: none. P1: none. P2: the acknowledged residual obligations remain open.**

For every odd integer `d >= 3`, the frozen manuscript correctly proves

\[
G(1,1,1,0,0,1,d,1,0)=1,
\qquad
G(1,1,1,0,0,1,d,1,1)\ne1.
\]

It also correctly substitutes that second result into the accepted H equivalence:

\[
G(H_d)=1\iff G(S^{end}_d)\ne1\ \text{and}\ G(R_d)\ne1,
\]

where

- `H_d=(1,1,1,0,1,1,d,1,1)`;
- `S_end_d=(1,1,0,1,1,d,1,1)`;
- `R_d=(1,1,1,0,1,1,d,1)`.

This verdict does not assign an exact positive value to O, does not prove either remaining endpoint condition, and does not establish H's value or close the original D4 obligation. Those are explicit limits of the accepted statement, not hidden exceptions.

## Independence, object binding, and permitted method

This fresh-context Verifier received the task specification and the named frozen manuscript. I did not read the current author's programs, logs, exploratory outputs, or a current Reviewer verdict, and I did not execute any author program. The manuscript's own assertions about its runs were not used as evidence. I read the accepted source mathematics at the pinned commit and reconstructed the allowed local objects in a new verifier program.

The target bytes were hashed before their text was displayed:

`CRIM4_Q_D4_O_TERMINAL_REPLY.md`

`50760575ade89e4663358b1143f1291f8bf274f3b5c8b96e344b9ab88f41e206`.

The accepted repository HEAD was independently observed as

`629f24039300527772a9952a8ee9517f85623701`.

The two separately supplied published-source hashes were checked first and matched. Additional source bytes were obtained with `git show` at that same commit and matched the manuscript's bindings. All source copies and provenance are retained under `inputs/` and `input_provenance.json`.

The protocol used the adversarial-spec-verification skill's role separation and hash binding. The explicit task restriction overrides the skill's generic suggestion to run an author's self-test: no such self-test was run.

The independent mathematical execution consists only of:

1. One-step tables for the six expressly named parents Z0, Z1, F0, F1, E, and T.
2. Exact affine equality systems for pairs of distinct displayed rows.
3. AST extraction of the old DFA's literal transition tuple and accepting-state set; the old module was not imported or executed.
4. Fixed prefix, least-domain seed, exact `EE` fixed-point, and fixed suffix identities.
5. Seven expressly named single replies, O's D9 reply, and H's three displayed structural edges.
6. Domain checks, a topological positive-dependency check, and direct substitution into the accepted H equivalence.

There is no SG evaluator, recursive value computation, game-tree expansion, parameter sweep, execution of old mathematical scripts/tests/certificates, or CI use. The single seed `d=3` in each finite-state identity is accompanied by an exact fixed-point proof covering every `d=3+2k`; it is not numerical interpolation.

## Accepted source contracts actually read

| Source at the accepted commit | SHA-256 | Actual use and domain |
|---|---|---|
| `research/CRIM4_COMPOSITION_GAME.md` | `4c2eca80442b11a3bc44334c7830ba93dbdb5440015d6912247baeb42dc7cb67` | Sections 1–2: canonical boundary word; decrement positive coordinates and trim only leading zeros; adjacent merge; deletion of final coordinate. |
| `research/crim4_family_automaton_check.py` | `74c0a8d24c7156c167249ec96c67c6e64993e58092fefcc12da68ff5c77c3a66` | Only literal 17-state data; initial state 0 and E/N columns under the accepted DFA contract; accepting states `{0,1,2,4,10,14,16}`. |
| `research/CRIM4_Q_D4_CGAP_OBSTRUCTION.md` | `b3edd323d86948e6348c0514bfbca93602bf8f3079595b08ceb1e8dbd8af1fb1` | Equation (1): `G(1,1,0,0,1,d,1)=1`, every odd `d>=3`. The call from T uses the same d. |
| `research/CRIM4_Q_SIX_LEFT_D6_ODD_SUPPORT.md` | `1e2e68e2d488a1183a94ac1542b317fb9a781aef5f7704d45fbe1549af036973` | Section 4.2 and equation (4): `G(2,1,0,0,d,1)=1`, every odd `d>=3`. The call from E uses the same d. |
| `research/CRIM4_Q_ORIGINAL_D4_REDUCTION.md` | `e4b3f8b5a7e516e3fc0c746f97b63fd6b13ce7455e0e6d63de127651a02cc6f2` | Section 9: literal H table and `H=1 iff S_end!=1 and O!=1 and R!=1`; the unresolved O terminal candidate is exactly this T. |

The accepted Cgap proof was read as an existing theorem, including its explicit d=1 induction base and its use of the old EvenL result only at even `d+1>=4`. Its dependencies do not invoke the new Z0/Z1/F0/F1/E/T/O claims. The accepted Wj proof's local dependencies are its earlier Ej support and the old CRow theorem; its Section 4.2 proof does not invoke the new families. The new proof introduces no conjugation or induction obligation of its own.

The foundational validity of the already accepted DFA and previously accepted positive theorems is an input contract to this verdict. This pass verifies their actual stated domains and new applications; it does not reopen their entire historical proof corpus.

## Independent completeness and full-domain state results

The verifier generated all decrements from coordinates that are strictly positive on the entire domain, all adjacent merges, and final deletion. It trims only leading zeros after a decrement and preserves every internal and final zero. The generated operation map was compared to each claimed table, including every duplicate label group.

| Parent | Raw operations | Distinct rows | P rows | Non-P rows | Exact distinct-row pair systems |
|---|---:|---:|---:|---:|---:|
| Z0 | 10 | 6 | 6 | 0 | 15 |
| Z1 | 9 | 6 | 6 | 0 | 15 |
| F0 | 12 | 8 | 7 | 1 | 28 |
| F1 | 11 | 8 | 7 | 1 | 28 |
| E | 11 | 8 | 7 | 1 | 28 |
| T | 15 | 12 | 8 | 4 | 66 |
| Total | 68 | 48 | 41 | 7 | 180 |

Every differing pair was checked by equal tuple length and the simultaneous exact coordinate equations `(a_i-a'_i)d+(b_i-b'_i)=0`, intersected with odd integers `d>=3`. All 180 systems have empty intersections. The displayed duplicate groups are therefore exhaustive; there is no additional collision at d=3.

For every one of the 48 rows, the canonical word was independently built from its generated composition as `u E^(d+b) v`. The verifier calculated `q=delta(0,u)`, `r=delta(q,E^(3+b))`, checked `delta(r,EE)=r`, and calculated `s=delta(r,v)`. Each prefix, exponent, intermediate state, suffix, and final state agrees with the manuscript. All 41 P rows finish in state 2. The seven remaining final states are exactly the four T states `12,9,9,9` and one state 8 in each of F0, F1, and E.

The initial-2 decrements and the terminal-merge/drop rows in Z0 and Z1 are included. This matters because an informal protected-ends argument alone would not establish those rows. The Z0/Z1 complete option sets consist only of P positions; thus both have mex one without an imported positive witness.

## The seven exact positive replies

Every source below is a generated non-P child, and every displayed reply is exactly one legal local operation. Targets are available earlier in the verified positive-dependency order.

| Owner and child operation | Generated child | Reply | Exact SG-1 target |
|---|---|---|---|
| F0: M78/drop | `(2,0,0,0,1,d,1)` | D7 | `Z0=(2,0,0,0,1,d,0)` |
| F1: M67/drop | `(3,0,0,1,d,1)` | D6 | `Z1=(3,0,0,1,d,0)` |
| E: M67/drop | `(2,1,0,0,d+1,1)` | D5 | `Wj=(2,1,0,0,d,1)` |
| T: D1 | `(1,1,0,0,1,d,1,0)` | drop | `Cgap=(1,1,0,0,1,d,1)` |
| T: D3 | `(1,1,0,0,0,1,d,1,0)` | M12 | `F0=(2,0,0,0,1,d,1,0)` |
| T: M23 | `(1,2,0,0,1,d,1,0)` | M12 | `F1=(3,0,0,1,d,1,0)` |
| T: M67 | `(1,1,1,0,0,d+1,1,0)` | M12 | `E=(2,1,0,0,d+1,1,0)` |

These are all seven non-P rows of the six tables. No rejecting DFA state is converted into an exact positive value. A reply to an SG-1 position excludes one from the replying child's value, which is exactly the fact needed in the parent mex argument.

The order is acyclic: DFA gives Z0 and Z1; those give F0 and F1; accepted Wj gives E; accepted Cgap and F0/F1/E give T. Every relevant move also strictly decreases the partition area, independently checked as a positive affine expression on the full domain. There is no forward or circular positive assumption.

The E parameter is specifically `d+1`, ranging over even integers at least 4. Its exceptional child's D5 reply reaches odd d, at least 3. At d=3 the change is 4 to 3 and uses Wj's included endpoint. No assertion about E at central entry 2 is introduced.

Each of F0, F1, E, and T has a zero option and no option of value one. This proves its value one. Together with the two all-P supports, all six new local positive conclusions are justified.

## O conclusion and original-H substitution

The verifier checked the exact edge

\[
(1,1,1,0,0,1,d,1,1)\xrightarrow{D9}(1,1,1,0,0,1,d,1,0).
\]

The ninth coordinate is a positive one. Decrementing it preserves the final zero, and the target is the proved T family. An option cannot have its parent's SG value, so `O!=1` follows. The full O table and the values of O's other followers are unnecessary and were not expanded in this pass.

The verifier also checked `H --D5--> O`, `H --D1--> S_end` with leading trimming, and `H --drop--> R`. The old Section 9 equivalence already retains exactly those three unknown conditions. Substitution of the new `O!=1` therefore removes precisely that condition and no other. Neither `S_end!=1` nor `R!=1` follows from the O theorem alone.

## Severity assessment

- **P0: none.** The claimed universal O/T statements and the H conditional substitution survived the independent mathematical reconstruction. No false theorem, omitted move, bad index, incorrect DFA identity, domain violation, or circular dependency was found.
- **P1: none.** No required mathematical correction or cheap bypass of the stated proof obligations was found.
- **P2: acknowledged limitation only.** The two remaining H conditions remain unresolved by this manuscript. Original D4's exclusion of two and the original parent are not closed. The source DFA and accepted theorems remain the stated premises; author execution-history claims were not independently certified because their logs were deliberately outside this Verifier's input boundary.

## Retained evidence and execution outcome

`independent_local_check.py` is the complete new mathematical source. Its execution record is `runs/007_independent_local_math/`, containing the executed source snapshots, exact child command, stdout, stderr, real exit code, and a SHA-256 manifest. That run exited 0 with empty stderr. Its detailed generated evidence is `independent_local_evidence.json`, SHA-256:

`f15f96e6a214514dc0c57ddc76538761fcc12af70e5a2e3262220675e4af0cd3`.

Runs 001–006 retain the input hash checks, pinned source retrievals, and source reads. Their real exits are 0. No failed execution occurred, and no failure was overwritten or relabeled. All newly created files are confined to the Verifier directory. No repository, author, or Reviewer directory was changed.

The report and complete evidence-file inventory are independently hashed by `seal_o_review.py`. `O_SEAL.json` binds this report, the inventory, the frozen mathematical object, and the accepted commit. The administrative sealing execution has its own normal run record; it is excluded from the manifest it creates to avoid a self-referential checksum.
