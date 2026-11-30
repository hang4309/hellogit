# Q: a value-one terminal helper rules out one E5 reply certificate

**Status:** independently reviewed for the stated auxiliary lemmas,
conditional reductions and certificate obstructions. The target
X5(6,2)=2 remains unproved. See the
[separate review record](../audit/CRIM4_Q_SIX_LEFT_TWO_RIGHT_REVIEW.md).
Review requirements in the preserved author body have been met for
this stated scope; frozen originals and revisions remain archived.
**Fixed input checkpoint:** `5275716774783ba7434176e07e4f6d64d6062fac`.

For every odd d>=3 define

$$V^*_d=(2,0,1,1,d,0),\qquad
\Delta_d=(1,1,0,1,1,d,0).$$

We prove

$$\boxed{G(V^*_d)=1,\qquad G(\Delta_d)\ne1.}\tag{1}$$

This is a negative certificate for one proposed reply from the D3 child
of the interface E5_d=X_d(5,1). It does not assign the value of that
interface, its D3 child, or the principal target X_d(6,2).

## 1. Exact fixed inputs

Use `CRIM4_COMPOSITION_GAME.md`, Section 2 for the legal moves,
`CRIM4_Q_POSITIVE_AUXILIARY_LEMMAS.md`, Lemma 1 for protected
EE/NN even-length P words, and the accepted 17-state DFA for the
one exceptional P classification below. In addition use only
`CRIM4_Q_SIX_LEFT_EVEN_ROW.md`, Section 2, equation (2):

$$G(2,0,1,1,c)=1\qquad(c\ge0\text{ even}).\tag{2}$$

No new central-child reduction or other proof from this continuation
is needed. In every application below, c=d-1 is even and at least 2.

## 2. Complete eight-child mex

V*_d has four positive coordinates, five adjacent pairs and a final
deletion, hence ten operation types. They give exactly eight distinct
children; the only repeated groups are M12=M23 and M56=final deletion.

| Operation, using local coordinates | Complete child | Exclusion of SG 1 |
|---|---|---|
| D1 | (1,0,1,1,d,0) | P by the exact DFA chain below |
| D3 | (2,0,0,1,d,0) | Protected EE/NN even-length P |
| D4 | (2,0,1,0,d,0) | Protected EE/NN even-length P |
| D5 | (2,0,1,1,d-1,0) | Protected EE/NN even-length P |
| M12 or M23 | (2,1,1,d,0) | Protected EE/NN even-length P |
| M34 | (2,0,2,d,0) | Protected EE/NN even-length P |
| M45 | (2,0,1,d+1,0) | Protected EE/NN even-length P |
| M56 or delete final 0 | (2,0,1,1,d) | Decrement final d to the fixed SG-1 tuple (2,0,1,1,d-1), by (2) |

The parent's canonical word has length d+10, which is odd.
Every row described as protected retains initial EE and terminal NN,
has length d+9, and requires no leading or trailing trimming.
These six protected children are therefore P by the exact old lemma.

For the first row, the prefix (1,0,1,1) has DFA state 5.
Reading E^3 reaches state 8, and reading EE fixes state 8.
The remaining NN sends 8 to 5 and then 2, which is accepting.
Thus the first child is P for all odd d>=3; this is a fixed-point
proof for the entire domain, not a parameter sample.

The exceptional last child has a single legal SG-1 option at
c=d-1>=2 by (2), so it is not 1. Therefore the complete option
set of V*_d contains zero and omits one. Its mex is exactly one.

The collision description follows directly from the two zeros at
coordinates 2 and 6. The four decrements retain six coordinates and
have distinct zero patterns or a distinct leading coordinate. The
four merge/deletion child classes have five coordinates: their
second coordinates, third coordinates, or final zero distinguish
them throughout d>=3. In particular the d=3 endpoint creates no
new collision and calls (2) only at c=2.

## 3. The actual rejected reply route

There is a literal adjacent merge

$$\Delta_d\xrightarrow{M12}(2,0,1,1,d,0)=V^*_d.$$

Since its target has value one, G(Delta_d) is not one. On the
other hand the D3 child of E5_d is

$$J_d=(1,1,0,1,1,d,1),$$

and decrementing its final 1 gives Delta_d. Hence that particular
decrement cannot be an SG-1 reply for excluding value one from
J_d. This refutes only the proposed reply certificate. It does
not prove G(J_d)=1 or G(E5_d)!=1, and it makes no exact claim
about Delta_d beyond its exclusion of one.

The preliminary complete one-step inventory for Delta_d has twelve
operation types and ten distinct children; its only duplicate groups
are M23=M34 and M67=final deletion. That inventory motivated the
short V* lemma, but no other Delta-child positive value is assumed
or needed to prove (1). No tree expansion or SG evaluation is used.

## 4. Verification scope and dependency order

The source dependency is the already accepted even V row (2), then
the complete V* mex, then the literal Delta exclusion, then the
scope restriction on the proposed J reply. None uses E5 or X_d(6,2)
as an input. New symbolic checks are limited to the two named
one-step inventories, exact affine collisions, fixed DFA orbits,
and the explicitly specified moves. Old proof programs and tests
are not executed. Independent mathematical review is still required.
