# Independent Reviewer: L, odd U, G, and the D5/M23 reply

## Verdict and exact reviewed inputs

**PASS for all four frozen mathematical objects, relative to their fixed
accepted theorem inputs and the separately reviewed Lambda auxiliary.**
No blocking mathematical finding or source-locator correction was identified.
Together with the earlier reviewed B proof, these four objects leave **M34
alone** in the selected parent's no-two ledger. They do not prove M34 or
an exact value for X5(6,0).

Every new draft was hashed before reading:

| Object | SHA-256 | Bytes |
|---|---|---:|
| L row | `7f23122e5a63bbf1912bac215626574de2936a380dbaa0f7e4533b6a5c53f7c4` | 3180 |
| Odd U | `9df81e1ade317b1b4428f3e91189b14a7f9f887243619ee793cf7937a7734f83` | 6295 |
| G response | `d1a63c8ed7dfa4d14be64466cb91fb266de4bde6e67f6f1f55dd0ef36e02653b` | 8787 |
| W reply for D5/M23 | `b91e5478e0583b89f35130f97661ff28d184fdb1f688988eb6a7b307c96da9d2` | 12782 |

The G hash is the coordinator's explicitly corrected 64-character hash,
verified against the actual bytes. The earlier malformed hash was not used.
All old source blobs remain pinned to
`f03275461ca53370cce7fc7686566c8dbeb6a59d`.

The already reviewed Lambda input is Section 2 of B draft
`754350906ad96d9d38f176ac2b0eaaabe920c1acf3d8937c4abfee8508ef43f8`.
Only its even-c>=2 auxiliary theorem is used by W. The B theorem itself
is not a W premise, and no B mathematical check was repeated. The B
bundle remains byte-identical to its frozen hash list.

This role did not read the authors' checker/results, sibling verification
output, the queued independent K support draft, or any unfrozen M34 draft.

## Complete table coverage and boundaries

The checker independently transcribes 13 all-parameter tables. Each table
covers every positive-coordinate decrement, adjacent merge, and final-increment
deletion. Exact affine collision equations cover every
integer h>=0, including each least allowed parameter.

| Family/table | Raw operations | Distinct children | Only duplicate group |
|---|---:|---:|---|
| L, each parity | 6 | 4 | M12=M23=M34 |
| Odd U | 9 | 8 | M34=M45 |
| G, each parity | 11 | 10 | M45=M56 |
| P, each parity | 8 | 6 | M23=M34=M45 |
| R odd | 7 | 6 | M12=M23 |
| F odd | 9 | 8 | M23=M34 |
| E even, c>=4 | 7 | 6 | M23=M34 |
| A even, c>=2 | 9 | 8 | M23=M34 |
| K odd in the W note | 9 | 8 | M23=M34 |
| W odd | 11 | 10 | M34=M45 |

Here names P,R,F,E,A,K,W are local to the W draft; in particular its
K_d=(3,1,0,1,d) is not another author's queued K family.

### L and odd U

Old Theorem 4 is exactly
`F_(s,k)(q)=(s,1^q,0^k,1)`, with s>=3, k>=1, q>=0 and s+k odd.
Its parameters (s,k,q)=(3,2,0) give the actual L1=(3,0,0,1)=2.
No L0 value is assumed. For c>=2, the four distinct option values of
L_c are {0,2} at even c, and {0,1,3} at odd c>=3, using only the
previous positive parameter. All calls to old `(3,0,d)=3` have odd
d>=3. Thus the strict c-1 parity induction has a valid positive base.

Odd U uses six explicit SG-2 replies and exact other values 1 and 0.
The two new-L replies are respectively an initial merge and a decrement
of the isolated second coordinate; the other four replies are literal
final deletions to fixed short SG-2 values. Four III.1 explicitly covers
`(1,1,1,0)=2`. Four III.2 (2.2) explicitly includes parameter 1 for
`(2,0,1,0)=2`. The other short inputs `(2,2,0)=2` and `(2,1,1)=2`
are displayed Four II.1 proofs. At d=3 the even-U input is U2 and
the new L input is L3, both included.

The accepted even-U theorem does not assume an exact odd-U value:
it excludes 1 from an odd predecessor by a reply to a smaller even U.
The new odd-U value therefore creates no circular dependency. The two
failed-target consequences H_d!=2 and A_d!=2 in the U draft are
correctly distinguished from exclusions of their own parents.

### G even and odd

The actual base G0=(2,1,1,1,0,0) is conjugate to `(3,1,1,1,0)`.
Both boundary-word reversal/interchange and partition transposition give
that same target. Old Lemma 2 applies with odd initial spike 3 and odd
one-tail length 3. This is an old exact SG-1 input.

The even G proof has eight P children and two children with actual
SG-1 replies, to fixed even U or to smaller even G. Its induction
starts at c=0 and decreases c by two. At c=2 the central reply is
exactly G0. It uses no odd-U theorem or assigned odd-G value.

The odd G proof has eight distinct children with actual replies to the
single U_d=2 target, an even G_(d-1)=1 child, and a protected-end
zero child. All listed local indices were checked. At d=3 only G2
and U3 are used. This proves odd G=2 and gives the two stated
single-step parent replies for D6 and M12.

### W's helper chain and the P0 boundary

The short X=(2,1,0,1) and Y=(3,1,0,1) bounds are justified by the
six displayed 0/1/2 witness edges. Their protected zero children
have lengths 6 and 8, and the nontrivial conjugate is exactly
`(2,1,0,0)'=(3,1,0)`. Only lower bounds >=3 are concluded.

P_c=(3,1,0,0,c) starts from P1=F_(3,2)(1)=2, which is in the
old theorem's actual q=1 domain. Its induction is used only for
c>=2, so the preceding parameter remains >=1. In particular
**P0=(3,1,0,0,0) is distinct from the fixed drop child
(3,1,0,0)**. The proof assigns no P0 value. Its even step has
exact values {0,2}; its odd step has zero, one, and four other
children excluded from 2 by explicit L_d replies. All four
operation types, including the triple coincident merge, are covered.

R_d has a complete no-one proof using L_d=2 and two literal SG-1
replies. Its fixed `(3,1,d-1)=1` input always has even d-1>=2.
F_d has zero and R_d=1 children, with its other children excluded
from 2 by the listed fixed or new targets. Its only prior-Lambda
use is at even d-1>=2, including d=3 -> Lambda2.

E_c is proved only for even c>=4: its odd predecessor has c-1>=3,
matching Four II.4 (4.3). A_c instead includes even c>=2; its old
odd-family call is at c+1>=3, and its c=2 central predecessor is
verified directly as P. Its terminal X has the already proved
lower bound >=3. Neither lemma assumes an unproved even or odd
extension. The K_d in this note has six distinct zero children,
one P_d=2 child and terminal Y>=3, so its mex is 1.

The final W table has two zeros, the proved K_d=1 child and seven
children with explicit SG-2 replies. All are literal single moves.
At d=3 its different even targets are exactly **A2 and E4**; it
never invokes E2. The other targets L3,P3,R3,F3,K3 all lie in
already established domains. W uses no smaller W value and no
current odd-U/G theorem.

## Source domains, order, and consequences

The following old-source boundaries were read in the fixed theorem text,
not inferred from script output:

- Old Theorem 4 includes q=0 and q=1 at (s,k)=(3,2).
- Old Lemma 2 includes Y3(1) and Y3(3).
- Four's exact short rectangle statements include the positive odd
  endpoint 1 used by U.
- Four II.4 (4.2) gives `(2,1,d)=2` and `(3,0,d)=3` only on odd
  d>=3, the actual domain used throughout.
- Four II.4 (4.3) gives `(2,1,0,t)=1` on odd t>=3. The separate
  lower bounds on E and A preserve this restriction.
- Fixed positive-even row inputs are used at parameters >=2.
- The accepted even-U theorem includes all even c>=0 and is independent
  of these new odd values.

After separating the stated decreasing inductions, the graph is acyclic:
fixed inputs -> L -> odd U; fixed inputs -> even G; then even G and
odd U -> odd G. Separately, fixed inputs/L/prior Lambda and the short
bounds -> P/R/F/E/A/K -> W. The only self-inductions are L(c-1),
P(c-1), and even G(c-2), with actual bases 1,1,0 respectively.

The parent edges are exactly:

- D5 `(1,1,1,1,0,1,d)` merges coordinates 2,3 to W_d.
- M23 `(1,2,1,1,1,d)` decrements coordinate 4 to W_d.
- D6 `(1,1,1,1,1,0,d)` merges coordinates 1,2 to G_d.
- M12 `(2,1,1,1,1,d)` decrements coordinate 5 to G_d.

Thus these four exclusions hold for odd d>=3. Combined with the earlier
reviewed B result for D4, the remaining selected-parent condition is M34.
The new objects do not prove it, do not assign X5(6,0)=2, and do not
settle general Q or the staircase conclusion.

## Actual execution and evidence boundary

The new independent `check_continuation.py` was actually executed once
from `/tmp` with explicit paths for the repository, four new proofs,
accepted prior-Lambda draft and output directory. It exited 0 on
2026-11-30 UTC. `execution.txt` records the exact command, timestamps,
stdout and empty stderr. `result.json` contains all 13 complete tables,
exact affine collision checks, finite-state orbits, named replies,
conjugations and domain/dependency observations. Its 245 assertion count
is diagnostic bookkeeping, not a measure of proof strength.

The arbitrary parameter is represented as a least allowed value plus
2h, h>=0. The checker closes the exact EE orbit of the fixed 17-state
DFA after each constant prefix/base exponent. Every claimed orbit is
the stated fixed point, so no bounded parameter sample is used. The
DFA source is parsed for literal data only and is never imported or run.
No positive nimber is derived from a rejecting state.

The prior B draft is hash-bound as an accepted auxiliary only. Its
checker and proof table are not executed by this program. No SG
computation, SG recursion, game-tree expansion, parameter sweep,
old program/test/certificate or CI execution occurred. Old source
proofs were read and reused, not re-proved. This is model role-separated
review, not human peer review or formal proof-assistant certification.

`source_manifest.json` binds every fixed source blob and each proof
input. `SHA256SUMS.txt` freezes this report, the new checker, result,
source manifest and actual execution log. The queued K support proof
and any later M34 supplement require separate review and are not inputs
or results of this frozen bundle.
