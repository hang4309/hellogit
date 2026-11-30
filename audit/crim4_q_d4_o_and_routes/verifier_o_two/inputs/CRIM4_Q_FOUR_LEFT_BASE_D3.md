# Q module: the d=3 endpoint of the four-left-one base

**Status:** proved by complete symbolic mex arguments on the stated domains.
**Input checkpoint:** ab45922aec042178ac06f29c9feb0e1c6838ca04.

Write X_d(a,b)=(1^a,d,1^b). The preceding
[four-left-one base proof](CRIM4_Q_LAST_LEFT_MERGE_AND_BASE.md)
establishes G(X_d(4,2))=2 for every odd d>=5. Its three new
terminal-reply inputs already include odd d=3. This note supplies
the two additional endpoint replies, without redoing that proof.

We prove
$$
\boxed{G(X_3(4,2))=2,\qquad
G(X_d(4,2))=2\quad(d\ge3\text{ odd}).}
\tag{1}
$$
The second assertion combines the new d=3 endpoint with the old
d>=5 theorem. This does not change the stated range of that older
proof or assert a d=3 extension of its general Closure inputs.

## 1. The exact old endpoint input

The fixed position
$$
C_*=(1,1,1,1,2,0,1)
$$
has SG 2 by
[Closure Section 5](CRIM4_Q_FOUR_LEFT_ONES_BASE_CLOSURE.md#5-the-complete-mex-at-c_).
That is a proved fixed base. It is distinct from claiming the
general even-central F theorem for c=2 and arbitrary q.

## 2. Closing the two previously uncovered rows

The preceding base proof's Section 4 has the complete fourteen-row
option list for X_d(4,2). Substitute d=3. Its seven decrements,
six merges and final deletion still give fourteen different
children. Only rows 5 and 6 previously needed an even-central
parameter c=d-1>=4. They now have the following legal replies:

| Child of X_3(4,2) | Single reply to C_* |
|---|---|
| X_2(4,2)=(1,1,1,1,2,1,1) | Decrement the penultimate 1 to zero |
| (1,1,1,1,3,0,1) | Decrement the central 3 to 2 |

Since both replies reach a position of SG 2, both displayed
children avoid 2. No exact value for either child is needed.

Every other row of the old table is already covered at d=3:

| Rows of the old table | Existing input and endpoint domain |
|---|---|
| 1 and 14 | Old odd-spike odd-outer-total P theorem, valid for odd d>=3 |
| 2, 3 and 10 | The three terminal-reply theorems, each valid for odd d>=3 |
| 4 | The user's C reply theorem, valid for odd d>=3 |
| 7 | Old's specified OAE-prefix terminal-zero lift at d=3,n=1 |
| 8 | The first-left-merge SG-1 theorem, valid for odd d>=3 |
| 9 and 13 | The terminal-two reply (1,2,1,d,2)=2, valid for odd d>=3 |
| 11 | Interface exclusion X_4(3,2)!=2, within even c>=2 |
| 12 | Closure exclusion X_4(4,1)!=2, within even c>=4 |

In particular, the right interface at this endpoint still uses
c=d+1=4; it does not require lowering a general theorem's threshold.
Rows 1 and 14 supply zero; rows 7 and 8 supply one. All fourteen
children avoid two. The complete mex is therefore two, proving
the first assertion in (1), and hence the second.

## 3. Two direct exclusions now available

For every even c>=2, merging the fifth left 1 with c gives
$$
X_c(5,2)\longrightarrow X_{c+1}(4,2).
$$
The target has SG 2 by (1), since c+1 is odd and at least 3.
Consequently
$$
\boxed{G(X_c(5,2))\ne2\quad(c\ge2\text{ even}).}
\tag{2}
$$
This extends the earlier c>=4 exclusion only at c=2. It assigns
no exact value to these parents; the Q(5,2) consequence was already
known at c=4.

For every odd d>=3, decrementing the distinguished 2 gives
$$
(1^4,d,2,1)\longrightarrow X_d(4,2),
$$
so also
$$
\boxed{G(1^4,d,2,1)\ne2\quad(d\ge3\text{ odd}).}
\tag{3}
$$
This supplies the central-decrement exclusion in an attempted
proof of G(1^4,c,2,1)=2 for even c>=4. It does not prove that
even-c equality: its other children, including prefix moves,
still need their own justified classifications. In particular,
the old alternative reply to (1^4,d,2) remains unusable as an
SG-2 reply, because that position is an option of X_d(4,2)=2.

## 4. Scope and non-circularity

The dependency order is the fixed C_* theorem and the old d>=5
base/terminal-reply inputs, then the new d=3 mex, then (2) and (3).
No E or J lift, X_d(4,4) value, or general Q theorem is an input.
The new two-gap Z theorem is independent and is not needed here.

The Z/right-zero family proved separately retains odd d>=5; it
is not extended to d=3 by this endpoint argument. The whole u=4
strip, general even-even X5, general Q exclusion, exact Q=3 and
the original staircase conclusion remain unproved at this checkpoint.

No SG recursion, parameter sweep, old-certificate rerun, or
new automaton theorem is used.
