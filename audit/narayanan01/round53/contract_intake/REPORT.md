# R53 independent verifier: inherited contract intake

Date: 2026-12-04 UTC. Initial repository and remote baseline:
`9e84591563543285c5bdbc82bc2cc1e2b24a1411`.

**Ready to receive the reviewer-approved R53 public specification.** The
inherited sources, frozen contracts, compiler, pinned dependency revisions,
and R52 evidence are available and internally consistent. This intake does
not propose an R53 theorem, freeze an R53 contract, or certify new mathematics.
The R53 specification, drafts, reviews, and implementation have not been read.

The verifier read the complete `adversarial-spec-verification` skill. Its
current role is independent formal-contract verification, separate from
mathematical drafting, mathematical review, and production Lean implementation.
All writes in this phase are confined to this directory. No Lean source
module or graph control was rerun; the only compiler invocations were
`--version` and `--print-prefix`. No production source, workflow, old evidence,
commit, remote object, issue, or pull request was modified.

## 1. Fixed original target

`Narayanan01.lean` has SHA256
`7f94301256a63220bdb1a581c5526f2e8bd76602a8e0899ff48fc2fc6fc230a9`.
Its exact unproved proposition is:

```lean
def Conjecture : Prop :=
  ∀ n : ℕ, 1 ≤ n → ∀ G : SimpleGraph (Fin n),
    hamiltonCount G ≤ (loopedAdjacency G).permanent
```

The graph is arbitrary, simple, and undirected. `loopedAdjacency` is the
natural-number zero/one matrix with entry one exactly when `i = j ∨ G.Adj i j`;
the file proves its equality to `1 + G.adjMatrix ℕ`. Hamilton orderings are
`Equiv.Perm (Fin n)` satisfying adjacency at consecutive positions indexed by
`Fin (n - 1)`. There is no closing edge, and reversal is a separate ordering.
The singleton case is one. The counting interpretation and singleton theorem
are established; the arbitrary-size inequality remains **OPEN**, expressed as
a definition rather than an axiom or theorem.

R50–R52 prove finite arithmetic interfaces. Their dependency chain does not
encode the original graph problem, qualify actual graph sources, or establish
the completeness of a physical graph column.

## 2. Exact inherited types and normalizers

The verbatim declaration signatures, including binder order and typeclass
requirements, are retained in `inherited_declaration_signatures.txt`.

### R50: actual combined row loss

Namespace `Narayanan50CoupledRestoration` uses real weights. Except for the
complete ambient row-conservation theorem, the target type has only
`{T : Type*} [DecidableEq T]`; actual pool and exit identities are `Finset T`.

| Definition | Exact body |
|---|---|
| `withdrawalFraction H h` | `if H = 0 then 0 else max 0 (H + h - 1) / H` |
| `totalLoss P f rho` | `∑ t ∈ P, rho t * f t` |
| `uniformIncrement P A f rho` | `totalLoss P f rho / (A.card : ℝ)` |
| `updatedRow P A f rho t` | `f t - (if t ∈ P then rho t * f t else 0) + (if t ∈ A then uniformIncrement P A f rho else 0)` |

`withdrawal_fraction_contract` assumes `0 ≤ H ≤ 1` and `0 ≤ h ≤ 1`, retains
the zero-load boundary, and proves five conclusions: nonnegative withdrawal,
withdrawal at most `h`, exact removed excess, and updated load in `[0,1]`.

`finite_combined_row_restoration` additionally requires `[Fintype T]`,
`Disjoint P A`, positive `A.card`, globally nonnegative `f`, and `0 ≤ rho ≤ 1`
on `P`. It proves seven conclusions, including conservation of the complete
ambient row sum. `two_pool_increment_bound` assumes two disjoint pools, their
union disjoint from the repair set, both pool cards equal to positive `A.card`,
constant pool weight `c ≥ 0`, and separate coefficient caps `a,b ∈ [0,1]`.
It bounds the one common increment by `(a+b)*c`. The four-exit specialization
has cards exactly four and caps one and one half.

### R51: weighted finite columns

Namespace `Narayanan51ShiftedRoot` uses arbitrary
`{I : Type*} [DecidableEq I]`, finite sets `S : Finset I`, and real functions
`w W d : I → ℝ`. It does not require equal weights or a constant normalizer.

| Definition | Exact body |
|---|---|
| `normalizedLoad S w W` | `∑ i ∈ S, w i / W i` |
| `addedLoad S d` | `∑ i ∈ S, d i` |
| `completeSlack S w W` | `(1 - ∑ i ∈ S, w i) + ∑ i ∈ S, w i * (1 - 1 / W i)` |
| `ordinaryTriples C` | `Finset.univ.filter (fun i => i ∉ C ∧ i - 1 ∉ C ∧ i + 1 ∉ C)` on `ZMod n`, `[NeZero n]` |
| `kappa x` | `(6*x - 78)/(5*x)` |
| `alpha x` | `8/(x - 25)` |
| `margin x` | `(x^2 - 143*x + 1950)/((6*x - 78)*(x - 25))` |

`complete_weighted_column` assumes a common lower bound `1 ≤ k ≤ W i`,
`a ≥ 0`, nonnegative raw weights summing to at most one, and
`0 ≤ d i ≤ a*(w i/W i)` on the complete specified set. It proves the eight
public consequences, including `completeSlack = 1-normalizedLoad` and
`normalizedLoad + addedLoad ≤ (1+a)/k`. Its last implication gives
`addedLoad ≤ completeSlack` when `1+a ≤ k`.

`ordinary_triples_count` takes **explicit** `n` and proves
`n ≤ (ordinaryTriples C).card + 3*C.card`. The counted-increment theorem
uses positive naturals `m,g`, bounds `P.card ≤ 4*m*b` and
`4*m*g ≤ A.card`, constant pool weight, and coefficients in `[0,1]`.
It derives the actual increment bound `(b/g)*c`; it does not require
pool/exit disjointness for that arithmetic estimate. The R51 gate and strict
parameter certificates apply to every real `x ≥ 128`.

### R52: complete finite slot ledger

Namespace `Narayanan52MixedProfiles` retains arbitrary finite real-weight
columns and introduces these exact definitions:

| Definition | Exact body |
|---|---|
| `rawMass U w` | `∑ i ∈ U, w i` |
| `missingSlack U L w` | `rawMass (U \ L) w` |
| `gateSlack L Q w` | `rawMass (L \ Q) w` |
| `normalSlack Q w W` | `∑ i ∈ Q, w i*(1-1/W i)` |
| `mixedK x` | `(9*x-117)/(8*x-2)` |
| `ordinaryAlpha x` | `8/(x-25)` |
| `mixedMargin x` | `(x^2-204*x+2891)/((9*x-117)*(x-25))` |
| `twoCircleK x` | `(18*x-234)/(7*x-4)` |
| `twoCircleMargin x` | `(11*x^2-561*x+5782)/((18*x-234)*(x-25))` |
| `twoCircleFullBound x` | `2/9+x*(x-17)/(6*(x-25)*(x-13))` |
| `twoCircleFullMargin x` | `(11*x^2-481*x+4550)/(18*(x-25)*(x-13))` |

The full ledger theorem assumes `Q ⊆ L ⊆ U`, `rawMass U w = 1`,
nonnegative weights on `U`, and `W i ≥ 1` on `Q`. It derives

```text
1 - normalizedLoad Q w W
  = missingSlack U L w + gateSlack L Q w + normalSlack Q w W,
```

and the nonnegativity of every slack and of the normalized load, which is at
most one. These are finite-set hypotheses, not encoded graph-legality or
original-qualification predicates.

The selected-normalization theorem requires the stronger bound `k ≤ W i`
only on `C ⊆ Q`; it retains `W i ≥ 1` on all other qualified entries and
requires zero increment there. It proves both the pointwise bound and the
whole-column bound with exact surplus
`(1-(1+a)/k)*rawMass C w`. The shared-missing-slot theorem uses one actual
finite `Z ⊆ U \ L`, with `C.card ≤ 2`, `Z.card ≥ 4`, common weight `c`, and
selected increments at most `w/W`; it derives the column bound `1-2*c`.

The inherited two-circle complete repair theorem applies for real `x ≥ 30`
and `m ≥ 3`. Its eight short entries have specified raw weights and exact
normalizers `m/A`, where `A=(7*x-4)/(6*(x-1))`. It proves their exact load
`2/(3*m)`, a complete long-load bound `x/(6*(x-13))`, and the total bound
`twoCircleFullBound x < 1`. These short-entry assumptions cannot be claimed
for a core-touching C4 without the separate graph calculation. The separate
per-long-entry certificate retains its threshold `x ≥ 38`; the mixed-profile
certificate retains `x ≥ 190`.

## 3. Original graph accounting retained for future interpretation

R21 fixes one actual row with all permitted channels. For odd cycle length
`L_i`, retained even skeleton `E`, and matching count `m`, the original data
are

```text
Phi(E) = sum_(R in E) |R|/[2(|R|-1)],
A_i = Phi(E)+(L_i+1)/(2L_i),
beta(s,t) = 1/(4*L_i*A_i) on an actual channel-i I edge,
K(s) = sum_i max(0,m-r_i/L_i)/A_i.
```

Admission remains the original `K(s) ≥ 1`. A larger actual `W_s` does not
admit a row failing that gate. R36 uses the complete deduplicated original
row sum `W_s` once, setting `f_st=beta_st/W_s`. Its removed excess is
already represented in the current slack and is not a second budget.

At each physical target, an actual even circle `R` has `2|R|` formal inverse
slots of raw weight `1/[4(|R|-1)*Phi(E_t)]`. Every actual circle is counted
once; retained odd cycles do not introduce a multiplicity factor. With `U`
all formal slots, `L` legal slots, and `Q` originally qualified slots, the
analytical identification is

```text
H  = sum_(i in Q) w_i/W_i,
S0 = sum_(i in U\L) w_i,
SK = sum_(i in L\Q) w_i,
SW = sum_(i in Q) w_i*(1-1/W_i),
1-H = S0+SK+SW.
```

R52's final stated remaining obligation is an actual C4 meeting the core,
with one unbounded remaining even circle and originally qualified short
directions suffering actual pool loss. This intake records that boundary;
it supplies no classification, repair policy, new threshold, or mathematical
contract for the new family.

## 4. Integrity and prior successful verification

The collection script mechanically verified all **37** inherited source,
contract, workflow, manifest, and toolchain files against the exact initial
Git commit. `BASELINE_SHA256SUMS.txt` contains their recomputed hashes. The
three immediate implementation hashes are:

| Source | SHA256 |
|---|---|
| R50 | `33f9219e738025636eef088a2c17fbb5e99e22ce9401c6d1afef6b6bf7522c19` |
| R51 | `c32e7e37bcfebb070dbbabbf6624df4e3a65a483f7d0805fc54e64da397be28d` |
| R52 | `d0a373550abae8ba446235d80c060743d1608089fe520e28d826d4efda21450c` |

All **363** R52 seal entries, **6** frozen-contract entries, **6** verification
entries, and **128** remote-evidence entries rehash successfully. These counts
have overlapping files; they are separate integrity manifests, not independent
mathematical tests.

The preserved successful R50 wrapper used a documented proof-only adapter;
the original failed wrapper remains distinct. R51 likewise preserves a failed
original wrapper and a separate adapter whose only proof-call change makes
`n` explicit. R52 used its original frozen wrapper successfully with no adapter.
Future failures must be preserved, not overwritten or described as successful
frozen-byte execution.

The existing R52 remote artifact's actual command/output hashes were rechecked,
and the actual compiler log was parsed independently: **57 distinct closures**
exactly match the frozen declaration inventory, with axiom union only
`Classical.choice`, `Quot.sound`, and `propext`. This readback did not invoke
Lean, rerun a theorem, or substitute an old success report for actual output.

## 5. Exact proof and seal CI attribution

Read-only GitHub GET responses are retained in the four `*.envelope.json`
files and bound by `remote_read_receipt.json`.

| Event | Exact commit | Run | Observed result |
|---|---|---:|---|
| R52 proof publication | `530a82b48136f43f23b06a7609581c7463691c38` | `47346969354` | Completed, success, attempt 1 |
| R52 later evidence seal | `9e84591563543285c5bdbc82bc2cc1e2b24a1411` | `47348425453` | Completed, success, attempt 1 |

The seal run's sole job is `145094144842`, with the same exact commit and
successful recorded steps. Its artifact metadata identifies `15850300512`,
name `narayanan-r52-9e84591563543285c5bdbc82bc2cc1e2b24a1411`, 65,635 bytes,
and advertised ZIP SHA256
`4349b99d8ec9378fdce5d489793727f3a8543ab49a1cebfd23643f846e1475ba`.
This intake did not download or revalidate that later ZIP; the digest here is
explicitly metadata. The earlier proof artifact was already locally available
and its saved evidence was rehashed as described above. Neither run is R53 CI.

## 6. Compiler and future fresh-object build readiness

Observed executable:

```text
/workspace/scratch/b2c15bdc70ea/toolchain/lean-4.36.0-linux/bin/lean
Lean 4.36.0, x86_64-unknown-linux-gnu, Release
compiler commit 611c117bfaf7b7ae1cfcf246ce6fba31e8f509e9
binary SHA256 db7f559d05795e7af52e42bc966c90240a39dcb9712161c54c97afa546e20c00
```

No `lean`, `lake`, or `elan` is on the shell PATH, and this checkout has no
`.lake` directory. All nine external dependency Git revisions match the
pinned manifest; mathlib is `fc4f59e577feb1a4956671bc04ac18aaaf8cd842`.
Eight dependency build directories exist. `Cli` has no build directory in the
available cache, matching the inherited environment. No project-named
`Narayanan*.olean` was found at the retained dependency build roots.

A future verification run must create an empty project object directory, put
it first on `LEAN_PATH`, retain only those pinned external dependency caches
and the actual Lean library, and exclude both current and older checkout
project build paths. It must snapshot and hash exact source bytes, compile
the dependency chain and frozen contract in order, and record each command,
exit status, and raw output. Reusing pinned dependency objects is not a full
mathlib rebuild. No future R53 object directory or source compilation was
created in this intake.

The next authorized verifier step is to hash and read the approved public
specification, independently transcribe its full definitions and theorem
types, freeze those artifacts before implementation exposure, then verify
the later delivered implementation by an independent fresh compilation.
That step awaits the public specification and its approval/hash handoff.
