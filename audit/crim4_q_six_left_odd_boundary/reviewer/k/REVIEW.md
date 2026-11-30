# Independent Reviewer: Pi/K support, rounds 1 and 2

## Verdict

**Round 2 PASS, for the support lemma only. Round 1 failed a real DFA
classification and is not approved.** The corrected Pi/K theorem supplies
an input for further M34 work; it does not itself prove M34's exclusion or
any exact parent value.

Both author objects were hashed before reading:

| Object | SHA-256 | Bytes |
|---|---|---:|
| R1 | `709b9a4a2b361413ee918c92fffc6199d3080127bf1721f5f3eda922557f088e` | 8197 |
| R2 | `f55a00b1796099e14fa909e9a14e240146f5648e5e3d71927ee5d4166be8041f` | 8844 |

Fixed old-source commit: `f03275461ca53370cce7fc7686566c8dbeb6a59d`.
No B/L/U/G/W result, author checker, sibling verification result, or
unfrozen M34 proof was used as an input to this support review.

## Actual adversarial finding and repair verification

R1 claimed that the odd K table's M23 child `(1,3,0,d)` was P in
DFA state 14. The new independent checker actually stopped on this
false assertion with exit code 1. For every odd d=3+2h, h>=0, the
exact static DFA calculation is:

| Reading stage | State |
|---|---:|
| Constant prefix ENEEENN | 12 |
| Then E cubed | 15 |
| Then any further EE blocks | 15 |
| Final N | 12 |

Thus the child is N, not P. R1's pre-N state 11, final state 14,
and three-zero/four-reply coverage were false. This was a gap in that
proof; it did not by itself refute the proposed K value. The finding
was sent to the author without this reviewing role drafting a repair.

The author supplied R2 with a real replacement certificate. I checked
the exact R1-to-R2 differences after both hashes were bound. The formerly
misclassified child now merges its initial 1+3 to Pi_d=(4,0,d), already
proved SG 2 earlier in the same note. This is a literal single move,
and the positive-odd Pi domain includes d=3. R2 records the true DFA
state 12 and correctly counts two zeros, one exact one and five
children with SG-2 replies.

The revised independent checker then completed and exited 0. R1's
checker and execution log are preserved as `r1_checker.py` and
`r1_execution.txt`; `finding_r1.json` records the exact countercheck.
No output from the failed complete check is treated as an approval.

## Source domains and bases

The old positive inputs were read at their fixed source blobs:

- Old Theorem 4 is `F_(s,k)(q)=(s,1^q,0^k,1)`, with s>=3, k>=1,
  q>=0 and s+k odd. Pi1=(4,0,1)=F_(4,1)(0)=2 meets all bounds.
- Four II.4 gives `(3,0,d)=3` for odd d>=3, exactly the later odd
  Pi induction steps. Four I.3 explicitly gives `(4,d)=3` for
  positive odd d; this is not inferred from an unproved row family.
- Closure §2.1 explicitly gives K0=(1,1,2,0,0)=1 as the conjugate
  of `(3,0,1,1)=1`. The new base identity was independently checked
  in both boundary-word and partition encodings.
- Four's dependency table gives `(1,2,0)=1` at even parameter 2.
- The four old exact SG-2 drop targets are `(1,0,2,0)`,
  `(1,1,1,0)`, `(2,2,0)` and `(1,1,2)`. Four III.2, III.1,
  II.1 and the R-star even-2 row respectively include these exact
  endpoints. In particular the positive-odd endpoint 1 in III.1
  is explicitly established.

The source hashes are in `source_manifest.json`. No old positive proof
was repeated and no source's rejecting DFA state was assigned a nimber.

## Complete tables and well-foundedness

Pi has five raw operations and four distinct children; only M12=M23
duplicate. Its positive parity induction starts at Pi1, uses only
predecessor parameters >=1, and has exact even option values {0,2}
and odd values {0,1,3}. No Pi0 value is imported.

K has nine raw operations and eight distinct children on each positive
parameter domain, with only M34=M45 duplicated. Exact affine collision
equations exclude any other collision at c=2, d=3 or larger parameters.
Leading-zero trimming and all final deletions were checked literally.

For even c>=2, five distinct children are P and three have explicit
SG-1 replies: the short fixed `(1,2,0)`, the already proved even Pi,
and the smaller even K. The c-2 target is nonnegative, with c=2
reaching the exact fixed K0. No exact odd-K value is used in that
induction.

For odd d>=3, two children are P, the central child is K_(d-1)=1,
and five children have SG-2 replies. Four are final deletions to the
fixed short values; the fifth is R2's corrected M23 merge to Pi_d.
At d=3 the even-K call is K2. The complete mex is therefore 2.

The exact dependency graph is old inputs -> Pi -> even K -> odd K,
with the odd-K proof also directly using Pi. Inductions decrease the
positive Pi parameter by one and the even K parameter by two from
actual bases 1 and 0. The order is acyclic.

The displayed application to H=(1,1,1,1,0,d), merging its third and
fourth coordinates to K_d, is valid and proves only H!=2. It does
not exclude 2 from the longer M34 parent or supply that parent's
needed one-witness.

## Actual executions and retained evidence

`check_k.py` is a new K-specific independent program. Its generic
symbolic primitives reuse this reviewer's own source text; no prior
mathematical checker is imported or executed. It checks the three
complete table types in four parity-domain instances, exact finite EE
orbits, affine distinctness, named replies, conjugation and domain/order
claims. Old DFA code is parsed only for literal data.

There were two actual K executions:

1. R1: exit 1 on the false odd-M23 P assertion. Preserved failure
   program and log correspond to the original draft hash.
2. R2: exit 0, with every new check completed. `execution.txt`
   records its actual command from `/tmp`, timestamps, stdout and
   empty stderr. `result.json` records the corrected complete tables,
   new reply and resolved finding. Its 75 assertions are bookkeeping,
   not a measure of proof strength.

No SG evaluator, SG recursion, exploratory game-tree search, parameter
sweep, old test/certificate/CI execution, or rerun of B or continuation
mathematics occurred. This is model role-separated mathematical review,
not human peer review or a formal proof-assistant certificate. The next
Y/H and final M34 drafts require their own frozen inputs and review.
