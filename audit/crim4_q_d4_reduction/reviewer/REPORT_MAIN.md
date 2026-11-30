# Independent review: original-D4 main conditional reduction

## Verdict and grading

**APPROVE the frozen main manuscript within its stated scope.** The three
new exact positive results are E_c=(2,0,2,c,0)=1 for even c>=2,
Y_d=(2,0,2,d,1)=1 for odd d>=3, and L_c=(2,0,0,c,1)=1 for even
c>=4. The X_d=(2,0,0,1,d,1) exclusion from one is a valid actual-edge
consequence. The complete R, A, H, and three-condition Bgap equivalences
are correct conditional mex statements. None discharges original D4.

- **P0: none found.** All checked mathematical assertions, domains,
  complete tables, reply identities, and logical equivalences hold.
- **P1: none found.** No omitted legal row, exceptional affine collision,
  invalid source instantiation, or unsupported positive dependency remains
  inside the claimed scope.
- **P2: scope limitations only.** Author execution/provenance history and
  reported prefreeze corrections were not inspected. The phrase "three
  Bgap conditions" is the exact stage of this frozen main note; a later
  announced supplement has not been opened and is not a premise of this
  review. A publication assembly must identify each frozen stage rather
  than treat an earlier residual count as a later global conclusion.

The mathematical reviewer did not edit the author's manuscript. The first
two mathematical reviews were sealed before this file was opened. Only
the frozen main math, the already reviewed companion math, and the exact
accepted sources at the fixed commit were used. No current author code,
output, provenance, certificate, or other reviewer directory was opened.

## Frozen inputs and accepted source audit

The main mathematical input was hash-verified before its first content
read:

    c0890f4f98208aaee82b2afd04bd9435401bd747928b0ea0aa153c17d5e7ed75
    CRIM4_Q_ORIGINAL_D4_REDUCTION.md

The exact accepted commit used by every source command is
`b7084d4cd0c3bdc12126109f3278a7b51a7d896c`.

All 18 source paths listed in the manuscript's appendix were fetched
with `git show` at that exact commit, and their bytes matched every
claimed SHA-256. The exact command, source bytes, stderr, and return
code are retained under `accepted_main/`. The positive statements and
their parameter conditions were read directly; they were not inferred
from theorem names. The relevant contracts are:

| Accepted source | Exact contract used |
|---|---|
| Composition, Sections 1-2 | Decrement positive coordinates, trim leading zeros only, merge adjacent coordinates, drop the final coordinate |
| Literal DFA file | The fixed transition tuple and accepting set {0,1,2,4,10,14,16}, extracted as literal AST data only |
| D4 odd B, equation (1) | (1,1,0,1,1,d) has SG 2 for odd d>=3 |
| Five-left odd terminal zero, equations (1)-(2) | (1^5,d,0) has SG 1 and (1^5,d,1) avoids 1 for odd d>=3 |
| D6 odd support, Section 3.1 | (2,0,1,d,0) has SG 1 for odd d>=3 |
| M34 odd support, Section 5.1 | (2,2,d) has SG 1 for positive odd d |
| Terminal-two support, equation (6) | (1,0,c,1) has SG 1 and (1,0,0,c,1) has SG 2 for positive even c |
| Second-zero last reply, equation (2) | (2,0,0,t,1) has SG 2 for odd t>=3 |
| Four III.2, equation (2.3) | (1,0,0,c,0) has SG 1 for positive even c |
| Four I.6 / II (0.1) | (2,0,0,t) has SG 0 at positive even t and SG 3 at positive odd t |
| Three-left interface, equation (1) | (1,1,1,d,1) has SG 1 for positive odd d |
| D6 odd support, Section 4.1 | (2,0,1,0,d,1) has SG 1 for odd d>=3 |
| V2 zero-reply obstruction, equation (1) | Vstar=(2,0,1,1,d,0) has SG 1; Delta avoids 1 through its actual M12 to Vstar |
| Six-left even row, equation (2) | (2,0,1,1,c) has SG 1 for even c>=0 |
| Second-zero last reply, equation (1) | (1,1,0,1,d,1) has SG 2 for odd d>=3 |
| D6 terminal supports, Section 8 | (1,1,1,0,1,0,d,1,0) has SG 1 for odd d>=3 |
| D8 odd support, Section 5 family B | (1,1,1,0,1,1,d,0,0) has SG 1 for odd d>=3 |
| V2 first-merge reduction, Section 2 | Exact prefix (2,1,0,1,1) before (d,1,0) gives SG 1 for odd d>=3 |
| Five-left even interface, equation (1) | (1^5,c,1) has SG 1 for even c>=4 |
| Old Theorem 3 | Only an OAE prefix before the specific suffix Y_d(1)=(d,1,0), for odd d>=3 |
| Four II.2, equation (2.2) | (1,0,0,1,t) has SG 1 for positive odd t |
| Original two-right ledger | Original D4 is exactly H; its current accepted scope leaves D3,D4,D5,M23,M45 open, with original D7 additionally open at d=3 |

The broader positive inputs referenced by these accepted results are not
re-proved or re-executed; the task fixes them as the accepted baseline.
The D8 support's domain was checked in its actual subsection: it does
include d=3 even though that old note's original principal D8 theorem
had a narrower d>=5 domain. The main manuscript uses the support alone.

## Independent complete one-step reconstruction

`main_review.py` constructs the six parent tuples from their definitions
using exact affine coordinate pairs, independently enumerates all legal
one-step operations, and compares the resulting grouped successors to
the frozen mathematical tables. It also independently reconstructs each
word and DFA profile. Internal and terminal zeros are never trimmed.

| Family and exact domain | Raw operations | Different children | P children | Non-P children | Row pairs |
|---|---:|---:|---:|---:|---:|
| R_d, odd d>=3 | 15 | 14 | 8 | 6 | 91 |
| E_c, even c>=2 | 8 | 6 | 6 | 0 | 15 |
| Y_d, odd d>=3 | 9 | 8 | 5 | 3 | 28 |
| L_c, even c>=4 | 8 | 6 | 1 | 5 | 15 |
| A_d, odd d>=3 | 13 | 12 | 4 | 8 | 66 |
| H_d, odd d>=3 | 17 | 16 | 6 | 10 | 120 |
| Total | 70 | 62 | 30 | 32 | 335 |

All 62 independently generated tuples, operation groups, prefix words,
prefix states, seed exponents, EE fixed points, tails, and final states
match the manuscript. Every legal label occurs exactly once in the raw
inventory. The grouping is literal equality over the parameter domain.
The complete generated records are in `main_derived.json` and stdout.

All 335 different-row equalities were solved exactly as affine systems:

| Family | Different lengths | Constant contradiction | Sole root 0 outside domain | Inconsistent roots 0 and 1 |
|---|---:|---:|---:|---:|
| R | 48 | 41 | 1 | 1 |
| E | 9 | 5 | 1 | 0 |
| Y | 16 | 10 | 1 | 1 |
| L | 9 | 4 | 1 | 1 |
| A | 35 | 29 | 1 | 1 |
| H | 63 | 55 | 1 | 1 |
| Total | 180 | 144 | 6 | 5 |

Thus no additional collision occurs anywhere in a stated domain,
including d=3, E's c=2, and L's c=4. For all same-length pairs the
complete coordinate equations and exact obstruction are retained in the
derived JSON. There is no numerical search bound or parameter sample.

## Whole-domain P/N identities and exact endpoints

Each variable child is independently factored as u E^(p+b) v. With m
equal to the least permitted parameter (3, 2, or 4), the reviewer checks

    q=delta(0,u), r=delta(q,E^(m+b)), delta(r,EE)=r,
    final=delta(r,v).

Every parameter p in the domain is m+2k with k>=0. Therefore the finite
EE identity proves the entire domain, not just the starting parameter.
Accepting states yield value zero; rejecting states supply no exact
positive value. Each positive assertion is justified separately below.

Three endpoint facts matter:

- In E_2, D4 gives (2,0,2,1,0). The prefix reaches state 5,
  the one-E seed reaches 8, EE fixes 8, and NN gives 2. Thus the
  actual coordinate 1 is covered directly, with no positive theorem
  borrowed outside its range.
- Y_3's D4 reply is E_2. The new E proof covers that exact value,
  so an old c>=4 theorem is not being used at c=2.
- L is proved only at even c>=4. Its D4 child uses accepted
  (2,0,0,c-1,1)=2 with odd c-1>=3. This child finishes in DFA
  state 5 and is not P. The proof uses its exact old value 2.
  Having the same P/N profile at a smaller c would not extend that
  old positive-value contract, and the manuscript does not do so.

For X at d=3 the reply parameter d+1 is 4, inside the L domain.
The older even V call uses c=d+1>=4, within its even c>=0 theorem.
FiveEven uses the same c=d+1>=4. No even family at parameter 2
is inferred from one of these >=4 results.

## New positive results: complete mex and acyclic dependencies

E has six different options, all P by the full-domain DFA profiles.
The option-value set is exactly {0}, so E has value 1.

Y has five P options. Its remaining three options have these checked
literal replies:

| Y child | Actual operation | Target with SG 1 |
|---|---|---|
| D3: (2,0,1,d,1) | D5 | Accepted (2,0,1,d,0) |
| D4: (2,0,2,d-1,1) | D5 | New E_(d-1), even parameter >=2 |
| Drop: (2,0,2,d) | M12 | Accepted (2,2,d) |

Every child therefore avoids value 1 and a zero child exists, so Y=1.
The dependency order is accepted sources, then E, then Y. No A, H,
R, or Bgap assertion is used.

For L, the six complete rows have the following independent reasons
to avoid 1:

| L row | Reason |
|---|---|
| D1 | Exact accepted SG 2 for (1,0,0,c,1) |
| D4 | Exact accepted SG 2 at odd c-1>=3 |
| D5 | Actual D1 to accepted (1,0,0,c,0)=1 |
| M12/M23/M34 | Actual D1 to accepted (1,0,c,1)=1 |
| M45 | Exact accepted SG 3 for (2,0,0,c+1) |
| Drop | P, hence SG 0 |

Thus the complete L mex is 1. This branch uses only old accepted
facts. The actual edge X_d --M45--> L_(d+1) then proves X_d!=1.
The separate Ezero_c=(2,0,0,c,0) exclusion follows by its actual D1
to accepted (1,0,0,c,0)=1 at even c>=2. Neither exclusion is an
exact-value theorem for its source.

## R: correct witness set and exact no-two condition

The checker verifies that original X_d(6,2) D4 is exactly H, and that
H's final deletion is exactly R. R's eight P rows already supply zero.
Its six remaining rows are A,C,M,I,E,T in the manuscript's notation.

The actual edges A --drop--> (1,1,0,1,1,d) and
T --D1 with leading trim--> (1,1,0,1,1,d) reach accepted SG 2.
They prove A!=2 and T!=2. They do not prove A!=1 or T!=1.
The checked I final decrement reaches accepted (1^5,d,0)=1,
which proves I!=1 but leaves I!=2 open.

Consequently every R option avoids 2 exactly when C,M,I,E all avoid
2. Independently, a one option exists exactly when at least one of
A,C,M,E,T has value 1. The P rows cannot provide it, and I cannot
provide it because of its actual SG-1 reply. Therefore:

    R=2 iff [C!=2 and M!=2 and I!=2 and E!=2]
              and [1 belongs to {G(A),G(C),G(M),G(E),G(T)}].

This is precisely the main manuscript's equivalence. The reviewer code
asserts both complete partitions, including A and T in the possible-one
set. Nothing about their SG-2 replies removes them from that set.
This is the critical logical distinction in this reduction.

If the condition were proved, the actual H drop would exclude H from
2. The implication has only that direction; H!=2 does not imply that
its drop R has value 2. The frozen note states the sufficient route
correctly and does not assert it has been completed.

## A: the two remaining conditions and rejected replies

A has four P rows. Its six other completed no-one rows are checked by
these exact facts:

- D1 M12 reaches accepted (1,1,1,d,1)=1.
- D5 M12 reaches accepted Wv=(2,0,1,0,d,1)=1.
- D7 M12 reaches accepted Vstar=(2,0,1,1,d,0)=1.
- M45 M12 reaches the newly proved Y_d=1.
- M67 M12 reaches accepted EvenV_(d+1)=1.
- Drop is the accepted odd B of exact value 2.

The two remaining literal children are Bgap at D2 and Cgap at D4.
Thus zero is present and the complete options avoid one exactly when
both Bgap and Cgap avoid one. This proves the stated necessary and
sufficient condition for A=1, without proving either remaining
inequality. If Bgap were later proved 1, A would have options 0,1,2
and hence be at least 3; that conditional lower bound is correct.

The candidate edges from Cgap were independently reconstructed:

    Cgap --M12--> X_d, already shown not to be 1;
    Cgap --M34--> (1,1,0,1,d,1), accepted exact SG 2.

The first is not an SG-1 certificate, and the second proves only
Cgap!=2. Neither solves the needed Cgap!=1 condition. No reverse
move or multi-step reply has been treated as a legal single edge.

## H: seven completed non-P exclusions and three residuals

The companion terminal results used for H D2 and M56 were independently
approved and sealed before this main input was read. Their exact tuples
are T2=(1,0,1,0,1,1,d,1,0) and T56=(1,1,1,0,2,d,1,0).
The main checker verifies the two last-coordinate decrements to them.

For H D3, independent cumulative row construction from prefix increments
(1,1,0,0,1,1) yields top-to-bottom rows (4,3,2,2,2,1) and left-to-right
column heights (6,5,2,1). Their odd-indexed entries are all even. The
word is ENEN|NN|ENEN. Old Theorem 3 therefore applies to exactly this
OAE prefix before Y_d(1)=(d,1,0), with d odd>=3 and n=1. No arbitrary
positive-value prefix lift is being assumed.

The seven non-P no-one rows and their actual operations are:

| H row | Local reply | SG-1 target basis |
|---|---|---|
| D2 | D9 | Independently reviewed T2 |
| D3 | D9 | Exact OAE-prefix suffix theorem above |
| D6 | D9 | Accepted D6 T2old exact tuple |
| D8 | D9 | Accepted D8 family B, valid at d=3 |
| M12 | D8 | Accepted exact P1-prefix terminal theorem |
| M56 | D8 | Independently reviewed T56 |
| M78 | M34 | Accepted (1^5,d+1,1)=1, even d+1>=4 |

The six P rows are D7,D9,M23,M34/M45,M67,M89. The three remaining
non-P rows are D1 (S), D5 (O), and drop (R). These disjoint lists
exhaust all sixteen children. Since zero already occurs, H=1 is
equivalent to all three remaining rows avoiding 1, exactly as claimed.

The S drop and R D1 both reach A literally. They would exclude S/R
from one if A were established as one, but A is conditional here.
The O final-decrement target is only a candidate, and the terminal
companion explicitly leaves its corresponding family unproved. No
unjustified terminal-zero generalization fills this row.

## The nested Bgap reduction at this frozen stage

The independently reviewed gap note gives the exact five-condition
Bgap equivalence. The main note checks two additional old SG-1 edges:

    U4=(1,0,1,1,d,1) --M12--> (1,1,1,d,1)=1;
    U5=(1,0,0,1,d+1,1) --M56--> (1,0,0,1,d+2)=1.

ThreeOdd covers the first at odd d>=3. Four's H formula covers the
second at positive odd d+2>=5. Both operations act on the displayed
six-coordinate child and are single adjacent merges.

Removing these two known-not-one rows from the earlier exact condition
leaves U1,U2,U3. Thus Bgap=1 iff all three avoid one; equivalently,
Bgap!=1 iff one of the three has value 1. Combining this with the
A equivalence gives exactly the main note's conditional description:
A=1 iff Cgap!=1 and at least one of U1,U2,U3 has value 1.
No side of these alternatives is established by this main pass.

The later odd-gap supplement remains unread at this seal. Its announced
purpose does not alter the reasoning or verdict for these frozen bytes.

## Evidence, limitations, and sealing

The independent checker verified 31 literal edges, as well as all six
full one-step tables, all 335 affine pair systems, every finite DFA
profile, the OAE geometry, and the exact conditional row partitions.
The full evidence is `main_derived.json` and
`runs/main-symbolic-review-r1/`. The executed source, its hash, command,
stdout, stderr, and exit code are preserved. This run completed with
exit code 0 and empty stderr; no failed mathematical checker execution
occurred in this pass. Source-domain excerpt reads are also preserved.

No SG evaluator, SG recursion, game-tree expansion, parameter sweep or
sample, old checker/test/certificate/CI execution, or current author
executable was used. No value for R, A, H, Bgap, Cgap, the original
parent, general Q, or a staircase was assumed. The principal results
remain conditional exactly where the manuscript says they do.

The accepted original-parent ledger already identifies the same remaining
open obligations; the new scoped supports and conditions do not close
one of those original no-two rows. The current original-D4 status is
therefore still open.

This report and its evidence are sealed in `MAIN_SHA256SUMS.txt` and
`MAIN_SHA256SUMS.sha256.txt` before the final mathematical supplement
is opened. Later publication checks may inspect bytes and provenance
without modifying this sealed mathematical judgment.
