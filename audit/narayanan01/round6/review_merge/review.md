# Fresh internal review: round-6 merge, matching, and isolated-component compatibility

Date: 2026-12-02.

## Verdict and review status

**Accept the frozen technical note within its stated scope. No P0 or P1 defect was found.** The two P2 entries below are limitations already acknowledged in the note; neither requires a correction to the reviewed mathematical claims.

This is a **fresh-context, same-model internal review**, not external certification. The reviewer did not author either frozen input and did not edit the repository, publish anything, rerun earlier graph enumeration, extend graph-order tables, run Lean, or run CI. The mathematical conclusions below come from independent forward/inverse and capacity arguments. The accompanying Python run checks named local examples and exact algebra; its successful assertions are not a proof of the general statements.

The main certificate was consulted to determine its actual source domain, new weights, and target spectra, especially equations (6)–(8). This report does not independently re-certify every theorem in that separate main draft or in the older papers.

## Frozen handoff and dependency hashes

Both supplied SHA256 values were recomputed and matched **before either frozen draft was read**.

| Input | SHA256 |
|---|---|
| `NARAYANAN_01_MERGE_AND_MATCHING.md` | `28a97152f45a707cacbfa71af34dd6b470376d2ccc1b7b2629fe251d5b07e316` |
| `NARAYANAN_01_TRIANGLE_EVEN_RESIDUAL.md` | `7e32c82e61a6fba81f394080c0d8e8e26dce85d48627cff5f02e602ce55f8d6b` |

The following dependency files were hashed before reading, then checked again by the actual run. No expected hash for these older files was supplied in the handoff; these are recorded content identities, not a claim of a separately verified publication seal.

| Dependency consulted | SHA256 |
|---|---|
| `NARAYANAN_01_COMPLEMENT_CANCELLATION.md` | `53a47da75d1e5ae57964682542df0e5c8c9d6d72e1ad00a4a95c52adca5790e7` |
| `NARAYANAN_01_BLOCK_RECOVERY.md` | `0807694c79c71ffac0ab21ea8eb7234b42fe07c1d8db8366b57c4773d7c17e08` |
| `NARAYANAN_01_TWO_ODD_JOINT_HALL.md` | `c2b55f3dfabdabb49eabf9631075bb30bb257e85d38402ca01642938010b87c2` |

The old two-odd certificate supplies the precise I weight, its all-source column bound, the U5 source qualification, the C/P root locations, and the MAIN spectrum exclusion used here. Its whole proof was not substituted by a self-reported audit verdict.

## Findings by severity

| Severity | Finding | Disposition |
|---|---|---|
| P0 | None. No reviewed mathematical claim was shown false. | No redraft required on this review. |
| P1 | None. No missing collision, inverse factor, or shared-column charge was found within the stated domain. | No blocking correction. |
| P2-1 | The isolated-component extension concerns full covers with empty residual path. It does not settle the old bridge example with nonempty-path competitors. | Already explicit in §§5–6; retain the limitation. |
| P2-2 | The component inverse depends on a fixed chordless odd cycle being an entire connected component. It does not justify recovery for overlapping odd cycles in a general component. | Already explicit in §5.3; retain the limitation. |

## 1. Forward merge, direction retention, and inverse slots

Write the original directed odd cycle as Q of length a and the selected original directed even cycle as R of length b, with a odd and at least 3, b even and at least 4. The merged length is c=a+b−1.

For J_Q, the released root v identifies the original Q vertex, and Q−v is a fixed directed path. The output contains that exact support and direction inside one cycle. Its other vertices identify the selected R, and the two changes between the Q and R supports identify the cut edge of R. Thus different cuts do not create the same actual target. This remains true when the original source has several even cycles of the same length: their supports, not their lengths alone, identify them.

For J_R, the released root identifies the selected original even cycle. The Q support is unchanged and known from the fixed source. Its boundary in the merged cycle identifies the cut of Q. The root lies in Q for J_Q and in R for J_R, so the two classes cannot produce the same target from a fixed source.

No extra output reversal factor is available: the two path directions are inherited from the two original directed cycles. The stated complete-support forward degree 2ab is correct.

For a fixed target root v, a fixed concrete directed c-cycle C, and fixed a, the two inverse constructions are also distinct as actual sources:

- J_Q selects one directed interval of a−1 vertices. Adding v recovers Q, while the complementary directed path closes to R.
- J_R selects one directed interval of a vertices. It closes to Q, while v closes the complementary path to R.

Each class has c possible interval starts. A proper cyclic interval of fixed length has a different support for each start here. Within a class, two starts therefore cannot give the same Q support. Across the two classes, v belongs to Q in one reconstructed source and to R in the other; they cannot be the same source. All old directions and untouched cycles are retained. Thus the actual inverse degree is at most 2c, and equals 2c on complete support.

There are (c−4)/2 allowed odd lengths a=3,5,…,c−3. Sources recovered from different a have different odd-cycle lengths, so the complete-support union has exactly c(c−4) sources per fixed single-cycle target. The distinction between one concrete C and a sum over several concrete target cycles is also correctly stated. The note does not spend 2c independently for every original odd length.

**Named checks executed.** For Q3+R6 in K9, all four specified pairs of input orientations gave 36 distinct outputs each, every output recovered the original directed source, and each fixed-length target had 16 distinct inverse sources. For Q3+R4+R4 in K11, all 48 outputs were distinct and inverse recovery retained the correct unmodified four-cycle. For one fixed root-plus-C10 target, a=3,5,7 each gave 20 distinct inverse sources and the union had 60, exactly c(c−4). Every generated inverse source forwarded back to that target.

## 2. The missing-edge coefficient is four

Fix a missing cross edge qr with q in Q and r in R.

In J_Q, q is a path endpoint only when the released vertex is the predecessor or successor of q in Q. For either endpoint role, the corresponding start or end of the R path fixes its cut edge. This gives two candidates. In J_R, exchanging the roles of the cycles gives two more candidates. The root sets for these two classes are disjoint. Thus a missing edge destroys at most four candidates in the combined relation.

The source cycles themselves use F edges, and each merge needs only the two stated cross edges. A union bound over the z missing cross edges therefore gives max(0,2ab−4z). Multiple missing edges can destroy the same candidate; this lowers the actual loss and does not invalidate the lower bound.

The executed Q3+R6 check deleted one cross edge and observed exactly four lost outputs, two in each class. Deleting the two cross edges of one selected candidate left 29 outputs, above the lower bound 36−8=28. This deliberately checks the overlapping-failure case rather than assuming all destroyed candidates are distinct.

## 3. Exact harmonic capacity obstruction

On n=c+1 labels, the target count is n!/c. For each allowed pair a+b=n, the source count is n!/(ab): the cycle lengths have different parity, so there is no interchange factorial. Directed cycles are divided by cyclic rotations only, consistently with the object convention.

The exact ratio is consequently

\[
R_c=c\sum_{a=3,5,\ldots,c-3}\frac1{a(c+1-a)}
=\frac{c}{c+1}\sum_{j=3}^{c-2}\frac1j.
\]

The partial fractions have no omitted endpoint: the a values give all odd integers from 3 to c−3, and the corresponding b values give all even integers from 4 to c−2. The exact threshold calculation is R_10=31/28.

For completeness, if H_c denotes the sum from 3 to c−2, the increment along even c is

\[
R_{c+2}-R_c
=\frac{2H_c}{(c+1)(c+3)}
+\frac{c+2}{c+3}\left(\frac1{c-1}+\frac1c\right)>0.
\]

Moreover c/(c+1) is bounded below by 6/7 for c≥6 and H_c diverges. Hence the ratio is strictly increasing and unbounded, and every even c≥10 has more sources than the restricted target pool. This is a genuine finite-set cardinality obstruction to that target restriction, not a failure of only one chosen local rule. The exact Fraction calculation in the checker confirms the named c=10 value; the increment and divergence arguments establish the unbounded conclusion.

## 4. Normalization and the single-even residual bound

For a target consisting of a root and a unique c-cycle, c≥8, the old I source must have one (c−1)-cycle and one two-cycle, with no old long-even cycle. The old edge weight is 1/(2c). No old S/C/P output has this all-even spectrum. MAIN uses T4, T6, or T44, so it cannot occupy this target either.

The two matching endpoints yield r_s≤2Δ. Thus the actual full old row q_s satisfies

\[
q_s\ge\frac{4(c-1)-8\Delta}{2c}
=\kappa:=\frac{2(c-1-2\Delta)}c.
\]

Normalizing by the actual full row q_s preserves every old source and only decreases edge weights. Since every old source contributing to this column has q_s≥κ and the unnormalized column is at most one, the normalized column is at most 1/κ. For c>4Δ+2, κ>1, so

\[
\rho_J\ge 1-\frac1\kappa
=\frac{c-2-4\Delta}{2(c-1-2\Delta)}.
\]

The note correctly uses the complete row, including any other old channels, as the normalization denominator. It does not divide by a rough lower bound or allocate a second entire target pool.

For a new triangle-plus-e-cycle source, substituting c=e+2, multiplying by the forward lower bound 6(e−2Δ), and dividing by the fixed-triangle inverse bound 2(e+2) gives exactly

\[
\frac{3(e-2\Delta)(e-4\Delta)}{2(e+2)(e+1-2\Delta)}.
\]

The stated sufficient range e+2≥12Δ+10 for this term alone is valid. Setting e=12Δ+8+x gives the exact difference numerator

\[
3(e-2\Delta)(e-4\Delta)-2(e+2)(e+1-2\Delta)
=x^2+(10\Delta+10)x+16\Delta+12>0
\]

for Δ,x≥0; the denominator is positive there. The checker verified this as a polynomial identity with rational coefficients, rather than sampling parameter values. Its named c=8, Δ=0 calculation gives q_s≥7/4, residual at least 3/7, and merge contribution at least 27/28, consistent with the separate main draft.

## 5. Matching inverse and factorial capacity burden

With a fixed target root and t two-cycles, recovering a length-(2j+1) original cycle requires choosing its j matching blocks, ordering them, and directing each block. These choices give

\[
\binom tj j!2^j=\frac{2^j t!}{(t-j)!}.
\]

No division by reversal is allowed: reversing the reconstructed odd cycle gives a different source. There is also no division by rotation after the root has fixed the start of the reconstruction. Conversely, the directed cycle written immediately after that root has a unique sequence of the paired positions (1,2),(3,4),…, so no different selected-block order or orientation can produce the same source. Complete support makes every slot legal.

For n=2t+1 labels, the source count is

\[
\frac{n!}{(2j+1)2^{t-j}(t-j)!},
\]

and the target count is n!/(2^t t!). Their ratio is exactly the note's equation (12). At t=j=2 it equals 8/5. The ratio of successive pure cases is 2(j+1)(2j+1)/(2j+3); its numerator minus its denominator is 4j²+4j−1>0 for j≥1. Thus the growth claim is correct.

The named target with t=4,j=2 produced 48 different inverse sources and all mapped back to the same target. Its exact full-support cardinality ratio is 48/5. The pure t=j=2 and t=j=3 ratios also agree with the stated growth factor 30/7. These checks retain all ordering and direction choices.

## 6. Isolated chordless odd component: recovery and compatibility

### 6.1 Why every full cover contains the whole component cycle

Let the fixed component Q0 be an odd chordless cycle C_L. A simple cycle of length at least three in this component must be the entire L-cycle. If a full cover did not use it, the component would have to be covered only by two-cycles, which cannot cover an odd number of vertices. Therefore every full cover uses Q0 in one of exactly two directions. This remains true when other components have arbitrary internal edges and overlapping odd cycles.

Fixing two distinct roots u0,u1 codes the two directions. After removing the selected root, the remaining path has a unique perfect matching. The output root lies in the known Q0, gives the direction, and the matching on Q0 can be replaced by that directed whole cycle. The cycles outside Q0 are untouched. This reconstructs the entire source, including its directions and decomposition, not merely its support.

The output is a valid positive object: the residual path has one vertex, all matching edges are F edges, and the covered set has n−1 even vertices and is nonempty because L≥3.

### 6.2 Why the old certificate cannot use these root positions

Every old U5 source is a full cover with exactly one odd cycle. By the preceding argument, that odd cycle must be Q0.

- I needs cross-component edges between Q0 and an outside two-cycle, which do not exist.
- S would need to create proper odd cycles using chords of Q0, which do not exist; it is already empty for L=3 or 5.
- C and P release an outside vertex, so every actual output root is outside Q0.

Thus all old U5 columns rooted in Q0 have zero load. Excluding already-covered U5 sources from the new deterministic injection preserves the old certificate and cannot introduce collisions.

MAIN cannot add a missing occupancy case. Each vertex in Q0 has F-degree two and hence G-degree n−3. The condition k=(n−1)/2≥Δ+2 with Δ≥n−3 would imply (n−1)/2≥n−1, impossible for n≥3. This rules out MAIN on this pressure domain.

### 6.3 Why the actual new certificate is also compatible

If L≥5, an A_e source cannot cover Q0, so A_e is empty. If L=3, every A_e source must use Q0 as its triangle and one even cycle on all the outside vertices.

For these sources, M is empty because there are no cross-component F edges. Their D targets have roots in Q0, old load zero, and exactly the two original triangle orientations as inverses. Each source therefore receives D row weight 3/2 under the actual residual-capacity certificate, so these sources are all included by its precise Θ≥1 rule even without a global degree hypothesis. Their C targets have roots outside Q0.

The isolated-component injection would intersect the D targets if these same A_e sources were kept in its source domain. The note explicitly removes them. After their removal, an injection output cannot have outside cycle data consisting of exactly one even cycle: such data would imply that its original source was precisely an A_e source. It therefore cannot coincide with a new D target. Root location excludes every new C target, and M has no target. This is the needed actual-target argument; it does not depend on tagging a channel name or adding an auxiliary target label.

The executed C3 disjoint union K8 example exercises a nonempty old U5 family and nonempty new family in the same graph. A specified old triangle-plus-four-pairs source has 48 P outputs and actual row 8/5, all with outside roots. A specified opposite-direction pair of A8 sources has the same three D targets, two inverse directions per target, zero M degree, and eight C outputs with outside roots. Four additional specified sources, with outside R4+R4 or Q3+Q5 data, give four distinct injection images, recover exactly, and have no collision with those old/new output sets. These local checks accompany, rather than replace, the general separation argument above.

### 6.4 Arbitrarily high positive odd-cycle layers are allowed

The number of vertices outside Q0 is even, so any full cover there has an even number of odd cycles. The injection leaves all of them unchanged. Hence its images may have 0,2,4,… odd cycles. For any h≥0, taking Q0 disjoint from 2h triangles realizes an image with 2h odd cycles. This is an unbounded construction, not an extrapolation from checked values.

The additional named test used C5 disjoint from four triangles. Both selected directions of Q0 recovered exactly and their positive images retained four odd cycles. This catches an accidental restriction to zero/two odd targets. It does not turn the partial full-cover result into a cancellation of all negative configurations.

## Reproduction and evidence limits

`check.py` uses only Python's standard library. In a publication layout with these paths, run:

```sh
python3 audit/narayanan01/round6/review_merge/check.py --draft research/NARAYANAN_01_MERGE_AND_MATCHING.md --main research/NARAYANAN_01_TRIANGLE_EVEN_RESIDUAL.md --repository-root .
```

The `--repository-root` option verifies the three recorded older dependency identities. It may be omitted when only the two frozen drafts are supplied. Running without path options executes the portable mathematical checks but does not verify any document hash.

The actual run used the same options with the local frozen-draft and repository paths and exited with code 0. Its full unedited standard output is `stdout.txt`. `SHA256SUMS.txt` binds this review, the checker, and that captured output. The checker was not copied from the author's tests and does not import the repository or execute its code.

The named cases check concrete multiplicity, orientation, support, and target-overlap risks. The parameter-wide conclusions rest on the proofs recorded above. No conclusion here certifies the original inequality for arbitrary graphs, the nonempty-path bridge benchmark, a general overlapping-cycle inverse, novelty, or Lean formalization.
