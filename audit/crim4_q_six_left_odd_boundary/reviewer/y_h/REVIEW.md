# Independent Reviewer: Y one-witness and H-star support

## Verdict and frozen inputs

**PASS for the two support proofs in their exact stated domains.** No
blocking mathematical finding or source-locator correction was identified.
This bundle proves the actual SG-1 Y target and H-star support values;
it does not prove the longer Z value, the M34 exclusion, or a parent value.

The new objects were hashed before reading:

| Object | SHA-256 | Bytes |
|---|---|---:|
| Y one-support | `50cfd950a6e7c9491c13efa510f5c162d7b537a5a72c55ce809645190f9161a1` | 12082 |
| H-star | `88c68a5e0067319803df11c7e869a901278e9b2f394170ffb35cc65a9ab6d99b` | 7702 |

Old inputs are fixed at `f03275461ca53370cce7fc7686566c8dbeb6a59d`.
Previously reviewed new inputs are L `7f23122e…`, odd U `9df81e1a…`,
and only Pi from the corrected K object `f55a00b1…`; their full hashes
are recorded in `source_manifest.json`. The K theorem itself is not a
premise here. Those old review programs were not imported, executed or
repeated. No author checker, sibling result or unfrozen later proof was read.

## Complete tables and finite degeneracies

The independent program checks ten new complete tables:

| Table | Raw operations | Distinct children | Exact duplicate group(s) |
|---|---:|---:|---|
| Fixed E=(2,2,1,0) | 7 | 6 | M34=drop |
| T0=(2,2,0,0,0) | 7 | 4 | M23=M34=M45=drop |
| A0=(2,3,0,0) | 6 | 4 | M23=M34=drop |
| T even >=2 | 8 | 6 | M23=M34=M45 |
| A even >=2 | 7 | 6 | M23=M34 |
| J even >=2 | 7 | 6 | M23=M34 |
| J odd >=3 | 7 | 6 | M23=M34 |
| Y odd >=3 | 9 | 8 | M34=M45 |
| H-star even >=2 | 9 | 6 | M12=M23; M34=M45=M56 |
| H-star odd >=3 | 9 | 6 | M12=M23; M34=M45=M56 |

All decrement, merge and final-deletion operations are covered, and exact
affine collision equations exclude additional parameter-dependent
coincidences. The c=0 tables are separate because drop collides with
zero-adjacent merges there. Leading-zero trimming is explicit; in H-star
D1, exactly two leading zeros are removed.

## Y proof: bases, inductions, and actual one-witness

The lower bound for N=(1,2,1,0) follows from its three literal children
of values 0,1,2. The proof does not claim an exact N value. The complete
fixed E table then has zero, old `(2,2,1)=1`, and N>=3, so its mex is 2.
The four other children are protected-even words of length 8.

The T0/A0 tables have exact option values {0,2}. Their exceptional
children are conjugate respectively to old `(4,0,1)` and `(3,0,0,1)`.
These are F_(4,1)(0) and F_(3,2)(0) in Old Theorem 4: initial spike>=3,
zero count>=1, q=0 and spike+zero count odd. Both conjugations were
checked independently in boundary-word and partition encodings.
No L0 or Pi0 value is used for either new zero-parameter base.

For positive even c, T and A each have four distinct P children and
two children with actual SG-1 replies. The replies use positive even
L_c/Pi_c or the smaller even self-family. Both inductions start from
their actual c=0 bases and decrease c by two. At c=2 the second
last-coordinate decrement is legal and reaches the exact proved base.
No positive odd T or A value is assigned.

J0=(4,1,0,0) has an odd word of length 9 beginning EEE and ending NNN,
so Old Corollary 1.1 applies exactly. The even J proof has five P
children and a central child replying to smaller even J. It does not
assume an exact odd-J value. The odd J table then has zero, the completed
even J_(d-1)=1, and four other children with actual SG-2 replies to
L_d or Pi_d. At d=3 the even call is J2 and the other new calls are
L3/Pi3, all included.

Y_d=(2,2,1,0,d) has three distinct P children, three exact SG-2 children
(U_d, J_d and fixed E), and two children with actual SG-1 replies to
T_(d-1) and A_(d-1). Thus zero is present and every child avoids 1,
proving G(Y_d)=1 for odd d>=3. At d=3 the support calls are exactly
T2,A2,J3,U3. The literal edge

`(1,1,2,1,0,d) --M12--> (2,2,1,0,d)=Y_d`

is the claimed actual one-witness. This review makes no assertion about
the other children of that longer target.

## H-star proof and source endpoint checks

The actual H-star0=(1,0,2,0,0,0) base is explicitly accepted in Closure
§4A.1 as conjugate to `(4,0,2)=1`. The same source gives the fixed
`(1,0,1,0,0)=2`, conjugate to `(3,2)`, and `(1,0,2,0)=2`.
These were read in the fixed source text and their nontrivial
conjugations checked independently. The even-2 rectangle input is
also explicitly covered by Four III.2.

The even H-star table has four distinct P children and two children
with actual SG-1 replies: an initial merge to positive even L_c, and
a second last-coordinate decrement to H-star_(c-2). The c=2 step
reaches its separate H-star0 base. No L0 or later odd-H equality is used.

For odd d>=3 the complete table has exact values 3,1,0 in three rows.
The value 3 is old `(2,0,0,d)=3`, valid on every positive odd parameter.
Each of the other three distinct children has its stated single SG-2
reply, either a final deletion to a fixed short target or an initial
merge to L_d. Thus zero and one occur and two is absent, proving
G(H-star_d)=2. At d=3 only the already proved H-star2 and L3 are needed.

The H-star prefix-state table was checked literally: each indicated
constant prefix ends in state 5; EE fixes 5; the final N gives accepting
state 2. The constant drop also ends in state 2. No rejected state is
assigned a positive nimber.

## Dependencies, execution, and scope

The positive theorem graph is acyclic. Fixed sources and independently
reviewed L/Pi/odd U precede the new E and T/A/J proofs; completed even J
precedes odd J; those results precede Y. Separately, fixed sources and L
precede even H-star and then odd H-star. Each self-induction decreases an
even parameter by two from its proved actual zero base. There is no call
to the longer Z target, M34 exclusion or parent equality.

`check_support.py` was actually executed once from `/tmp` using explicit
input and output paths and exited 0. `execution.txt` records its command,
timestamps, stdout and empty stderr. The program uses this reviewer's own
generic symbolic primitives, copied as source text; it does not invoke any
prior mathematical checker. All ten complete tables and the exact
finite-state, affine, reply and domain checks are in `result.json`.
The 197 assertion count is diagnostic bookkeeping, not proof strength.

Parameters are represented by their least allowed values plus 2h for all
integers h>=0. The exact EE state orbit after each prefix/base exponent
is closed, rather than sampled. Fixed-source DFA Python is parsed only
for literal transitions and acceptance data. Old positive theorem proofs
are reused, not re-proved. No SG evaluator, recursion, exploratory game
tree, parameter sweep, old test/certificate or CI execution occurred.

The resulting supported statements are Y_odd=1, H-star_even=1 and
H-star_odd=2 in the stated domains, together with their named supports.
They do not yet prove Z=2, M34's no-two condition, X5(6,0)=2, general Q
or the staircase conclusion. Later Z and parent-assembly objects require
separate review. This is model role-separated review, not human peer
review or formal proof-assistant certification.
