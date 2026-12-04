# Independent mathematical review of the R54 public Lean specification

Decision: **APPROVE the exact proposal bytes** for subsequent independent
pre-implementation freezing. No P0, P1, or P2 defect was found in the fourteen
definition bodies or nine complete theorem contracts. This is mathematical
and interface review, not a Lean elaboration, implementation, build, or CI claim.

The input was hashed before reading. Its SHA256 is
`04079432c7b69931775d8b09b208ee100428120128a0d3e09cbea59ba134dd84`.
The untouched input and first-read receipt are `reviewed_spec.md` and
`hash_gate.json`. Approval applies equally to a byte-for-byte canonical copy;
any changed definition, binder, premise, or conclusion requires a new gate.

## Contract-by-contract findings

| Contract | Independent mathematical finding |
|---|---|
| `counted_missing_slot_repair` | Correct for every Nat c, including zero. Each changed term is at most c b because W>=1; at most two such terms give 2 c b. One actual missing set of cardinality at least 2 c supplies this amount. The full U/L/Q ledger then proves the column inequality. No pre-summed increment bound is assumed. |
| `mixed_original_gate_nat` | Correct. For real x>=28, 7/6<Phi<=32/27, so 7/2<3 Phi<=32/9<4. The literal positive part and integer a+b-m therefore give exactly a+b>=m+4. All incidence subtractions occur in Real. |
| `literal312_pool_no_withdrawal` | Correct for all real x>=6. Only group 0 passes original K; group 1 has K<1<W and remains rejected. The eight formal directions give raw short mass 2/(3 Phi), six rejected directions give 1/(2 Phi), and the two admitted directions give normalized mass exactly 1/9. Every qualified long term remains with its own W. H+2/5 has margin (19x-88)/(45(7x-4))>=13/855, hence actual withdrawal is zero. |
| `long_original_gate_25` | Correct with the stated real ell>=x-1, m>=3, and 0<=r<=25. The positive-part numerator is at least 3-25/(x-1)>0. Division by the positive Phi gives the literal longK25. |
| `long_original_gate_20` | The same argument with r<=20 gives longK20. The contracts do not pretend to prove the graph's missing-incidence bounds. |
| `shared_core_parameter_certificate` | The rational identities, strict denominator positivity, alpha comparisons, kappa comparison, and uniform 121/122 margin are correct throughout the real half-line x>=28. The per-edge margin numerator is (x-28)(11x-107)+144; the uniform-column comparison numerator is (x-28)(87x-782). |
| `receiver_original_qualification` | Correct for the fixed group order. The first two groups always qualify. Substituting their actual degrees into mixedOriginalK gives exactly da+db+eta>=m+1 and db+dc+eta>=m+1. Qualified W>=1 follows from the same gates. Two raw directions divided by the literal W equal the stated pair mass, with no extra factor two. |
| `receiver_short_scalar_bound` | Correct for arbitrary Nat degrees and cross counts, not only graph-enumerated cases. With no qualified positive-h pair all increments vanish and the sum is <=1/2. For eta=0 an active qualified pair forces m=3 and both incident degrees two; two gates give 1/6+1/2=2/3 and one gate gives 7/12. For eta=1 the bound is 1/5+4/9=29/45. Exactly one shared ha+hb+hc<=1 is used. |
| `shared_core_complete_column` | Correct. The exact U and Q unions force all eight formal short slots and every long slot into the proper ledger. Original qualification equivalence, unit formal raw mass, complete short and long bounds, the exact gate-plus-normalization slack identity, and the positive uniform reserve are conclusions. The final 2/3 or 121/122 inequality is not a hypothesis. |

The unchanged referenced declarations were read directly from
`Narayanan50CoupledRestoration.lean`, `Narayanan51ShiftedRoot.lean`,
`Narayanan52MixedProfiles.lean`, and `Narayanan53CoreC4.lean`. Their finite-sum
definitions and `exact_slot_ledger` have the advertised meanings. The new
counted theorem is necessary: the old R52 missing-slot repair has coefficient
one and does not itself supply coefficients two or three. The existing
selective-normalization theorem can supply the long per-direction raw cap.

## Independent boundary controls

`independent_contract_probe.py` is a new reviewer-owned exact-rational probe;
it imports no drafter or implementation code. Execution 001 passed with empty
stderr. Its source SHA256 is
`8507b6101eccb6719031e03894be73a7bd5b0f1f39d88c5e09dbeef2b0d5d0cb`, and its
stdout SHA256 is
`ae14eaa329afb1a944369a7eb1fe09a0cb752cd6f721e9e89a28b33fbdc7998b`.

The diagnostic controls include 6,084 literal Nat-gate cases, 2,364 feasible
scalar simplex vertices, the x=6 zero-loss boundary, and c=0,2,3 counted
missing-slot columns. These finite checks are not substituted for the
universal analytic arguments above.

A synthetic finite-weight common column satisfying the proposed contract
attains exactly 121/122 at x=28: short baseline 5/12, short increment 1/4,
long baseline 14/61, and long increment 35/366. This tests the interaction of
both positive arrival types in one formal ledger. It is explicitly an algebraic
contract example, not an assertion that the graph realizes this column. A
second example at x=57/2 retains heterogeneous long normalizers and checks the
same full ledger. The separately reconstructed physical R54 mixed witness has
positive short arrival and zero long arrival, as recorded in its own review.

## Approved scope and boundaries

This approval covers the exact fourteen definitions and nine theorem signatures
as finite real-weight certificates. It does not certify graph reconstruction,
physical inverse completeness, the eleven-support classification, legality,
selector recovery, source uniqueness, or the main conjecture. Those remain
explicit analytic obligations reviewed in the component and union reports.
No production R54 implementation or independent verifier package was inspected
to obtain this approval; no Lean execution is claimed here. The future verifier
must bind to these exact approved bodies and signatures and retain separate
pre-implementation provenance.
