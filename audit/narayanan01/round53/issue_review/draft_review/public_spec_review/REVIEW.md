# Independent approval of the exact R53 public Lean specification

## Verdict and approved handoff bytes

**APPROVE the nine definition bodies and all five complete theorem
signatures. No P0 or P1 defect was found.** The independent verifier may
freeze the specification, independent definitions and full typed wrappers
before a separate implementer starts work.

The approval binds both of these exact files:

| Public artifact | SHA256 |
| --- | --- |
| Original proposal `core_geometry/PUBLIC_SPEC_V1.md` | `5411307bfe7ed7ee7a7af65c15e5e57fac28ae0668bff511241aefaf1372748b` |
| Final public path `audit/narayanan01/round53/PUBLIC_SPEC.md` | `7bdbb7b6457d5943c68984f9e855c16f2b53b36c2606e0e19ba08c8ec58a205d` |

Each hash was checked before its content was read. The mathematical body
from `Proposed module:` onward is byte-identical, with SHA256
`f4f400fc1bcede89d10306604d2d7d6f84a7cc6b3edf42a77f423bb8bc6dbc12`.
The only changes are the title and the initial status paragraph. The
separate preread receipts, two snapshots, exact diff and body-identity
receipt are retained here.

This is mathematical and public-specification approval. The reviewer did
not read a new R53 implementation or any future frozen verifier package,
and did not run Lean. A fresh verifier must independently elaborate and
freeze its exact contracts, then later execute its implementation check.
This approval is not a formal execution result.

## 1. Definition review

The nine definitions are `Phi`, `typeBOriginalK`, `typeBNormalizer`,
`typeBSlots`, `typeBShortBaseline`, `actualLongK`, `ordinaryAlpha`,
`completeColumnBound` and `completeColumnMargin`.

Their bodies match the already approved one-core-C4 mathematics:

- `Phi` is the complete two-circle normalization, including the C4's 2/3.
- `typeBOriginalK` uses the literal positive-part original R21 gate with
  r=4m−6−d. All numerator subtractions are in Real after explicit casts.
  The Nat subtraction m−2 appears only in the intended discrete gate
  equivalence, where m>=3 makes its relation to integer subtraction exact.
- The four `typeBNormalizer` branches are assigned in the correct physical
  removed-block order: ordinary, core, mixed leaving c, mixed leaving v.
  They are complete W values; none is substituted for original K.
- `typeBSlots` unions four actual finite sets. The subsequent disjointness
  and cardinality hypotheses, rather than the definition alone, establish
  that they represent eight distinct directions.
- The short-baseline definition contains all four contributions. The long
  gate, repair factor, complete bound and margin have the correct constants,
  signs, factors and real denominators.

The referenced pre-existing load, added-load, raw-mass and normalization-
slack definitions were compared with their actual R51/R52 declarations.
Their full names and meanings agree. The inherited
`shared_missing_slot_repair` signature accepts the A application: at most
two changed directions, at least four actual missing directions with the
same raw weight, each changed increment at most its normalized old edge,
and one complete raw slot mass. It is not recounted as a new R53 theorem.

## 2. All five complete signatures

### `typeB_original_gate_nat`

The original numerator simplifies in Real to (6+d−m)/3. For x>=28,
3 Phi lies in (7/2,32/9], strictly below four. Positivity of Phi turns
the max-positive gate into the integer requirement 6+d−m>=4. With Nat
m>=3 this is exactly d>=m−2. The contract states the full equivalence,
not merely a sufficient half, and does not use actual W as admission.

### `typeB_complete_column`

All four two-element groups are explicit disjoint subsets of the complete
qualified index set Q. The exact per-slot raw weight and correct complete
W are hypotheses, while the resulting eight-direction normalized baseline
and raw mass are conclusions. The complement Q minus the short union
retains arbitrary nonnegative raw weights and arbitrary heterogeneous
normalizers at least one. Its raw long budget is the legitimate formal
slot bound, not an assumed normalized or final-load inequality.

Only group zero may receive increments, each at most twice its actual
normalized old edge. Summing its two directions gives the stated total
cap. The original K hypothesis implies d>=m−2>=1, allowing the four-term
baseline bound 9/28. The short raw mass is at least 9/16 and the complete
short baseline plus increment is at most 137/252. Their difference is
19/1008. The normalization-slack conclusion follows from the exact
raw-minus-normalized identity. The remaining raw bound and Phi give one
total raw budget of at most one, and every long W>=1 bounds its normalized
contribution. All nine conjuncts of the contract follow without assuming
any desired final-load statement.

### `one_core_long_original_gate`

The hypotheses imply ell>=x−1>=27 and Phi>0. With 0<=r<=30,
r/ell<=30/(x−1); with m>=3 the original positive-part numerator is at
least 3−30/(x−1)>0. Dividing by Phi yields exactly `actualLongK`.
The larger-ell generalization is sound and the exact graph application
uses ell=x−1. The graph proof of r<=30 and the original theorem W>=K
remain separate analytical inputs, as the specification says.

### `one_core_parameter_certificate`

The normalization, positivity, original long gate and nonnegative repair
factor follow for every real x>=28. Both nonconstant rational identities
are correct. After using the common positive denominator, their
numerators are respectively

    47x²−1821x+15004 = (x−28)(47x−505)+864,
    131x²−5241x+44044 = (x−28)(131x−1573).

The second expression indeed has denominator
306(x−22)(x−11) for 77/85 minus the complete bound. Its factors are
nonnegative on x>=28, giving the uniform bound 77/85 and margin at least
8/85. The strict final inequality follows. This is not a finite-even-length
substitution, and the stronger uniform comparison is valid.

### `one_core_complete_column`

L is explicitly a subset of Q. The exact complement Q minus L is the
disjoint union of two groups with four directions each; neither group can
silently omit an old short direction or overlap L. Their raw weights and
two actual complete normalizers yield, as conclusions, 1/(3m) and
1/(3m−r). From m>=3 and 0<=r<=2m−2, the latter denominator is at least
m+2>=5. Thus the complete short contribution is at most 14/45.

The long normalizers remain arbitrary functions bounded below by the
original-derived `actualLongK`, and the raw long mass remains an inequality.
The long normalized bound follows by dividing by the positive common
lower bound. The increment is supported only on L and bounded pointwise
by alpha times each actual normalized edge. Summing gives the one added
load used throughout. The exact partition yields the complete Q load;
the scalar certificate then gives the stated complete bound, the uniform
77/85 bound and strict capacity. Empty L and zero weights cause no missing
denominator or partition condition.

None of the five signatures assumes its target conclusion, uses a
circular definition or identifies complete W with original K. No final
column load or exact short normalized baseline appears as a premise.

## 3. Independent adversarial execution

The reviewer wrote and executed `check_public_spec_independently.py`.
It verifies the exact nine-name/five-signature inventory, preserves each
complete signature and its hash, and performs rational and polynomial
controls without reading an implementation or future verifier artifact.

The B specification is nonvacuous and its uniform bound is sharp for the
abstract finite-column assumptions. At x=28,m=3,d=1,t=0, use two slots
in each group with the prescribed raw weights and normalizers, one
remaining long slot of raw mass 7/16 and W=1, and maximum allowed
increments on group zero. The observed values are:

    short baseline = 9/28,
    total increment = 2/9,
    short raw mass = 9/16,
    short saving after repair = 19/1008,
    complete final load = 989/1008.

A targeted adverse case shows why the original gate must remain in the
contract. Replacing d=1 by d=0 produces K=27/32<1 but B normalizer
W=9/8>1. The same allowed-style allocation would then have complete load
5239/5040>1. The actual public `hgate` excludes this case. Substituting
actual W for K would therefore be a real mathematical regression.

The long finite-column bound is likewise attained by its abstract
assumptions at x=28,m=3,r=4, with exact short contribution 14/45,
long raw mass 7/16, all long W=51/32 and maximum allowed increment.
The long baseline is 14/51, the increment 49/153, and final load 77/85.
Using the pure-ordinary short baseline 2/9 would undercount by 4/45;
the public contract explicitly derives the larger correct value.

Both displayed polynomial identities were checked by exact coefficient
arithmetic, rather than by evaluation at selected lengths. The large Nat
boundary m=1000,d=998 versus d=997 was also checked to expose accidental
truncated subtraction inside the Real gate.

Execution returned zero with empty stderr. Checker SHA256:
`75f9b857891e535ea5fbf490baebb3659e97802ad5bbd53a838fb7b7df9b5520`.
Scientific stdout SHA256:
`6f2ec391a6da0999cb407146dfc163901f356cb875386ee4c30576c77cb5aeb8`.
Command, output and execution receipt are in `execution001/`.

## 4. Formalization and role boundary

The nine definitions and five full theorem types are the approved public
contract, with the specified exact finite-set partitions, cardinalities,
normalizer assignments, Nat/Real distinctions and increment support.
A shortened conclusion, modified gate, omitted short group or new assumed
load bound would require another public-spec review.

The specification correctly limits its formal claim to finite-weight and
scalar arithmetic. Legal graph operations, complete inverse inventories,
source identity, selectors, positive pool loss, full physical-column
compatibility and the graph-level source union remain the independently
reviewed analytical obligations. The arbitrary-n Narayanan conjecture
remains OPEN. No implementation execution or theorem proof has been
certified by this review.
