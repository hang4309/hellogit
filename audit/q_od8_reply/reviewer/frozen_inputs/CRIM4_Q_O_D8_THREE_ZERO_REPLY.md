# Q: a three-zero reply for two children of the O-D8 merge candidate

**Author manuscript; independent review and fresh verification are separate.**
Fixed accepted repository input: `e223fab2ac62853f5fba48fcc040e4f5ea14294a`.

For every odd integer d>=3, put

$$V_d=(3,0,0,0,d,0,1).$$

We prove

$$\boxed{G(V_d)=2\quad(d\ge3\text{ odd}).}\tag{1}$$

The actual boundary needed in this proof is

$$\boxed{G(R_2)=2,\qquad R_2=(2,0,0,0,2,0,1).}\tag{2}$$

The boundary is proved below from fixed, complete option lists and exact
accepted inputs. It is not inferred from a theorem restricted to even
parameters at least four. The parameterized V proof uses no induction.

## 1. Exact inputs and acyclic dependency order

The game rules are `CRIM4_COMPOSITION_GAME.md`, Sections 1-2:
decrement any positive coordinate and trim only resulting leading zeros;
merge adjacent coordinates by addition; or drop the final coordinate.
Internal and final zeros remain. All indices in this note are local to
the displayed source tuple.

Abbreviate the following accepted sources at the fixed input:

- **Four:** `CRIM4_Q_FOUR_LEFT_ONES_REDUCTION.md`.
- **Closure:** `CRIM4_Q_FOUR_LEFT_ONES_BASE_CLOSURE.md`.
- **Positive:** `CRIM4_Q_POSITIVE_AUXILIARY_LEMMAS.md`.
- **Cgap:** `CRIM4_Q_D4_CGAP_OBSTRUCTION.md`.
- **Terminal:** `CRIM4_Q_O_D6_TERMINAL_REPLY_OBSTRUCTION.md`.

These are the exact positive contracts used.

| Contract | Exact old theorem and its use |
|---|---|
| Rectangle helper | Four Part I Section 4.2 explicitly proves G(2,c,0)=2 for every even c>=2. Used only at c=4. |
| Zero-gap helper | Four Part III Section 2 proves G(1,0,c,0)=2 for positive even c. Used only at c=4. |
| Terminal-zero helper | Four Part I Section 4.1 explicitly proves G(3,0,c,0)=1 for every even c>=2. Used only at c=4. |
| Actual gap base | Closure Section 3.5, (3.1): G(1,0,0,0,2,0)=2. |
| Actual D-prefix base | Closure Section 3.2: G(2,0,2,0,1)=2. |
| Kold | Cgap Section 4, (7): G(2,0,0,0,d,0)=2 for odd d>=3. |
| Wold | Four Part I Section 4.3: G(3,0,d,0,1)=2 for odd d>=3. |
| Bold | Terminal Section 4, (4): G(3,0,0,0,d,1)=1 for odd d>=3. |
| Protected terminal one | Positive Corollary 1.1: a canonical word of odd length beginning EEE and ending NNN has value one. |

One new companion is also required: **R-even companion**, frozen file
`CRIM4_Q_O_D8_EVEN_LEFT_REPLY.md`, SHA-256

`a9c49488915c42e3d66319e1fc3bff1be0420aa71d73347bc853daf48eb0cbb4`.

Its bytes were hash-checked before its mathematical text was read. Its
Section 4, (1), supplies exactly

$$G(R_c)=2,\qquad R_c=(2,0,0,0,c,0,1),
\quad c\ge4\text{ even}.\tag{C}$$

This companion is used only at c=d-1>=4 when d>=5. The endpoint d=3
uses the independently proved R2 of (2). Acceptance of (1) requires
independent acceptance of that companion as well. The dependency order
is old contracts, then separately R2 and the R-even companion, then V.
Neither this proof nor the companion may assume E=2, O-D8 avoids two,
or any parent equality.

The P/N input is the accepted literal 17-state DFA in
`crim4_family_automaton_check.py`, start state 0, columns E,N, accepting
states {0,1,2,4,10,14,16}. Only the literal assignments are read by AST;
the old program is not executed. A rejecting state never supplies an
exact positive nimber.

## 2. Three actual conjugates supply fixed boundary inputs

Conjugation preserves the game and G. Its operation on a canonical
boundary word is reversal followed by exchanging E and N. These are
three complete fixed identities, not a parameterized symmetry guess.

| Name | Actual source | Source word | Actual conjugate | Conjugate word | Value and exact contract |
|---|---|---|---|---|---|
| K1 | (2,0,0,0,1,0) | `EENNNNENN` | (2,4,0) | `EENEEEENN` | 2, Four I.4.2 at c=4 |
| A2 | (2,0,0,0,2) | `EENNNNEEN` | (1,0,4,0) | `ENNEEEENN` | 2, Four III.2 at c=4 |
| S2 | (2,0,0,0,2,0,0) | `EENNNNEENNN` | (3,0,4,0) | `EEENNEEEENN` | 1, Four I.4.1 at c=4 |

Every word on the right is literally the reverse-and-exchange of the
word on the left. In each old contract, 4 lies in its stated positive
even range. No c=2 extension of any parameterized R theorem is used.

## 3. Complete fixed proof that R2 equals two

R2=(2,0,0,0,2,0,1) has three positive coordinates, six adjacent pairs
and drop: ten raw operations and six distinct children.

| Operation(s) | Complete child | Why its value is not two |
|---|---|---|
| D1 | (1,0,0,0,2,0,1) | Drop reaches (1,0,0,0,2,0)=2, Closure 3.5 (3.1) |
| D5 | (2,0,0,0,1,0,1) | Drop reaches K1=2 by Section 2 |
| D7 | S2=(2,0,0,0,2,0,0) | Exactly 1 by Section 2 |
| M12,M23,M34,M45 | (2,0,0,2,0,1) | M12 reaches (2,0,2,0,1)=2, Closure 3.2 |
| M56,M67 | (2,0,0,0,2,1) | Drop reaches A2=2 by Section 2 |
| drop | (2,0,0,0,2,0) | P, value 0 |

The moves in the third column start in that row's displayed child.
Thus each is one legal reply from an option of R2; no two-move chain
is substituted for a direct option of R2. A position with an option of
value two cannot itself have value two, by the definition of mex.

The last row supplies zero and D7 supplies one. Every row avoids two,
so the complete mex is two, proving (2). This is one fixed six-row
mex with old inputs, not a computed recursive game tree.

These are all six literal child-word calculations. Fixed words are
counted separately from variable EE identities.

| Operation(s) | Actual canonical word | Final DFA state |
|---|---|---:|
| D1 | `ENNNNEENNEN` | 5 |
| D5 | `EENNNNENNEN` | 5 |
| D7 | `EENNNNEENNN` | 5 |
| M12,M23,M34,M45 | `EENNNEENNEN` | 5 |
| M56,M67 | `EENNNNEENEN` | 5 |
| drop | `EENNNNEENN` | 2 |

The first five rejecting states are only a P/N record. Their positive
values or exclusions come from the preceding mathematical table.

## 4. Complete V proof on every odd d>=3

V has three positive coordinates, six adjacent pairs and drop:
ten raw operations and six distinct children.

| Operation(s) | Complete child | Why its value is not two |
|---|---|---|
| D1 | (2,0,0,0,d,0,1) | Drop reaches (2,0,0,0,d,0)=2 by Kold |
| D5 | (3,0,0,0,d-1,0,1) | D1 reaches R_(d-1)=2: R2 by (2) at d=3; companion (C) at d>=5 |
| D7 | (3,0,0,0,d,0,0) | Exactly 1 by the protected-terminal contract below |
| M12,M23,M34,M45 | (3,0,0,d,0,1) | M23 reaches (3,0,d,0,1)=2 by Wold |
| M56,M67 | (3,0,0,0,d,1) | Exactly 1 by Bold |
| drop | (3,0,0,0,d,0) | P, value 0 |

For D7, the actual canonical word is

$$\mathrm{EEE}\mathrm{NNNN}\mathrm E^d\mathrm{NNN}.$$

Its length is d+10, which is odd, it starts EEE, and it ends NNN.
Positive Corollary 1.1 therefore gives its exact value one. All three
hypotheses apply to every odd d>=3. No arbitrary OAE-prefix
preservation of positive nimbers is asserted.

Every positive contract is used in range. Kold, Wold and Bold use
the unchanged odd d>=3. In the central row, d-1 is even and at least
two. It equals two exactly at d=3; for d>=5 it is at least four.
Its D1 is legal because the first coordinate is 3, and it changes
only that coordinate. Thus its reply is literally R_(d-1), with all
three internal zeros and the final zero followed by one retained.

There is an actual zero option and two actual value-one options, and
every option avoids two. The complete mex gives (1). This argument
does not invoke V at a smaller parameter and has no parity induction.

## 5. Whole-domain word identities and collision checks

For each V child write its canonical word as u E^(d+b) v. The table
gives q=delta(0,u), the actual minimum exponent 3+b,
r=delta(q,E^(3+b)), delta(r,EE)=r, and delta(r,v). An arbitrary odd
d>=3 is 3+2n, n>=0, so these finite transition identities establish
the exact final states on the entire stated domain.

| Operation(s) | u | q | 3+b | r=delta(r,EE) | v | Final state |
|---|---|---:|---:|---:|---|---:|
| D1 | `EENNNN` | 2 | 3 | 4 | `NNEN` | 5 |
| D5 | `EEENNNN` | 5 | 2 | 5 | `NNEN` | 5 |
| D7 | `EEENNNN` | 5 | 3 | 8 | `NNN` | 5 |
| M12,M23,M34,M45 | `EEENNN` | 2 | 3 | 4 | `NNEN` | 5 |
| M56,M67 | `EEENNNN` | 5 | 3 | 8 | `NEN` | 5 |
| drop | `EEENNNN` | 5 | 3 | 8 | `NN` | 2 |

For completeness, both full tables enumerate every decrement of a
positive coordinate, every adjacent merge, and drop. The grouped
operations are precisely the equal full tuples shown. For each pair of
different V rows, first compare lengths, then solve every affine
coordinate equality simultaneously. No solution is an odd integer
d>=3. The only consistent parameter equality between distinct
same-length rows is d=0, outside the domain. In particular there is
no additional collision at d=3. R2's six fixed tuples are directly
pairwise different. There are 15 variable pair comparisons and 15
fixed pair comparisons, counted separately.

## 6. Exact use and scope

For the O-D8 M12 candidate

$$E_d=(2,1,0,0,1,d,0,1),\qquad d\ge3\text{ odd},$$

two of its options have the actual replies

$$
(2,1,0,0,0,d,0,1)\xrightarrow{M12}V_d,
\qquad
(3,0,0,1,d,0,1)\xrightarrow{D4}V_d.
$$

They are respectively E's D5 and M12 children. Equation (1) excludes
two for each of those children. This note asserts no exact value for
either child and no exact value for E, O-D8, O, the original parent,
general Q, or the staircase conjecture. Those require their separate
complete obligations.

## 7. Author evidence and fixed source bindings

The author script `bookkeep_v.py`, together with the frozen local
`affine_tools.py`, checks two manually specified complete tables:
20 raw operations and 12 distinct rows summed within tables. It
compares 15 fixed row pairs and 15 affine row pairs; checks six
literal fixed child words and six variable child seed/EE/suffix
profiles; checks three actual fixed conjugacies and nine literal
reply or application edges; and records the exact endpoint split.
The six variable profiles all use their actual minimum exponent,
including the central exponent two. The original DFA script is only
read as inert literal data, never imported or executed.

The execution record preserves a pre-execution snapshot of each author
script, actual UTC start and end, argv, exit code, and raw stdout and
stderr. The observation JSON retains the complete tuple, collision,
word, conjugacy and edge records. None of these author observations
is an independent acceptance or a machine proof of a positive value.
No SG evaluator, recursive game tree, numerical parameter sweep,
old mathematical checker, or CI is executed.

| Fixed accepted repository path | SHA-256 |
|---|---|
| `research/CRIM4_COMPOSITION_GAME.md` | `4c2eca80442b11a3bc44334c7830ba93dbdb5440015d6912247baeb42dc7cb67` |
| `research/crim4_family_automaton_check.py` | `74c0a8d24c7156c167249ec96c67c6e64993e58092fefcc12da68ff5c77c3a66` |
| `research/CRIM4_Q_FOUR_LEFT_ONES_REDUCTION.md` | `2dd99ae0beafe8a20137d4c6b13b06c5d4682727b98e8d108a8541b7c18b8a9e` |
| `research/CRIM4_Q_FOUR_LEFT_ONES_BASE_CLOSURE.md` | `ba5afa2100691d0b2dfd81afb7ab5f86425759957eac5b03fceb0bb3872d06e9` |
| `research/CRIM4_Q_POSITIVE_AUXILIARY_LEMMAS.md` | `9e0a8aa504a3b20c3f900f8f4f246e5d5aec85c7ed8afc242ec65d561c19a415` |
| `research/CRIM4_Q_D4_CGAP_OBSTRUCTION.md` | `b3edd323d86948e6348c0514bfbca93602bf8f3079595b08ceb1e8dbd8af1fb1` |
| `research/CRIM4_Q_O_D6_TERMINAL_REPLY_OBSTRUCTION.md` | `55cdfee12fd9c613c4de6ef8cd02208289e789c380aac28c4bbba9ee753e4b9c` |
