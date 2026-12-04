# ROUND44 evidence index

Research branch: `narayanan-01-20261201`, 2026-12-04 (UTC+8).
Primary statement: [ROUND44](../../../research/NARAYANAN_01_ROUND44.md).
The first independently checked erratum/strict-result checkpoint was
published/read back at `f485e86035c3e9961f969cdbc63fd956cfc29755`.
The symmetric 0/1 arbitrary-n permanent conjecture remains OPEN.

## Results and verification boundaries

The analytic common-flow theorem covers all original-qualified R21 rows
and all R25 rows on the specified common-path carrier with any finite
number b>=3 of short branches, every actual residual even cover, tour and
direction. Actual matching exclusions and one j->j+1 slot injection prove
Delta <= (2/7)S_0, with full K/W, unchanged baselines, and one old-row
account. Separate unbounded witnesses establish three-support shared
positive withdrawal, and the true double-weak chain's positive repair.
The main conjecture and different-root overlaps remain open.

Independent reviews are recorded without turning diagnostic controls into
proofs. The full graph theorem is not a Lean theorem. The new Lean module
formalizes exactly twelve root-word/slot lemmas used by the analytic proof.

| Evidence | Scope |
| --- | --- |
| `r44_independent_review.md` and matching controls/execution/stdout | Independent §§1–8 proof review; six named interfaces, 22 complete columns, including mixed-p and retained C4; these controls have zero withdrawal and are not positive witnesses |
| `r44_general_extension_review.md` | Independent arbitrary finite-branch proof and cross-edge boundary; its P2 citation correction is incorporated |
| `r44_weak_boundary_review.md` | Coauthor integration reread of the weak family and independently reconstructed cross-edge boundary; not mislabeled as a fresh review of its own derivation |
| `fresh_witness_review.md`, `fresh_witness_check.py` | Fresh independent symbolic all-N witness proof and a distinct legal N=56 tour; no author code/data used |
| `fresh_witness_result.json`, `fresh_witness_inverse_ledger.csv.gz`, run log, execution JSON | One repair and twelve actual withdrawal columns, 9,976 usable directions and 9,388 distinct old rows, exact original K and complete W |
| `triple_shared_diagnostic.py`, `triple_shared_execution.json`, `author_witness_summary.json` | Author implementation, different gap layout; reproducible raw output hash, no duplicate 34.6 MB trace committed |
| `r44_signature_control.py`, stdout JSONL | Small literal double-weak and mixed-p controls, not an unbounded proof |
| `Narayanan44RootWord.lean` at repository root | Exact cyclic usable condition, absent directions, injection and one-zero lemmas; no graph theorem assumed or claimed |
| Build/axiom records and logs | Actual Lean 4.36.0 executions; original source unchanged; both targets and all 23 declaration checks passed locally |
| `notation_lint.py`, exceptions and result | Exact-line identifier/frozen-evidence exceptions; fixed read-as text and original frozen file hashes |
| `issue_review_inventory.json`, `issue27_snapshot.json` | Direct bodies/appendices/all-comment review; earlier bodies already frozen in round43, all eight comment lists empty at review |

The two named N=56 constructions have 17/17/16 versus 16/17/17 ordinary
gaps. Both give H=25213059/28627760, Delta=25743/16299752 and final slack
20015238713/170052984080. The independent ledger explicitly retains
repair ancestors with K=50/49,W=201/196 and pool ancestors with
K=1,W=99/98. Only the six marked directions have K=W=1 at N=56.

## Reproduce without overwriting retained evidence

From the repository root, with the pinned Lean toolchain installed:

```sh
lake build Narayanan01 Narayanan44RootWord
lake env lean audit/narayanan01/lean_axioms.lean > /tmp/narayanan01-axioms.log
lake env lean audit/narayanan01/round44/lean_axioms.lean > /tmp/narayanan44-axioms.log
python3 audit/narayanan01/round44/check_lean_axioms.py /tmp/narayanan01-axioms.log /tmp/narayanan44-axioms.log
python3 audit/narayanan01/round44/notation_lint.py
```

For the independent control, copy `fresh_witness_check.py` into a separate
empty work directory and run it with Python 3. It writes the exact target
JSON, full CSV ledger and stdout there. The committed CSV is compressed
once; its decompressed SHA256 is
`84fe9e6a87a353b4bb8f6b418419c970ebf1f8c0d8705264ca1a7ec71fe4409e`.
The original execution JSON records original paths, command, exit code
and hashes; copying the unchanged script does not change its source hash.
Do the same with the unchanged author script if its large raw output is
needed. Its expected raw hash is in `author_witness_summary.json`.

The initial independent interface control takes the manuscript path as its
argument; its retained execution records the exact then-read input hash.
The final integration review ties its approved mathematical content to
the final manuscript. SHA256SUMS seals this round's final evidence only;
it does not rewrite historical seals or certify statements by hashing.

## Failed routes and corrected implementation attempts

- Formal D containment alone does not make a pool edge. Weak endpoints
  kill the alternative whole-branch pair; doubles are not weak live rows.
  A mixed-p C row has two exits/two pool edges, not four/four.
- The residual triple carrier is a complete join with two disjoint branch
  edges, not a clique. Its actual covers/tours are used throughout.
- Separate support capacity accounts, deleting nonselected ancestors, or
  replacing complete W by K are invalid shortcuts. Named W>K ancestors
  are retained in the full column ledger.
- The author's intermediate degree identity omitted the term -4mL.
  The manuscript corrects it to D=4 sum(deg_M)-4mL; the executed original
  operation counters never used the bad identity.
- A proposed r=22 branch/ordinary inverse in the named paired tour is
  unavailable. Its outside endpoint is the missing branch partner.
- Lean warning cleanup first produced a parser error from `omit` after
  a doc comment. The exact failed source and attempt-2 stdout/status are
  preserved. The later final module compiled; its source and real successful
  build/axiom logs are the basis for the reported Lean result.
- Earlier symbol glue is present in Git bytes; the loss-producing step is
  unknown. A first-checkpoint formatter also misread historical indexed
  vertex names; integration restores those names and adds exact exceptions.
- The original shell git push lacked credentials. Publication used the
  connected GitHub API with an expected-head lease and force=false; no
  reset, force push, main/CRIM/PR5 edit, issue comment or issue closure occurred.

Adding more identical disjoint branches is covered, not a failure route.
Adding edge 5-8 creates different live roots sharing D, with a concrete
qualified K=2,W=13/6 row. This is a classification boundary, not an
observed deficient cut or a counterexample to the permanent inequality.

## CI execution status

Local execution is complete and successful: two Lake targets, both axiom
audit commands, and the 23-declaration source/axiom checker all returned 0.
The research-only workflow is `.github/workflows/narayanan-research.yml`.
At this preparation checkpoint a remote run has not yet been observed.
No remote CI success is claimed here; a subsequent execution record will
identify the exact tested commit, run, job, result and logs.
