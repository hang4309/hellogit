# Q: a three-spike row with two intervening zeros

**Status:** independently reviewed proof, relative to the fixed inputs.
See the [review record](../audit/CRIM4_Q_SIX_LEFT_ODD_BOUNDARY_REVIEW.md) for the separate Reviewer and
fresh-context Verifier evidence. Review requirements in the preserved
author text below have been met for this note's stated scope.
Frozen input hashes identify the archived author objects, before these
publication-only status edits. The combined current conclusion is in
[the odd-boundary assembly](CRIM4_Q_SIX_LEFT_ODD_BOUNDARY_CLOSURE.md).
**Fixed accepted-source checkpoint:** `f03275461ca53370cce7fc7686566c8dbeb6a59d`.

For positive integers c put

$$L_c=(3,0,0,c).$$

Then

$$\boxed{G(L_c)=2\ (c\text{ odd}),\qquad G(L_c)=1\ (c\text{ even}).}\tag{1}$$

In particular the needed narrow reply is G(3,0,0,d)=2 for every
odd d>=3. The even values are part of this short parity induction;
no claim about a larger Q family is an input.

## 1. Exact fixed inputs

Use the composition rules in `CRIM4_COMPOSITION_GAME.md`, Sections 1–2.
Write **Four** for `CRIM4_Q_FOUR_LEFT_ONES_REDUCTION.md` and **Old**
for `CRIM4_Q_POSITIVE_AUXILIARY_LEMMAS.md`, both read at the fixed commit.

| Input | Exact source and allowed domain |
|---|---|
| G(2,0,0,c)=3 for odd c, 0 for even c | Four Part II, equation (0.1), every positive c |
| G(3,0,d)=3 | Four Part II, Section 4, equation (4.2), odd d>=3 |
| G(3,0,c)=0 | Fixed P/N DFA, every positive even c |
| G(3,0,0)=0 | Old Lemma 1: canonical word EEENNN has even length and protected ends |
| G(3,0,0,1)=2 | Old Theorem 4 at (initial spike, zero count, intervening ones)=(3,2,0) |

The last invocation satisfies 3>=3, 2>=1, 0>=0 and 3+2 odd.
It is an actual positive-parameter base; no L0 value is assumed.

For the listed even P input, EEENN ends in DFA state 5. Reading an
even positive E block preserves state 5 under each EE, and its final
N reaches accepting state 2. This is an exact all-parameter identity,
not a list of even samples.

## 2. Complete four-child mex

There are two positive decrements, three adjacent merges, and final
deletion. The three merges all give (3,0,c). Thus for c>=1 the complete
set of four distinct children is:

| Operation | Child |
|---|---|
| D1 | (2,0,0,c) |
| D4 | (3,0,0,c-1)=L_(c-1), when c>=2 |
| M12, M23 or M34 | (3,0,c) |
| Final deletion | (3,0,0) |

At c=1 the decrement child is the literal position (3,0,0,0), not
an assumed recurrence base; the actual L1 value is already supplied
by Old Theorem 4. At every c>=2 all four displayed children are
distinct: the decrement children have length four with different first
increments, while the two length-three children differ in their positive
last increment c. No additional endpoint collision occurs.

Induct on c, starting at L1=2.

For positive even c, the four values are

$$0,\quad 2,\quad 0,\quad 0,$$

using the preceding odd value. The complete mex is 1.

For odd c>=3, the four values are

$$3,\quad 1,\quad 3,\quad 0,$$

using the preceding even value. The complete mex is 2.

This proves (1). In particular c=2 uses only the already established
L1, and d=3 uses that even c=2 step. The proof assumes neither
G(2,1,1,0,d), the six-left parent equality, nor any D5/D6 exclusion.

## 3. Verification scope

This is a complete symbolic four-child proof. Only old accepted positive
theorems and exact P/N inputs are used. There is no SG evaluator, SG
recursion, game-tree search, numerical parameter sweep, old test or
certificate execution, or CI run. The old source proofs are reused,
not repeated. A separate independent review is required before promotion.
