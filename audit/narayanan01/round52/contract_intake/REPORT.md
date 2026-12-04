# R52 initial Lean contract and environment intake

Date: 2026-12-04 UTC. Read-only audit of repository HEAD
`fccb4745e281890f633c8ed183102ac2fa7dbec9`.

This role inspected existing sources and records, and wrote only this intake
directory. It did not implement an R52 module or contract, run Lean source
compilation, rerun the R51 witness, change workflows, modify prior evidence,
or commit. The only Lean execution was `lean --version`.

## 1. Conclusions for the next contract

1. **R51 already allows mixed actual-circle weights and different complete
   source normalizers.** Its finite-column theorem has arbitrary functions
   `w W`, with no equal-weight or common-normalizer premise. The restriction
   is its *uniform lower bound* `1 ≤ k ≤ W i` and a common relative increment
   coefficient `a`. Mixed lengths alone do not require a new definition.
2. **A useful additional arithmetic primitive is a finite selected-part
   budget.** Keep all unaffected qualified old inverses; bound the selected
   normalized baseline plus its additions using the selected raw weight and
   one genuinely omitted-slot reserve. This can combine missing slots with
   selected normalization savings without assuming the final whole-column
   inequality. No such general theorem appears in R51.
3. **Original admission remains `K ≥ 1`.** A large actual `W` does not admit
   a source rejected by `K`. Once admitted, normalize by the complete actual
   `W`, not by `K` or by a selected channel/pool contribution.
4. **The R51 kernel boundary remains finite algebra.** Neither its names nor
   its independent wrappers establish graph legality, the completeness of a
   physical column, the induced-support classification, original graph
   qualification, a Hall theorem, or `Narayanan01.Conjecture`.
5. **The old successful CI is bound to `9882c517…`.** Its raw run/job records
   and the downloaded fresh receipt support that exact SHA. Current HEAD
   `fccb4745…` is the subsequent evidence/handoff commit and must not inherit
   the earlier run's identity.

## 2. Exact reusable public Lean interface

Sources: [R51 module](../../../../Narayanan51ShiftedRoot.lean),
[R50 module](../../../../Narayanan50CoupledRestoration.lean), and the
[R51 public specification](../../round51_resumed/public_spec.md).

The seven R51 public definitions, all with their original bodies, are:

| Name in `Narayanan51ShiftedRoot` | Exact mathematical body |
|---|---|
| `ordinaryTriples C` | `Finset.univ.filter (fun i => i ∉ C ∧ i - 1 ∉ C ∧ i + 1 ∉ C)` on `ZMod n`, `[NeZero n]` |
| `normalizedLoad S w W` | `∑ i ∈ S, w i / W i` |
| `addedLoad S d` | `∑ i ∈ S, d i` |
| `completeSlack S w W` | `(1 - ∑ i ∈ S, w i) + ∑ i ∈ S, w i * (1 - 1 / W i)` |
| `kappa L` | `(6 * L - 78) / (5 * L)` |
| `alpha L` | `8 / (L - 25)` |
| `margin L` | `(L ^ 2 - 143 * L + 1950) / ((6 * L - 78) * (L - 25))` |

The finite column definitions quantify over arbitrary `I : Type*` with
`[DecidableEq I]`, `S : Finset I`, and real functions. They do not identify
`I` with actual graph sources or slots.

### Public theorem hypotheses and consequences

| Theorem | Exact hypothesis content | Reusable consequence |
|---|---|---|
| `two_exit_three_halves_bound` | Finite `P1,P2,A` pairwise disjoint; all three cards equal **2**; `c ≥ 0`; `f=c` on `P1 ∪ P2`; `0 ≤ rho ≤ 1` on `P1`, `0 ≤ rho ≤ 1/2` on `P2` | `0 ≤ R50.uniformIncrement (P1 ∪ P2) A f rho ≤ 3*c/2` |
| `ordinary_triples_count` | Explicit `n : ℕ`, `[NeZero n]`, arbitrary `C : Finset (ZMod n)`; no size premise | `n ≤ (ordinaryTriples C).card + 3*C.card` |
| `counted_uniform_increment` | Naturals `m,b,g`; `m>0`, `g>0`, `c≥0`; `P.card≤4*m*b`; `4*m*g≤A.card`; `f=c` on `P`; `0≤rho≤1` on `P` | Nonnegative actual increment at most `((b:ℝ)/(g:ℝ))*c`; **does not require disjoint `P,A`** for this arithmetic statement |
| `complete_weighted_column` | `1≤k`, `0≤a`; `0≤w i`, `k≤W i` on `S`; `∑S w≤1`; `0≤d i≤a*(w i/W i)` on `S` | All eight consequences listed below; permits empty `S`, zero weights, varying weights and varying `W` |
| `original_gate_arithmetic` | Reals `L,ell,m,r,A`; `128≤L`; `L-1≤ell`; `3≤m`; `0≤r≤36`; `0<A≤5*L/(2*(L-1))` | `kappa L ≤ max 0 (m-r/ell)/A` |
| `long_circle_parameter_certificate` | Real `L≥128` | `L-25>0`, `kappa L>1`, `alpha L≥0`, `margin L>0`, exact identity and strict total ratio below one |
| `threshold_values` | None | `kappa 128=69/64`, `alpha 128=8/103`, `margin 128=1/2369`, total ratio `2368/2369` |

For `H = normalizedLoad S w W`, `D = addedLoad S d`, and
`C = completeSlack S w W`, the complete-column theorem concludes:

```text
0 ≤ H
H ≤ 1/k
0 ≤ D
D ≤ a*H
H+D ≤ (1+a)/k
C = 1-H
0 ≤ C
(1+a ≤ k → D ≤ C)
```

The exact slack identity is a useful algebraic identity, but the bundled
theorem requires the premises above. Taking `k=1` remains valid for all
originally qualified sources when `W≥K≥1`; its last implication alone
does not give room for positive `a`.

R50 adds three particularly relevant primitives:

- `withdrawal_fraction_contract H h`, with `0≤H≤1` and `0≤h≤1`, proves
  `0≤rho≤h`, `H*rho=max 0 (H+h-1)`, and repaired pool load in `[0,1]`, where
  `rho=0` at `H=0` and otherwise `max 0 (H+h-1)/H`.
- `totalLoss P f rho = ∑ t∈P, rho t*f t` and
  `uniformIncrement P A f rho = totalLoss P f rho/(A.card:ℝ)` use one actual
  union of pool targets and the actual exit cardinality.
- `finite_combined_row_restoration` requires `[Fintype T]`, disjoint `P,A`,
  `A.card>0`, globally nonnegative `f`, and `0≤rho≤1` on `P`. It proves the
  exact loss/increment equality, pointwise update formulas, nonnegativity,
  and preservation of the **complete** finite row sum. It does not prove
  that `A` consists of legal or distinct graph targets.

`two_pool_increment_bound` is the general R50 two-pool arithmetic theorem.
It uses disjoint pools, `P1.card=P2.card=A.card>0`, common pool weight `c≥0`,
and separate coefficient bounds `a,b∈[0,1]`, yielding `(a+b)*c`. The public
signature also retains repair/pool disjointness. These premises should not
be silently dropped from a purported reuse of that exact interface.

## 3. Frozen independent definitions and the sole adapter

The independent sources are
[IndependentDefinitions.lean](../../round51_resumed/formal_audit/new_contract/IndependentDefinitions.lean),
[FrozenContract.lean](../../round51_resumed/formal_audit/new_contract/FrozenContract.lean),
and [FrozenContractAdapter.lean](../../round51_resumed/formal_audit/new_contract/FrozenContractAdapter.lean).
The pre-implementation
[freeze receipt](../../round51_resumed/formal_audit/new_contract/freeze_receipt.json)
records seven definitions, seven `rfl` checks, seven complete typed wrappers,
and 28 expected axiom closures. Its approved public-spec hash is
`8e31cd0c226523ef7458d358eeaba61a7a6d676bb95b6f0ad68445255a0f5e1d`.

The original frozen wrapper expected `n` to be implicit at its one call to
`ordinary_triples_count`. Actual implementation makes `n` explicit. The
separate adapter changes exactly this proof application:

```text
Narayanan51ShiftedRoot.ordinary_triples_count C
→ Narayanan51ShiftedRoot.ordinary_triples_count n C
```

A direct diff in this intake confirms that one-line change. All independent
definition bodies and all 14 wrapper/`rfl` statement signatures are
unchanged. The frozen original and failed attempt remain preserved; the
adapter is not described as the original frozen file. The
[adapter record](../../round51_resumed/formal_audit/new_contract/adapter_change_record.json)
binds original hash `efbc6dee…` and adapter hash `e2ea052b…`.

The fresh artifact's checker record has exactly 28 closures and only
`propext`, `Classical.choice`, and `Quot.sound`. This intake read that actual
record and its source-hash bindings; it did not rerun the parser or Lean.

## 4. Original graph-accounting definitions that a new contract must respect

### R21: channel weights and original admission

[R21 §§2–4](../../../../research/NARAYANAN_01_ROUND21.md) defines a full-cover
source with odd `k≥5`, actual unlabelled directed odd cycles `Q_i`, retained
even skeleton `E`, and `m≥1` matching pairs. Rotation is identified,
reversal remains a separate direction. For `L_i=|Q_i|`:

```text
Phi(E) = sum_(R in E) |R|/[2(|R|-1)]
A_i = Phi(E)+(L_i+1)/(2*L_i)
beta(s,t) = 1/(4*L_i*A_i) on an actual channel-i I edge
r_i = e_G(V(Q_i),V(M))
K_k(s) = sum_i max(0,m-r_i/L_i)/A_i
```

Every selected original R21 row must pass `K_k(s)≥1`. For a physical target,
each **actual** even circle `R` contributes at most `2|R|` formal inverse
directions, each of raw weight
`w_R=1/[4(|R|-1)*Phi(E_t)]`. Summing all actual circles yields raw slot
mass one; retained odd cycles do not introduce another factor `k`.

### R25: zero-matching sources and actual group identity

[R25 §§2–3](../../../../research/NARAYANAN_01_ROUND25.md) uses induced
chordless odd support cycles of length at least five, no triangle in the
selected source cover, no old 2-cycles, arbitrary retained even skeleton,
and the original fixed-order lexicographic support selector. This is **not**
an ambient triangle-free condition. The deleted root plus **all** target
matching endpoints reconstructs the selected support. The two source
directions share its root targets. At a target with `m_t` matching pairs,
the original two-direction deletion load is at most `2/(2*m_t+1)`.

The historical uniform overlap scaling is
`alpha_m=(2m-3)/(2m-1)` for `m≥3`, and `alpha_1=alpha_2=1`; its row condition
is stronger than original admission. It must not be confused with the
R51 definition `alpha L=8/(L-25)`, or used to exclude original boundary
rows from a purported extension that retains all `K≥1` rows.

### R36: one current row and one current column

[R36 §§2–3.2](../../../../research/NARAYANAN_01_ROUND36.md) normalizes a
deduplicated complete original row by its actual total `W_s`:

```text
f_st = b_st/W_s,   sum_t f_st = 1
c_t = 1-h_t,       r_t = c_t - sum_(selected old s) f_st
```

Here the R36 `h_t` is frozen outside traffic; later R50/R51 pool demand uses
the same letter in a different role, so a new contract should distinguish
them explicitly. Removed `W_s-1` mass is already in current residual slack.
It cannot be added again as a second restoration budget.

The exact selected-row residual cut is, for every actual target set `Z`:

```text
sum_(g:P_g subset Z) d_g
  ≤ sum_(t in Z) r_t
    + sum_s min(sum_(t in Z) f_st,
                sum_(t outside Z) (u_st-f_st)).
```

Pool groups have missing demand `d_g∈{0,1,2}` after deduplicating previously
admitted directions. One old row may lose mass to several pools, and one
target has one residual budget. Missing-slot resources are indexed by the
physical target, actual even circle and actual invalid adjacent block;
they are not copied for each pool or claimant. The R36 cut and graph claims
are analytical statements, not imported formal theorems in R51.

## 5. What a short/mixed complete-column contract should expose

The following is an audit recommendation, **not an approved R52 public
specification or a claimed proved theorem**.

For a receiving column, identify the finite full formal slot universe and
partition it into structural invalidity, original-`K` rejection, and actual
qualified inverses. The last part contributes `w_i/W_i`; its omitted raw
mass and normalization savings satisfy the existing `completeSlack` body.
If only some qualified rows are repaired, partition them into selected and
unchanged parts and keep the unchanged normalized baseline in the final sum.

A noncircular local arithmetic interface can take raw weights,
nonnegativity, `W_i≥1`, disjoint finite accounting sets, total raw-slot mass
at most one, and independently derived per-row increment bounds. It can
then prove that the selected baseline plus added mass fits selected raw
mass plus a single omitted-slot reserve. The assumptions must not simply
be `H+D≤1` or `D≤completeSlack` under a different name.

For mixed actual circles, `w_R=1/[4(|R|-1)*Phi(E_t)]` may differ with `R`,
and two circles of equal length are still distinct actual circles. The
same original source appearing through several pool descriptions must have
one combined loss and one final row. Graph enumeration must separately
establish that every contributing qualified inverse is represented once.

R51 §15.1 is an **already closed analytical example**, not a next failure
candidate: its `C6`/`C_e` receiver has complete repaired bound `83/85` for
even `e≥6`, after including all other qualified inverses and combining the
four actual missing directions with selected normalization savings. That
bound is not one of the seven R51 Lean theorems. The R51 many-circle and
strict empty-profile domains are also already closed analytically. A new
failure claim needs actual complete-column overload or an actual residual
cut, not failure of the old missing-slot-only cap or of a uniform scalar
bound. See [R51 §§14–15](../../../../research/NARAYANAN_01_ROUND51.md).

`Narayanan01.Conjecture` remains a definition of
`∀ n≥1, ∀ G : SimpleGraph (Fin n), hamiltonCount G ≤ permanent(loopedAdjacency G)`;
it is not an axiom or a proved theorem. New finite-algebra theorems must not
be reported as proving that quantified graph target.

## 6. Installed environment and a fresh-source command

Observed toolchain:

```text
/workspace/scratch/b2c15bdc70ea/toolchain/lean-4.36.0-linux/bin/lean
Lean 4.36.0, x86_64-unknown-linux-gnu
compiler commit 611c117bfaf7b7ae1cfcf246ce6fba31e8f509e9
```

The current shell has no `lean`, `lake`, or `elan` on `PATH`, and the current
checkout has no `.lake` directory. Existing dependency source/cache roots
are under:

```text
/workspace/scratch/b2c15bdc70ea/open-math-research/.lake/packages/
```

All nine dependency Git HEADs match the current `lake-manifest.json`,
including mathlib revision `fc4f59e577feb1a4956671bc04ac18aaaf8cd842`.
Eight imported dependency build directories exist. `Cli` has no build
directory in this cache; it is not needed by the recorded R50/R51 mathlib
compile closure. This inventory is not a new successful source build.

The following **unexecuted** command runs the existing baseline verifier
with a new R52 output directory and only external dependency caches. It
does not overwrite any prior record; the runner requires output creation
with `exist_ok=False`.

```bash
python3 - <<'PY'
import json, os, subprocess, sys
from pathlib import Path
root = Path('/workspace/scratch/e891c16bba0c/open-math-research')
toolchain = Path('/workspace/scratch/b2c15bdc70ea/toolchain/lean-4.36.0-linux')
packages = Path('/workspace/scratch/b2c15bdc70ea/open-math-research/.lake/packages')
manifest = json.loads((root / 'lake-manifest.json').read_text())
deps = [packages / p['name'] / '.lake/build/lib/lean'
        for p in manifest['packages']]
deps = [str(p) for p in deps if p.is_dir()]
deps.append(str(toolchain / 'lib/lean'))
subprocess.run([
    sys.executable,
    str(root / 'audit/narayanan01/round51_resumed/run_ci.py'),
    '--output', str(root / 'audit/narayanan01/round52/formal_verification/baseline_attempt01'),
    '--lean', str(toolchain / 'bin/lean'),
    '--dependency-path', os.pathsep.join(deps),
], cwd=root, check=True)
PY
```

The runner makes a new empty `objects/`, puts it first on `LEAN_PATH`, and
explicitly source-compiles R50, R51, independent definitions, and the
approved adapter before its frozen axiom check. It removes the current
checkout's project build path. The explicit dependency argument above also
omits the older checkout's project build directory. Dependency `.olean`
reuse is allowed and must be disclosed as such; this is a fresh **project
object** build, not a complete rebuild of mathlib.

For a later approved R52 contract, retain this isolation pattern and compile
R50, R51, the new R52 module, independently frozen R52 definitions and exact
typed wrappers in dependency order. Its verifier must freeze definitions
and wrappers before seeing implementation, preserve genuine failures, and
record every public definition/theorem/adapter axiom closure. This audit
has neither prepared nor approved those R52 sources.

## 7. Minimal binding to actual existing R51 success

Read sources were the saved raw envelopes and actual downloaded artifact
records under
[remote_9882c517](../../round51_resumed/formal_audit/publication_ci_review/remote_9882c517/).
The intake did not start another remote run or recompute the witness.

| Evidence item | Observed binding |
|---|---|
| Run `47335992747` | `9882c517fb5946e292169329d423a19a77a038b0`, attempt 1, completed/success |
| Job `145051370771` | Same exact SHA/run; all ten recorded steps success |
| Artifact `15840603882` | Same run and SHA; name `narayanan-r51-9882c517fb5946e292169329d423a19a77a038b0` |
| Artifact ZIP recorded digest | `4ef12cfd80cd61ccff080880ce4db433795b4e49511cbedb31932baa411192d2`, 841241 bytes |
| Fresh receipt | `passed=true`, empty new project-object directory; four compile commands and one axiom command, all return code zero |
| Fresh receipt SHA256 | `425fee541f3cc47c38c5cc39ac1094d2b512876d4412333697053fc56ee3ec18` |
| Fresh project cache exclusion | `/home/runner/work/open-math-research/open-math-research/.lake/build/lib/lean` removed |
| Actual axiom record | Exactly 28 closures; no extra axiom, missing/extra/duplicate closure, or compiler diagnostic error |

The current R50, R51 and independent definition/adapter source bytes match
the fresh artifact's source hashes. The approved specification and all six
frozen runtime hash gates also match. `intake.json` retains the exact input
hashes and environment inventory observed during this audit.

The actual compiler-output hash is
`59c3e0de13b4972e5897a333515d102631e5fd6dad0963461f7e2efdf499e791`.
These facts support the seven-definition/seven-theorem finite-algebra
interface on the old publication commit, together with the previously
reviewed named `N=60` replay. They do not formalize the analytical graph
extensions, prove general short-profile closure, or prove the main
conjecture.
