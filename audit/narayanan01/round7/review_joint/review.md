# Round 7 joint residual certificate — independent mathematical review

## Verdict and severity

**Accept the stated, scoped joint Hall certificates. No P0 or P1 defect found.**

This is an internal, fresh-context review by a separate instance of the same model. It is not an external referee report, a different-model review, a Lean proof, or a proof of the original Narayanan inequality. I did not author or edit either submitted proof. I independently wrote and executed the accompanying standard-library checker; I did not read or run the author's verification code.

- **P0: none found.** The reviewed claims concerning actual row normalization, five new target spectra, recovery counts, shared-column capacity, and the stated unbounded sufficient ranges survive the checks below.
- **P1: none found.** No unaccounted source eligibility change, target-column duplication, missing same-length identity, or invalid denominator was found.
- **P2: acknowledged residual scope.** General sources with actual `Psi < 1` or `Xi < 1` remain unproved unless a separately established component extension applies. The old T35 obstruction, all-odd-length single-even-column overload, fixed positive odd-layer limitation, and K4–bridge–triangle collision remain unresolved. The draft correctly preserves these limitations; they do not block its stated partial theorems.

## Frozen handoff and reproducibility

The two supplied hashes were computed and matched **before reading either proof**. The read-only research repository initially had the exact supplied HEAD.

| Input | Verified SHA-256 / commit |
|---|---|
| `research/NARAYANAN_01_PENTAGON_JOINT_RESIDUAL.md` | `120d56f743f56c0e4d823ec3e57851a36e1104a1e32d054ad3c95a8a07ed6c4b` |
| `research/NARAYANAN_01_PENTAGON_FOUR_CYCLE_CAPACITY.md` | `c5fdf1befe49d689a40fb3818e4d90cd9b987affff5ca63bb0dfbd3a1b8a0e28` |
| Initial repository HEAD | `5f9b536e552348c1f17a76c5ef75c8cc7a8edfaa` |
| Independent `check.py` | `9c03b0efe2be22485c3526a6fde8895ede2d638107e94f5359b1f7dede0c0837` |
| Executed `stdout.txt` | `4d2f888cca3b07b9e8a0b142c2d294e25aaf38f4c66cbb3d214dd6f0df204d9d` |

The checker verifies both new proof hashes before decoding their contents. It also verifies four retained proof inputs against the fixed base commit: `TWO_ODD_JOINT_HALL`, `TRIANGLE_EVEN_RESIDUAL`, `MERGE_AND_MATCHING`, and `MIXED_34_HALL`. It permits later repository commits while insisting that those input bytes remain unchanged. No old checker or proof suite is rerun.

Public command from the repository root after installing this review directory:

```sh
python3 audit/narayanan01/round7/review_joint/check.py --draft research/NARAYANAN_01_PENTAGON_JOINT_RESIDUAL.md --technical research/NARAYANAN_01_PENTAGON_FOUR_CYCLE_CAPACITY.md --repository-root .
```

The recorded run exited **0**. Output is deterministic and contains no local absolute paths or timings. `SHA256SUMS.txt` seals the checker, actual output, and this report. The checker is deliberately limited to exact polynomial arithmetic and a small collection of named local maps and columns; it does not enumerate all graphs or produce growing-order tables.

## Mathematical audit

### 1. Two actual normalizations and one shared budget

The construction first divides each admitted old row by its actual total `q_s >= 1`, then forms `rho`. It computes the round-6 triangle row using that same `rho`, retains only sources with actual `Theta >= 1`, and divides each retained triangle row by its own actual `Theta`. Therefore every old/retained-triangle row equals one, every such column is at most one, and the resulting `sigma` is nonnegative.

The draft never uses `7/4`, `2`, a channel-only lower bound, or a qualification bound as a replacement normalization denominator. Those numbers enter only subsequent inequalities. Formal old inverse slots are restricted both by F-edge legality and by the selected old certificate's source eligibility.

The independent implementation keeps the original Gamma eligibility rule separate from actual `q`. A named 15-vertex local row has

\[
q=32440/31119>1,\qquad \Gamma=29611/31119<1.
\]

It is correctly excluded when the chosen old certificate is the original Gamma-defined U5. The old proof also permits an explicitly chosen actual-degree extension; that is a different allowed choice, not a reason to silently change eligibility in a calculation. The new theorem works with either established choice because it uses the corresponding actual table throughout.

For the new families, assigning `sigma(t)/d_X(t)` only to actual edges is valid: an existing edge has positive actual inverse degree. The P spectra are mutually disjoint, and B's spectrum is disjoint from all four P spectra. Thus P and B do not double-spend a column. Restricting to `Psi >= 1` and `Xi >= 1` only lowers column loads. The double-sum proof applies to every mixed source subset and gives one Hall relation. The claimed recovery via deterministic reconstruction of the global matching table is correctly distinguished from a local inverse without slot information.

### 2. Forward maps and all reverse identities

For P, D's root distinguishes its five outputs. Ordering two matching blocks and orienting each produces eight possible predecessors; there is no rotation quotient after the root is fixed and no identification of opposite source directions. V has exactly the legal insertions into the oriented four-cycle, at most four. Since `e >= 6`, its four-cycle is uniquely identifiable.

For M, a root originally in the five-cycle selects a consecutive four-vertex block in the target; a root originally in the even cycle selects a five-vertex block. Each case has at most `e+4` slots. They cannot produce the same source because the root's original cycle is different. Forward cuts are recoverable from the two original supports, so candidate multiplicities are not mistaken for different neighbors. A missing cross-edge spoils at most four candidates, giving the stated `10e-4g` lower bound.

For C, the `e=6` target has **two concrete directed five-cycles**. Both retained-original-five-cycle identities count. The checker obtains five inverse insertions for each identity, total ten; deleting one root edge leaves eight actual predecessors. At the separate `e=8` identity boundary, only the seven-cycle can receive the root, giving seven predecessors. Every checked predecessor maps back to the actual target.

The B merge retains its unique two-cycle. The two inverse block lengths are two and three, with total at most `2(e+2)`. No additional matching identity or arbitrary orientation factor is available. At the named `e=6` fixture, P's four forward/reverse degree pairs are `(5,8)`, `(5,4)`, `(60,20)`, `(6,10)`; B's pair is `(36,16)`. A single missing cross-edge changes P's merge degree from 60 to 56 and B's from 36 to 32. The prospective direct-release B channel, which is not used in the theorem, correctly has four inverse slots into a P-D column.

### 3. Old I, MAIN, and triangle occupancy

The relevant old I predecessor types are:

| New target | Old I predecessor type | Other relevant occupancy |
|---|---|---|
| P-D: root, `C_e`, two two-cycles | `C_(e-1)` and three two-cycles | No triangle channel |
| P-V: root, `C4`, `C_e` | Either `C3+C_e+TP` or `C_(e-1)+C4+TP` | No triangle channel |
| P-M: root, `C_(e+4)` | `C_(e+3)+TP` | Triangle M |
| B: root, `C_(e+2)`, one two-cycle | `C_(e+1)` and two two-cycles | Triangle D |

Old S/C/P produce two odd cycles and do not enter these all-even spectra. MAIN's T4/T6/T44 spectra do not enter them, except the formal P-D coincidence at `e=6`; there `n=11`, `k=5`, and the original MAIN requirements `Delta >= 5`, `k >= Delta+2` cannot hold. The omitted T33 supplement is not silently added.

The V identity `C3+C_e+TP` has actual old total at most

\[
\frac{6(e-1)}{7e-4}+\frac e{7e-1}
=1-\frac{17e-2}{(7e-4)(7e-1)}<1.
\]

It is excluded in every graph, including the optional actual-degree old extension, and is not a MAIN source. The other V identity contributes at most `3e/(7e-4)` after restricting eligibility and normalizing; the resulting V residual bound is used within its valid domain. Excluding B from the old table does not claim B has already been covered.

### 4. The unbounded ranges

For `e=8 Delta+6+x`, `x >= 0`, the triangle D lower bound is at least one and the triangle M comparison with `3/4` has numerator

\[
x^2+(6\Delta+13)x+28\Delta+38>0.
\]

Hence every triangle source is present and has actual `Theta >= 7/4`. Its normalized M-column load is at most `4 rho/7`, leaving `sigma_M >= 3 rho/7`. Combining that residue with the P merge degree and inverse bound yields the stated M-row lower bound. The D column pays all three old matching blocks; its stated old-row lower bound and residue are correct.

The independent integer-polynomial calculation reconstructs the numerator directly from the two rational row bounds and recovers the displayed cubic, including positive constant 10800. All denominator factors, residual numerators, and degree factors are positive on the declared parameter region. At `Delta=0,e=6`, the two lower bounds are exactly `1/2` and `4/7`, total `15/14`.

The h=5 and h>=4 technical domains have positive denominators and D residuals. Their numerator identities agree. The h=5 domain alone does not imply the full triangle theorem, and the main draft correctly says so; h>=4's stated range does imply it. These are source-level sufficient conditions on the same P table, so their union is legitimate.

For B, the old I lower bound gives the stated `rho` estimate. The triangle D load is at most `rho/2` once actual `Theta >= 2`. The independent quadratic checks give exactly

\[
y^2+(10\Delta+8)y+6\Delta+3
\]

for the triangle M comparison at `a=12 Delta+7+y`, and

\[
x^2+(22\Delta+22)x+28\Delta+24
\]

for B's row-minus-one numerator at `e=24 Delta+20+x`. That range ensures both triangle comparisons, all denominator signs, and the earlier full-P threshold. Thus the stronger full-family joint theorem follows. Its `Delta=0,e=20` B-row lower bound is `155/154`.

### 5. Actual occupied-column calculation

On the single named complete-complement `e=6` fixture, the independently reconstructed old rows include every old channel, not just I. The normalized old loads on P-D, P-M, and B are respectively `41/229`, `205/459`, and `33/128`. P-V and P-C have zero admitted old load even though each has formal old inverse slots.

The actual triangle row is

\[
\Theta(A_8)=978307/274176.
\]

Using this exact value, each tested shared column satisfies

\[
\text{normalized old load}+\text{normalized triangle load}
+\text{all new incoming weight}=1.
\]

The resulting actual full rows are `Psi=2439126824053/685538847180` and `Xi=602032005/500893184`, both above one. These values are a concrete check of the defined table, not the basis for an inference across graph orders. The general conclusions instead follow from the symbolic inequalities and the local-map arguments above.

### 6. Independent odd-component extension

For an independent chordless C5 component, a full P source must use it as its five-cycle. V and M have no legal edges, A is absent, and old outputs have roots outside that component. Each P-D target has exactly the two cycle directions as predecessors; therefore `sigma_D=1` and the D row is `5/2`. After removing already covered P sources from the old component injection, a remaining component image cannot have exactly one external `R_e`, so it cannot collide with P-D; root location excludes P-C.

For an independent C3, a B source's triangle must be that component and its new merge relation has degree zero. For independent odd component lengths at least five, B cannot cover the component. This establishes the claimed B compatibility through actual relation emptiness, not through failure of a sufficient density condition. The established component injection may retain arbitrarily many even-numbered external odd cycles, but still requires a whole independent component and an empty residual path.

## Scope of acceptance

The accepted conclusions preserve O and all qualified triangle sources, add precisely the sources passing the actual P/B row criteria for arbitrary graphs, and include the full stated families on the two proved unbounded degree ranges. They do not settle arbitrary P/B sources outside those guarantees, arbitrary odd-cycle lengths, general mixtures of positive odd layers, nonempty residual paths, or the original arbitrary-graph permanent-versus-Hamilton-count problem. No original edge weights or directed/undirected counting convention has been changed.

All requested concrete risks were resolved without altering the proof drafts. No further optional testing was performed after the successful bounded checker run.
