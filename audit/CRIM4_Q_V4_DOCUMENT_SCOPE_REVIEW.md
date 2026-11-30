# Independent scope review — v=4 summaries and handoff prefix

## Verdict

**APPROVE the new mathematical scope summaries. P0: 0; P1: 0; P2: 0.**

This is a review of the newly changed summary text and the supplied
handoff prefix. It is separate from the mathematical reviews and does
not rerun historical proofs. The summaries accurately report the
approved endpoint, two-gap, D/C-strip, and eighteen-child reduction
results. They do not claim that X_d(4,4), the full u=4 strip, or Q is
proved, and they do not assign an established value to the R/J/E
candidate reply targets.

## Frozen inputs

Each supplied SHA-256 was recomputed before the text was read:

| Input under `/workspace/scratch/261f044369bd/` | SHA-256 |
|---|---|
| `q_v4_doc_preview/CRIM4_Q_FAMILY_SYMBOLIC_REDUCTION.md` | `dc47449578865afc028dfde458ca7cfb1bf833da6552331933e8a97b828d0065` |
| `q_v4_doc_preview/CRIM4_POSITIVE_NIMBER_PROOF_PLAN.md` | `cc7c19571b3587a3987187c00020997c7eb5b5a4917d664d6fe626aa468d1407` |
| `q_v4_doc_preview/CRIM4_Q_LEFT_ZERO_BOUNDARY.md` | `5abadc2efb9a2c3f5873e06232885e24733d82db26e55422ac00e463bee63ae4` |
| `q_v4_handoff_prefix.md` | `96286adf82a2319b80c6f96e2fd14f2f6e3930441ce4e4b55f235512e38e7c85` |

The three previews were compared by exact unified diff against their
corresponding `research/` files at the old fixed checkpoint
`ab45922aec042178ac06f29c9feb0e1c6838ca04`. Only the newly changed
summary material and the supplied prefix are covered by this verdict.

## Findings

The Q summary correctly makes Section 15 the current checkpoint and
marks Section 14 as historical. This prevents the retained old odd-d>=5
base proof from being mistaken for the current endpoint-completed
range. The new result is accurately stated as odd d>=3 for X_d(4,2),
while both the two-gap and D/C strip theorems retain odd d>=5.

The two-gap family includes precisely D,R,C,A and all p,q>=0. The
derived internal-right-zero exclusion is stated for r>=1. Its r=1
reply uses the old even-central F theorem; its r>=2 reply uses Z.
The separate final-right-zero SG-1 witness is distinguished correctly.

The D/C strip statement has precisely P=D or C, odd d>=5 and even
n>=4. The summaries do not transfer it to R or A. They retain the
failed n=2 C-contraction warning, and describe the correct NN suffix
argument and the actual D/C row/rectangle/terminal-two inputs.

The eighteen-child accounting is consistent throughout: **11 old
exclusions + 1 new Z exclusion + 2 new C exclusions = 14**, leaving
the same four merge children. The old adjacent-zero
`(1^4,d,1,0,0,1)=A meld F_(d,2)(1)` reply is explicitly excluded
from the new-progress count.

All four remaining child tuples and their proposed response tuples
agree with the independently checked eighteen-child table. The two
left-merge candidates share `(3,1,d,1,1,1,1)`. The right-merge
candidates are `A meld J_d(0,0)` and `A meld E_(d-1)(1)`. At d=5,
these become the displayed J_5 and E_4 candidates. Their values are
clearly labeled unproved. The equivalence is correctly about the
four child exclusions, while the specific candidate values are only
sufficient routes.

The selected next candidate `(3,1,5,1,1,1,1)` is proposed for testing,
not assumed true. The endpoint-derived `(1^4,d,2,1)!=2` observation
is correctly limited to one helpful child exclusion in an attempted
even-central E proof. It is not represented as completing that proof.

The new links and anchors are consistent with the supplied new section
titles and intended proof-note names. The left-zero-boundary update
only redirects readers to the current scope. The general Q, exact
Q=3, staircase, and even-u>=6,v=0 one-witness gaps remain explicitly
open. No new SG sweep, CI, or Lean certification is claimed.

## Operational material outside this scope verdict

Statements about the external PR, public issues, personal Gmail,
permissions, and actions on main are observations supplied by the root
agent. This reviewer did not independently access those accounts and
does not certify those observations by approving the mathematics.

Likewise, the handoff's statement about a fresh-context Verifier must
be supported by that actual verifier's separate completed record before
publication. This scope report is the Reviewer record, not a substitute
for the fresh Verifier's work.

The supplied handoff is only a prefix. It contains the deliberately
unresolved `__MATH_SHA__` and `__MATH_SHORT__` placeholders. Approval
covers this prefix with those substitutions restricted to the actual
resulting mathematical commit. The combined final HANDOFF file was
not supplied here, so the promised byte-preservation of its historical
tail still belongs to the integration check; this report does not
claim to have verified a final concatenation that it has not seen.

No preview, mathematical draft, historical repository file, or handoff
was edited by this reviewer.
