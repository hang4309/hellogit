# Independent fresh Verifier acceptance: five local O-D6 manuscripts

## Decision

**All five frozen mathematical manuscripts are accepted on their stated domains relative to the fixed accepted inputs. No P0, P1 or P2 defect was found.** This is the independent Verifier decision only; it does not stand in for the separate Reviewer decision.

The substantive closure is the fifth manuscript's

\[
G(1,1,1,0,0,0,c,1)=2\qquad(c\ge4\text{ even}),
\]

which proves the two no-two exclusions for O's local D6 and M78 children. The exact remaining noncentral O rows are `D2,D8,M12,M23,M67,M89`. The separate central condition remains; O=2 and original D4 are not established. The original parent keeps 13/18 closed rows for odd d>=5 and 12/18 at d=3.

The other manuscripts establish specific failed value-two reply routes inside the local O-D6 child. Their proof scopes and parity distinctions are preserved; their two-step chains are not misused as one-step options from U or O.

## Frozen mathematical objects

All hashes below were recomputed before the corresponding text was read and again in the final execution. The fixed repository input is `72d33fcc7e748547fafff40c010b604be76cd7a2`.

| Manuscript | SHA-256 | Verified conclusion |
|---|---|---|
| CRIM4_Q_O_D6_TERMINAL_REPLY_OBSTRUCTION.md | 55cdfee12fd9c613c4de6ef8cd02208289e789c380aac28c4bbba9ee753e4b9c | Local M=2 on odd d>=1, K^(O6)!=2 on odd d>=3, with its stated A/E/B supports |
| CRIM4_Q_O_D6_FOUR_ZERO_REPLY_OBSTRUCTION.md | dbdfed564be02cba2d3a76dbc65a400fb249ea1b4c5c0666a880e9924f87143d | R=2, even A=1 including 2, terminal-two L=1, four-zero B=2, Z!=2 |
| CRIM4_Q_O_D6_MIDDLE_REPLY_OBSTRUCTION.md | d5e25e753119c84630d06659dd54864956c3b04bb4e6cb0d3647c9051f69ee88 | J=2 and P!=2 for odd d>=3, using the exact preceding L=1 premise |
| CRIM4_Q_O_D6_FIRST_DECREMENT_OBSTRUCTION.md | c7e6df9c3f4b0cd2e80b2ffaea771cc7c443b62d37c3ff83205c4b7b66237055 | Its finite double-zero chain, even A3=2, T=2, odd A4!=2 and Y!=2 |
| CRIM4_Q_O_EVEN_GAP_REPLY.md | c62f4451e8ac4c433fd30b945264b3b877ffc04c55fd32c23f17a481606dcd15 | Even K=2 for c>=4; closes O-local D6 and M78 through actual one-step replies |

The companion dependencies are exactly second -> third and first -> fifth. The fourth manuscript is independent of the other new manuscripts. The fifth uses only the first's C1 even support and C2 odd M theorem, with tuple substitutions verified explicitly.

## Independent observed scope

| Artifact | Complete table instances | Raw operations | Sum of distinct rows per table | Affine row pairs | Variable DFA profiles | Fixed words |
|---|---:|---:|---:|---:|---:|---:|
| Terminal | 6 | 63 | 44 | 166 | 43 | 1 |
| Four-zero | 4 | 42 | 28 | 86 | 28 | 0 |
| Middle | 2 | 26 | 18 | 73 | 18 | 0 |
| First decrement | 11 | 96 | 48 | 92 | 40 | 8 |
| Even gap | 7 | 68 | 48 | 152 | 46 | 2 |
| Total | 30 | 295 | 186 | 569 | 175 | 11 |

These are finite symbolic proof-object counts. The 186 figure sums each table's own distinct children and is not claimed to count globally different game positions. The 71 recorded source/response assertions likewise include repeated edges used in different proof contexts. There are 53 explicit parameter-domain inclusion records, five checked fixed conjugations, one symbolic block conjugation and two concrete OAE-prefix checks. Additional DFA profiles separately certify the four lower-bound zero witnesses and the three direct P families in the fourth manuscript.

The independent generator enumerates every legal one-layer move from the literal source, retaining internal and final zeros and trimming only leading zeros. It compares every operation and resulting tuple against the public tables. Collision checks solve exact simultaneous affine equations over the full parity domains. DFA words and their prefix/run/suffix decomposition are derived from the child tuples; the script checks each seed, exact EE image, suffix result and any transient, rather than reading a claimed PASS.

All those reconstructed objects match. There is one genuine DFA transient in the four-zero manuscript's A-D6 row: at c=2, exponent 1 gives run state 6, EE sends it to 11 and the suffix ends at state 5; the c>=4 range has EE-fixed run state 11 and final state 12. The frozen text states this correctly. No positive value is inferred from either rejecting state.

## Mathematical boundary checks

The first manuscript's actual M1 is conjugate to `(1,1,4,0,1)`, covered by old S2 at c=4,q=0. Its odd-parameter induction drops rank by exactly one and reaches that precise M1 at the d=3 step. The support E includes even 2; A is used only at even d+1>=4.

The fourth manuscript distinguishes H(2)=2 from its stable even H=1 range, and proves D2(1)=D4(1)=0 from actual accepted DFA words. Each actual c=2 table has complete value set {0,1,2}, hence value 3, providing the correct base for the c-1 inductions. The even A3 theorem includes c=2 by its own DFA seed. Its two OAE prefixes satisfy the definition from both their rows and columns, and are used only with the old theorem's specified `(d,1,0)` suffix.

The fifth manuscript is direct for every even c>=4 and makes no induction call to K. All calls to old odd theorems are at c-1>=3 or c+1>=5. EvenL's exact c>=4 bound is retained. Its odd companion M is already established and is not a circular even-M assumption. Four displayed sets of real 0/1/2 options suffice for their lower bounds; no unjustified full exact value is assigned to those sources.

The precise proofs and source-contract checks appear in `REPORT_FIRST_THREE.md`, `REPORT_FIRST_DECREMENT.md` and `REPORT_EVEN_GAP.md`. All were written by this fresh Verifier, not copied from a Reviewer or the author.

## Final portable implementation and real execution

The final independent program is `verify_all.py`. It takes `--repo`, `--proof-dir` and `--output-dir`; each manuscript can alternatively be supplied by its own explicit path flag. The five basenames and expected hashes are fixed. No scratch path is hardcoded in this final script.

Accepted source bytes are always read from the pinned commit using `git show` and hashed before use. The final run also used `--require-working-sources`, requiring working files to agree with those pinned inputs. For later replay after a publication commit, the optional flag may be omitted: the mathematical inputs remain the same pinned commit, and each working-file digest/equality is still recorded. Current HEAD is recorded but cannot silently change the accepted source content.

The actual final command was:

```sh
python /workspace/scratch/41e6a1a96562/verifier_od6_fresh/verify_all.py \
  --repo /workspace/scratch/41e6a1a96562/open-math-research \
  --proof-dir /workspace/scratch/41e6a1a96562/verifier_od6_fresh/frozen_proofs \
  --output-dir /workspace/scratch/41e6a1a96562/verifier_od6_fresh/final_run \
  --require-working-sources
```

It exited **0**, and stderr is empty. The recorded run began at `2026-11-30T19:51:04.532398+00:00` and ended at `2026-11-30T19:51:04.694575+00:00`.

| Final execution object | SHA-256 |
|---|---|
| verify_all.py | 4a6b6bd756a7ec151b7c941a4d40bac2e521af84a1576241d7337e4789db283e |
| final_run/observations.json | a067cc2c750efe99cc7ad14555b110a2783c9ad7e7898bafde7532b3e8f89224 |
| final_run.stdout.txt | 9fdd3a019b56d5231e353e23e248fa44dbaae67a581bafcd1ccc6ea57ffb4334 |
| final_run.stderr.txt | e3b0c44298fc1c149afbf4c8996fb92427ae41e4649b934ca495991b7852b855 |

The exact command, real exit code, timestamps and code/output digests are retained in `final_run.execution.json`. `SHA256SUMS_FINAL.txt` binds the reports, code, observations and execution logs. `SOURCE_SHA256SUMS.txt` separately binds the five fixed manuscript basenames and hashes; it can be checked from the publication's `research` directory. The local `frozen_proofs` copies only document this run's original inputs and need not be duplicated in the publication.

The earlier `independent_verify.py`, its first-three observations and run files are retained as an explicitly historical snapshot. That initial script used scratch locations; it is not the portable final entry point. One first-three development run stopped on a Verifier parser error that mistook `E_(d+2)` for a tuple; the parser was fixed to require a comma, and the corrected first-three run was retained. The later `portable_run` directory is a successful preliminary consolidated execution. The named `final_run` evidence is the final all-five result.

## Independence and limits

This fresh Verifier did not read any Reviewer report/script, author exploratory conversation or author checker, did not edit the repository or frozen manuscripts, and did not take an author self-test claim as evidence. No SG evaluation, recursive game tree, numeric parameter sweep, old mathematical checker/certificate or CI was executed. The only old program content used was its literal DFA table and accepting set, parsed without executing it.

The public author checker was not supplied as a separately frozen hashed artifact and was not run. Independent reconstruction covers the manuscript claims directly. Positive values are justified by the actual mathematical complete-option/mex arguments and accepted old contracts, with the mechanical checks establishing their moves, states, domains, bases and descent. This is not a Lean formalization or a new verification of every transitive old theorem.

The accepted scope remains the five named mathematical artifacts. No broader parent theorem or c=2 even-K extension is certified.
