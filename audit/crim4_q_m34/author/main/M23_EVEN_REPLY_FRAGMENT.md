# Main-author contribution: the even reply for A's M23 child

Fixed accepted input: `9b1535a18da79a7b65d1c0bd6d3033e035957f87`.
This is author mathematics, not independent review.

For even integers c>=0 put

\[
J_c=(1,3,1,c,1),\qquad H_c=(4,1,c,0).
\]

We prove G(J_c)=1 for every even c>=0. In consequence, for every
odd d>=3 the literal child (1,3,1,d,1) has the legal D4 reply to
J_(d-1), and hence cannot have value one. This is precisely the
M23 obligation in A_d=(1,2,1,1,d,1).

## 1. The all-P H support includes the required c=2 endpoint

For every even c>=2, H_c has three positive-coordinate decrements,
three adjacent merges, and final deletion. The seven operations
have exactly the following six distinct children:

| Operation(s) | Exact child | Final DFA state |
|---|---|---:|
| D1 | (3,1,c,0) | 2 |
| D2 | (4,0,c,0) | 2 |
| D3 | (4,1,c-1,0) | 2 |
| M12 | (5,c,0) | 2 |
| M23 | (4,c+1,0) | 2 |
| M34, drop | (4,1,c) | 2 |

The coordinate 4 is zero, so D4 is not a legal operation. The
last two operations both remove that final zero. The three
four-coordinate children are separated by their first coordinate,
their second coordinate, or the position of their zero. The three
three-coordinate children are separated by first coordinate 5,
second coordinate c+1>=3, or second coordinate 1. Thus no further
collision occurs, including at c=2.

The table's P classifications are exact finite transition
identities, given below. Alternatively, every deletion other than
one of the last two N letters preserves initial EE, terminal NN
and even length; the two exceptional deletions coincide at
(4,1,c), which is P. Thus the complete option-value set is {0},
and G(H_c)=1 for all even c>=2. This is an independent proof at
c=2; it does not extend the older five-left interface's c>=4
statement by assumption.

At c=0, the tuple H_0=(4,1,0,0) has canonical word length 9,
begins with EEEE and ends with NNN. Accepted Old Corollary 1.1
therefore gives G(H_0)=1 directly.

## 2. The actual J0 base

At c=0 the internal zero remains: J_0=(1,3,1,0,1). Its four
decrements, four merges and final deletion give nine operations
and exactly eight distinct children:

| Operation(s) | Exact child | Final DFA state | Exclusion of value one |
|---|---|---:|---|
| D1 | (3,1,0,1) | 5 | drop reaches (3,1,0)=Y_3(1)=1 by Old Lemma 2 |
| D2 | (1,2,1,0,1) | 14 | P |
| D3 | (1,3,0,0,1) | 14 | P |
| D5 | (1,3,1,0,0) | 9 | M12 reaches H_0=(4,1,0,0)=1 |
| M12 | (4,1,0,1) | 8 | Exactly 2 by Old Theorem 4, F_(4,1)(1), since 4+1 is odd |
| M23 | (1,4,0,1) | 14 | P |
| M34, M45 | (1,3,1,1) | 14 | P |
| drop | (1,3,1,0) | 12 | Exactly 3 by Four Part III.3's V formula at odd parameter 1 |

The only collision is the pair of merges on the two sides of
the actual zero. The remaining literal tuples differ. Every
non-P child avoids value one for the stated reason, and P
children supply zero. The complete mex gives G(J_0)=1.

These base calls use the exact domains of the accepted sources:
Y_3(1) has odd first parameter 3 and odd tail length 1;
F_(4,1)(1) has first parameter 4>=3, one zero and one intervening
one; the V formula explicitly covers every positive odd
parameter, including 1. No c>=4 theorem is called at this base.

## 3. Complete even induction for J

For every even c>=2, all five coordinates of J_c are positive.
Its five decrements, four merges and final deletion give ten
distinct children:

| Operation | Exact child | Final DFA state | Exclusion of value one |
|---|---|---:|---|
| D1 | (3,1,c,1) | 5 | drop reaches old (3,1,c)=1, Four Part III.4, even c>=2 |
| D2 | (1,2,1,c,1) | 14 | P |
| D3 | (1,3,0,c,1) | 14 | P |
| D4 | (1,3,1,c-1,1) | 9 | D4 reaches J_(c-2)=1 by the preceding even induction case |
| D5 | (1,3,1,c,0) | 9 | M12 reaches H_c=1, Section 1 |
| M12 | (4,1,c,1) | 8 | D4, decrement its final 1, reaches H_c=1 |
| M23 | (1,4,c,1) | 14 | P |
| M34 | (1,3,c+1,1) | 14 | P |
| M45 | (1,3,1,c+1) | 14 | P |
| drop | (1,3,1,c) | 12 | D1 and leading-zero trim reach old (3,1,c)=1 |

Among the five-coordinate children, different changed coordinates
separate the four rows D2-D5. Among the six four-coordinate
children, the initial coordinates 3 or 4, second coordinate 4,
or second coordinate 3 separate all except the last three.
For those last three, M34=M45 would require c+1=1 and hence c=0;
M34=drop would require both c=0 and c=1; M45=drop would require
c+1=c. None is possible on even c>=2. No decrement child can
collide with a merge/deletion child because of the tuple length.

In the central reply, c-1>=1, so its D4 decrement is legal.
At c=2 it reaches the actual tuple J_0 with a retained internal
zero, whose value was proved in Section 2. At every subsequent
step it reaches the strictly earlier even case. All other
positive calls have parameters c>=2. Thus induction from c=0
in steps of two is well founded. Each step's complete option
set contains zero and excludes one, so G(J_c)=1 for every even
c>=0.

## 4. Exact DFA identities

For c=2+2k and each variable child, write its canonical word as
u E^(c+b) v. In the following tables q=delta(0,u),
r=delta(q,E^(2+b)), delta(r,EE)=r, and s=delta(r,v).
Each child's u is determined by its displayed tuple. These
identities prove its state for every integer k>=0.

| Family/child | q | 2+b | r | delta(r,EE) | v | s |
|---|---:|---:|---:|---:|---|---:|
| H D1 | 2 | 2 | 2 | 2 | NN | 2 |
| H D2 | 2 | 2 | 2 | 2 | NN | 2 |
| H D3 | 5 | 1 | 8 | 8 | NN | 2 |
| H M12 | 8 | 2 | 8 | 8 | NN | 2 |
| H M23 | 5 | 3 | 8 | 8 | NN | 2 |
| H M34=drop | 5 | 2 | 5 | 5 | N | 2 |
| J D1 | 2 | 2 | 2 | 2 | NEN | 5 |
| J D2 | 12 | 2 | 12 | 12 | NEN | 14 |
| J D3 | 12 | 2 | 12 | 12 | NEN | 14 |
| J D4 | 9 | 1 | 11 | 11 | NEN | 9 |
| J D5 | 9 | 2 | 9 | 9 | NN | 9 |
| J M12 | 5 | 2 | 5 | 5 | NEN | 8 |
| J M23 | 12 | 2 | 12 | 12 | NEN | 14 |
| J M34 | 14 | 3 | 16 | 16 | NEN | 14 |
| J M45 | 9 | 3 | 11 | 11 | N | 14 |
| J drop | 9 | 2 | 9 | 9 | N | 12 |

The fixed J0 children have literal canonical words:

| Child operation(s) | Word | Final state |
|---|---|---:|
| D1 | EEENENNEN | 5 |
| D2 | ENEENENNEN | 14 |
| D3 | ENEEENNNEN | 14 |
| D5 | ENEEENENNN | 9 |
| M12 | EEEENENNEN | 8 |
| M23 | ENEEEENNEN | 14 |
| M34=M45 | ENEEENENEN | 14 |
| drop | ENEEENENN | 12 |

The accepting set is the fixed {0,1,2,4,10,14,16}. It is used
only for zero/nonzero status. Positive values in the proofs come
from the exact accepted source contracts, the newly proved H
support, or the strict even induction, not from rejecting states.
