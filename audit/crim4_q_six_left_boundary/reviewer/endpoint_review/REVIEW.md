# Independent review: the d=1 endpoint and terminal-reply failures

## Verdict

**APPROVE the frozen endpoint proof and its stated consequences. P0: none.
P1: none.** The exact new value is

\[
G(1,2,1,1,0)=G(2,1,1,0,1)=2.
\]

The proof also establishes the stated W lower bound and the three P_a
lower bounds. Its complete H mex is valid, including all uses of old
theorems at parameter 1. The seven terminal-drop shortcuts are correctly
rejected without excluding 2 from their parents.

**P2, acknowledged scope:** X4(6,0), X5(6,0), their missing SG-1 witness,
the five central-route no-one conditions, and the seven parent no-two
conditions remain unresolved by this endpoint artifact. This is a narrow
new endpoint, not a new exact value for either selected six-left-one parent.

## 1. Input and execution binding

Reviewed original:
`/workspace/scratch/261f044369bd/six_endpoint_author.md`.

The supplied SHA-256 was recomputed and matched **before content read**:
`977a55fd8d2c1ec51c900c4cb1869ae50a852a6875b4bebada3e42910a0826a3`.
The fixed source checkpoint is
`223f5a5a4ff4dbba708f4b3ad8f09a4ca261e899`.

The independent `check_endpoint.py` was written and actually executed.
It passed **128 explicit structural/domain assertions**, with exit code
**0**. `execution.txt` preserves stdout and the exit code;
`observations.json` records the exact edges, conjugations, source digests,
DFA states, and complete H child table. `frozen_endpoint_note.md` preserves
the author's exact input bytes.

The checker first verified the existing boundary and central manifests;
all previously frozen files remain byte-identical. It did not run either
earlier checker again. No author checker or result was read. No old test,
SG recurrence/evaluator, game-tree search, parameter grid, certificate, or
CI was executed. The only complete child set generated is H's immediate
set; every later edge is specifically named by the proof. The DFA supplies
only P/N information. Positive values come from exact old theorem imports
or from the new complete H mex, whose reasoning is checked below.

## 2. Exact old domains, especially parameter 1

All source bytes were read at the fixed Git commit and matched the source
hashes in the draft. The DFA transition literal was additionally bound to
its unchanged fixed source digest. No positive value was inferred from a
rejecting automaton state.

| Needed input | Exact fixed source/domain | Review finding |
|---|---|---|
| G(S5)=1 | Four II.1, equation (1.1). | An explicit symbolic base, not an old SG table. |
| G(2,1,1,1)>=3 and G(1,2,1,1)>=3 | Four II.1's displayed 0/1/2 witness rows for S5's internal children. | These are exactly the two positions needed. |
| G(1,1,0,1,0)=1 | Four III.2, N_c=(1,1,0,c,0), equation (2.4), positive odd c. | c=1 is included; the recurrence starts at the displayed N_0 and the preceding width-one base is supplied in III.1. |
| G(2,0,1,0)=2 | Four III.2, D^0_c=(2,0,c,0), equation (2.2), positive odd c. | c=1 is explicitly included; its even predecessor is the stated rectangle. |
| G(3,1,1,0)=1 | Four III.4, equation (4.1), odd d. | The later rectangle argument includes d=1: its preceding odd-parameter base is explicitly (3,1,1). The earlier d>=3 restriction for L_d/W_d/T_d is not the domain of this separate formula. |
| G(1,3,1,0)=3 | Four III.3's V_c formula, positive odd c. | The recurrence starts from its explicit V_0, so c=1 is in range. |
| G(1,2,2,0)=3 | Four III.3, equation (3.3), even c>=2. | c=2 is the stated first even input. |
| G(4,0,1)=2 | Old Theorem 4: F_(d,k)(q), d>=3, k>=1, q>=0, d+k odd. | (d,k,q)=(4,1,0) satisfies every hypothesis. |
| G(1,1,2,0,1)=2 | Closure Section 3.1. | Exact fixed position, not an extension of a c>=4 formula. |
| Existing G(1,2,1,d,0)=2 | Four III.5, odd d>=3. | The proof expressly assumes neither H_0 nor H_1, so the new endpoint does not create a circular dependency. |

Protected EE/NN positions of even canonical length are P by Old Lemma 1.
The two later X3 zero targets have d=3 and odd outer total 3, within Q
Section 4. The positive Interface c=2 and Four II c=2 values used for
P3/P4 are old fixed inputs already checked in the boundary review.

## 3. The W lower bound is sound

For W=(1,2,0,1,0), the three named legal moves reach:

| Move | Target | Exact value |
|---|---|---:|
| Merge first 1 and 2 | (3,0,1,0) | 0: canonical length 8, initial EE and final NN. |
| Decrement 2 | (1,1,0,1,0) | 1: Four III.2, N_1. |
| Decrement initial 1 and trim | (2,0,1,0) | 2: Four III.2, D^0_1. |

Thus W has options of values 0,1,2 and G(W)>=3. Nothing requires an exact
value or full option-value list for W, and none is assigned.

## 4. H has a complete eight-child mex

H=(1,2,1,1,0) has four positive coordinates, four adjacent pairs, and
one final-deletion operation: nine increment operations. The final zero
is not a legal decrement coordinate. M45 and final deletion coincide;
the other seven child positions are distinct. Independently, its ten
literal boundary-letter deletions give the same eight distinct positions.
The extra literal duplication comes from the two E letters within its
2-increment. The draft's nine/eight count is therefore correct.

| Operation | Distinct child | Exact justification excluding SG 2 |
|---|---|---|
| D1 | (2,1,1,0) | SG 0 by protected ends, length 8. |
| D2 | (1,1,1,1,0) | Conjugate to fixed (2,1,1,1), at least 3. |
| D3 | (1,2,0,1,0) | W, at least 3 by the checked three witnesses. |
| D4 | (1,2,1,0,0) | Conjugate to (3,1,0,1), which merges to fixed (4,0,1)=2; hence this child is not 2. |
| M12 | (3,1,1,0) | Exactly 1 by Four III.4 at d=1. |
| M23 | (1,3,1,0) | Exactly 3 by Four III.3 at c=1. |
| M34 | (1,2,2,0) | Exactly 3 by Four III.3 at c=2. |
| M45 / delete | (1,2,1,1) | At least 3 by the fixed Four II.1 row. |

Every distinct child is covered. The first row supplies 0, the fifth
supplies 1, and every row excludes 2. Therefore the mex is exactly 2.
In particular the D4/H_0 row does not require an exact value for H_0;
the displayed legal reply in its conjugate is enough.

Both independent conjugation encodings, boundary reversal with E/N swap
and Young-diagram transposition, give

\[
(1,2,1,1,0)'=(2,1,1,0,1).
\]

This supplies the second exact value. Combining only this new d=1 case
with the old odd-d>=3 theorem yields G(1,2,1,d,0)=2 for positive odd d.
There is no new claim about even d or any larger parameter family.

## 5. The P0/P1/P2 bounds and all seven failed terminal drops

Each P_a=(1^a,2,1^(4-a)), a=0,1,2, has the stated three legal witnesses:

| Position | Value 0 | Value 1 | Value 2 |
|---|---|---|---|
| P0=(2,1,1,1,1) | Merge first pair -> X3(0,3). | Decrement 2 -> S5. | Decrement penultimate 1 -> H'. |
| P1=(1,2,1,1,1) | Merge first pair -> X3(0,3). | Decrement 2 -> S5. | Decrement last 1 -> H. |
| P2=(1,1,2,1,1) | Merge central 2 with following 1 -> X3(2,1). | Decrement 2 -> S5. | Decrement penultimate 1 -> fixed (1,1,2,0,1). |

The zero targets satisfy d=3 and a+b=3 odd; S5 is the fixed exact-one
theorem. The first two two-witnesses use H/H' only after its mex has
closed, while P2 uses the old Closure theorem. Thus all three bounds
G(P_a)>=3 are justified without assigning their exact positive values.

For P=X5(6,0), the terminal-drop map is:

| Remaining child | Final-deletion target | Established value information |
|---|---|---|
| D4 | (1,1,1,0,1,1), conjugate to P2 | At least 3. |
| D5 | (1,1,1,1,0,1), conjugate to P1 | At least 3. |
| D6 | (1,1,1,1,1,0), conjugate to P0 | At least 3. |
| M12 | P0 | At least 3. |
| M23 | P1 | At least 3. |
| M34 | P2 | At least 3. |
| D7 | S6 | Exactly 0. |

Every displayed edge and conjugation was independently checked. None of
these seven final-deletion targets is SG 2, so none is an SG-2 reply
certificate. This statement rejects that particular reply strategy. An
option of value at least 3 or 0 does not itself exclude 2 from its parent.
Accordingly the seven no-two obligations remain exactly the same, and
no SG-1 witness for X5(6,0) has been supplied.

## 6. Scope and freeze

The verified dependency order is fixed old theorems, W>=3, complete H
mex, H', P0/P1/P2 bounds, and terminal-target consequences. There is no
premise about the unknown X4(6,0), X5(6,0), or an even-total X3 value.
The two odd-total X3 uses do not start a general X3/T classification.

This review approves exactly this frozen author artifact. Other submitted
reductions have separate reviews. A later combined disposition or
publication-binding check must not silently change the source authority,
original draft bytes, or these scope limits.

`SHA256SUMS.txt` binds this report, checker, exact target copy, actual
execution output, and full observations. The repository remained clean
at the fixed HEAD; the initial boundary and central artifacts were not
modified.
