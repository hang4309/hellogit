# Q module: the four-left-one reply lemma reduces to one explicit position

**Parent checkpoint:** PR #5 at
[23ad8b3](https://github.com/hang4309/open-math-research/commit/23ad8b37166d35e1f6aba6aaddc140eaa398dce0).

**Current status:** the proposed equality
$$
G(1^4,4,1^q,0,1)=2\qquad(q\ge0\text{ even})
$$
remains **unproved**. This note proves that it is equivalent to the
single explicit exclusion
$$
\boxed{G(1,1,1,1,3,0,1)\ne2.}
$$
If this exclusion holds, the F equality follows for every q>=0,
including odd q. The exclusion itself is not claimed here.

The proved new ingredients are:

1. The complete paired-prefix reply closure for S4, with exact
   restricted F values after the three required smaller prefixes.
2. The unbounded row formula
   $G(1^4,c)=1$ for positive odd c and $=2$ for positive even c.
3. The unbounded exact value $G(1,2,1,d,0)=2$ for odd d>=3,
   which disproves the proposed helper $G(1^4,d,0)=2$.
4. The exact equivalence above, with every other mex condition and
   the whole q-induction closed.

Throughout, G is normal-play SG, $X_d(a,b)=(1^a,d,1^b)$, and
meld is boundary-word concatenation. The legal increment moves are
positive decrement with leading-zero trimming, adjacent merge,
and final-increment deletion. All reasoning is symbolic; no recursive
SG enumeration or finite parameter sweep is used.

**Fixed positive-value inputs.** “Old” denotes
[CRIM4_Q_POSITIVE_AUXILIARY_LEMMAS.md at the parent](https://github.com/hang4309/open-math-research/blob/23ad8b37166d35e1f6aba6aaddc140eaa398dce0/research/CRIM4_Q_POSITIVE_AUXILIARY_LEMMAS.md),
and “S2 note” denotes
[CRIM4_Q_TWO_LEFT_ONES_LEMMAS.md at the parent](https://github.com/hang4309/open-math-research/blob/23ad8b37166d35e1f6aba6aaddc140eaa398dce0/research/CRIM4_Q_TWO_LEFT_ONES_LEMMAS.md).
The complete P/N input is the pinned public
[R07 theorem](https://github.com/raghavs1729/Research-Math/blob/2fbe0ded702af68698f28916cbdf5a5f3521caef/2026-11-number-theory-q-series/07-other/conj-sweep/R07-crim.md).
Ordinary hook values are the already published Theorem 19 of
[Bašić–Gottlieb–Krnc, CRIM](https://arxiv.org/abs/2606.16828v1).
These source results are inputs, not new claims of this project.

**Reading convention.** Each of Parts I--III has local auxiliary
names and local section/equation numbers. An unqualified reference
to “Section 2”, for example, means Section 2 of that part. These
auxiliary names do not import any formula from the earlier T/U/V
research modules. Part IV combines the parts and states the exact
remaining obligation.

## Part I. The complete prefix reply closure

This part supplies the symbolic prefix closure at parent 23ad8b3. It contains no finite
SG recursion or parameter sweep. The claims below are auxiliary to
F after S4; they do not assert that the remaining S4 q=0 base is proved.

Let F_{d,k}(q)=(d,1^q,0^k,1). The only F domains lifted through
the new prefixes are (c even >=4,k=1) and (d odd >=5,k=2),
with q>=0. Bare F may use the full already proved Old Theorem 4
domain; in particular the U_2 base below uses bare F_{3,2}(0). Write
S=S2=(1,1), D=(2,0), R=(3,1), C=(1,1,0,0), and A=S4=(1,1,1,1).
These are all OAE. Bare F and S meld F have already been proved SG 2
on these domains in the two preceding proof notes.

### 1. The exact prefix contraction closure

Pair E letters by adjacent column indices and N letters by adjacent
row indices. The following table gives every resulting prefix after
a pair; a displayed leading E-run joins the first suffix increment.
Here E_i and N_i are numbered by their occurrences from left to right
in the boundary word. In particular N_i uses bottom-to-top row order,
not the top-to-bottom row numbering sometimes used in the source.

| Original prefix | Paired E deletions | Paired N deletions |
|---|---|---|
| D=EENN | empty (leading NN trimmed) | EE spill, so d becomes d+2 |
| R=EEENEN | S after deleting E1,E2; D after deleting E3,E4 | EEEE spill, so d becomes d+4 |
| C=ENENNN | empty (leading NNNN trimmed) | S after deleting N3,N4; D after deleting N1,N2 |
| A=(EN)^4 | S after deleting E1,E2; C after deleting E3,E4 | S with EE spill after deleting N3,N4; R after deleting N1,N2 |

Each deletion is legal in the whole meld. A remaining paired E has
suffix N's to its right and cannot be lost by trailing-E trimming;
leading-N trimming cannot remove it. A paired N remains after a first
N deletion because an E remains to its left. This argument includes
prefix/suffix interface merges.

Thus D-prefix child exclusion uses only bare F; R and C use D,S and
bare F; and A uses R,C,S. All spills are even, preserving the stated
F parameter domains. The supporting class {empty,S,D,R,C,A} is closed
under this pairing; arbitrary OAE prefixes are not being assumed neutral.

For zero/one witnesses, every such prefix is OAE, so a P suffix beginning
EE stays P. If a suffix begins EEE and ends NNN with odd length, all its
options are P with initial EE. Its meld with D,R,C,A is SG 1, by the same
prefix pairing and induction along the finite contraction table above
(all bare and S values are already 1). This supplies the one witnesses
for all F positions below. Alternatively the general OAE pair proof
from Old Section 3 adapts verbatim to this protected-ends suffix class.

### 2. D-prefix F is fully proved

For positive c put A_c=(2,0,c). Its complete option list is
(1,0,c), A_{c-1}, (2,c), (2,0). Both two nonrecursive long helpers have
value 3 for odd c and 0 for even c by the preceding S2 note Section 2.2.
The last is P. The boundary A_0=(2,0,0) is a width-two odd-height
rectangle of SG 2. Hence A_1 has mex {0,2,3}=1, and parity induction gives

G(2,0,c)=1 for odd c, and 2 for even c>=2.

For positive even e, (2,0,e,0) is P by protected ends. For odd e>=3
its complete options are
(1,0,e,0), (2,0,e-1,0), (2,e,0), (2,0,e).
The first three are P: the first by the known ENN E^odd NN DFA identity,
the second and third by protected ends. The last is 1 by the preceding
row identity. Thus

G(2,0,e,0)=2 for odd e>=3.

Now every D-prefix move in D meld F has a bare SG-2 reply by Section 1.
For q=0, even c,k=1, the two other suffix children D meld (c-1,0,1)
and D meld (c,1) can drop their final 1 to the two just-proved SG-2
helpers. For odd d>=5,k=2, central decrement then merging one zero
reaches the already proved D meld F_{d-1,1}(0), and the other suffix
child drops its final 1 to D meld (d,0) of SG 2.
For q>=1 the old complete F response list preserves D and replies to
q-1. Along with the zero and one witnesses this proves

G(D meld F_{c,1}(q))=2 (even c>=4),
G(D meld F_{d,2}(q))=2 (odd d>=5), for every q>=0.

### 3. Why the old R base replies fail

Let A_c=(3,1,c). For even c>=2 all nonrecursive options
(2,1,c), (3,0,c), (4,c), (3,c+1), and (3,1) are P, by the DFA.
Therefore G(A_c)=mex{0,G(A_{c-1})}.

For odd c>=1, A_c has explicit options of values 0,1,2,3:
0 by dropping c to (3,1); 1 by decrementing c to A_{c-1};
2 by merging the last two increments to (3,c+1);
3 by merging the first two to (4,c).
At c=1 the value-1 option is A_0=(3,1,0)=Y_3(1), already SG 1.
The two-row assertions used here are elementary complete mexes:
(3,positive even) has decrement children P and row children 1,
so is 2; (4,positive odd) has decrement children P and row children
1,2, so is 3. The P assertions follow from the fixed two-run DFA.
Induction consequently gives

G(3,1,c)=1 for even c>=2, and G(3,1,c)>=4 for odd c>=1.

Moreover G(3,1,e,0)=1 for odd e>=3. Every deletion except the last
two N's preserves EE and NN and gives even length, hence P; either
exceptional deletion gives A_e>=4. Even e gives P by protected ends.
Thus R meld even-row and R meld odd-width-two-row-rectangle both have
value 1, not 2. The old q=0 proof cannot be copied. The next section
supplies different SG-2 replies.

### 4. Three replacement SG-2 families for R

We use fresh auxiliary names only within this Q proof:
U_c=(3,0,c,1), V_c=(3,c,0,1), for even c>=2;
W_e=(3,0,e,0,1), for odd e>=3.

#### 4.1 U_c has value 2

Dropping its last 1 gives (3,0,c), P by the DFA. Decrementing its last
1 gives (3,0,c,0) of SG 1: all nonterminal-N deletions give protected
P words, and either terminal-N deletion returns (3,0,c), also P.
The remaining complete suffix moves have SG-2 replies:

| Child | Reply |
|---|---|
| (2,0,c,1) | Drop last 1 to (2,0,c), SG 2 by Section 2 |
| (3,0,c-1,1), c>=4 | Decrement c-1 to c-2, reaching U_{c-2} |
| (3,0,1,1), c=2 | Decrement penultimate 1 to F_{3,2}(0) |
| (3,c,1), obtained by merging away zero | Drop last 1 to (3,c), SG 2 |
| (3,0,c+1) | Drop c+1 to (3,0), SG 2 |

Both merges adjacent to the zero give the same child. Induction on
even c starting at 2 proves G(U_c)=2 without an assumed finite value.

#### 4.2 V_c has value 2

Zero and one witnesses are obtained by dropping or decrementing the
final 1, using protected ends. For every even c>=2, (2,c,0) has SG 2:
its first-increment decrement gives (1,c,0) of value 1 (proved in S2
note Section 2.1); its other options (2,c-1,0), (c+2,0), and (2,c)
are P. The remaining V children have the following SG-2 replies:

| Child | Reply |
|---|---|
| (2,c,0,1) | Drop last 1 to (2,c,0) |
| (3,c-1,0,1), c>=4 | Decrement c-1 to reach V_{c-2} |
| (3,1,0,1), c=2 | Merge 3 and 1 to F_{4,1}(0) |
| (c+3,0,1) | Drop last 1 to odd-width rectangle (c+3,0) |
| (3,c,1), obtained by merging away zero | Drop last 1 to (3,c), SG 2 |

This is again a closed induction on even c from the symbolic c=2 base.

#### 4.3 W_e has value 2

The last-1 drop and decrement give respectively protected SG 0 and 1.
The remaining complete child types and SG-2 replies are:

| Child | Reply |
|---|---|
| (2,0,e,0,1) | Drop last 1 to (2,0,e,0), Section 2 |
| (3,0,e-1,0,1) | Merge the first zero away to V_{e-1} |
| (3,e,0,1), obtained by merging the first zero | Decrement e to V_{e-1} |
| (3,0,e,1), obtained by merging the second zero | Decrement e to U_{e-1} |

Here e-1>=2 is even, so every U/V call is in its proved domain,
including e=3. In particular the first reply for the middle-decrement
child must NOT be replaced by a call to D meld F_{e-1,1}(0): that would
be outside the proved domain at e=3. The displayed V reply avoids it.
Thus G(W_e)=2 for every odd e>=3.

### 5. R-prefix F is fully proved

Prefix children avoid 2 by Section 1 and the established bare/S/D F
values. Zero and one witnesses hold by protected ends (R itself
starts EEE), or by the general prefix witness argument in Section 1.
For q=0, even c>=4,k=1, the two other suffix children are
(3,1,c-1,0,1) and (3,1,c,1). Decrement the R-increment 1 in each:
this reaches W_{c-1} and U_c, respectively, both SG 2.
For q=0, odd d>=5,k=2, the central-decrement child can merge away one
zero to R meld F_{d-1,1}(0), already proved 2. The other suffix child
(3,1,d,0,1) decrements the R-increment 1 to W_d of SG 2.
For q>=1 the old complete F response list preserves R and replies to
q-1. Hence both restricted R-prefix F families have value 2 for all q.

### 6. C-prefix row and rectangle inputs

The ordinary hook formula used here is the published elementary CRIM
formula: a hook with both height and width greater than one has value
0 when their parities agree and 3 when they differ. This is Theorem 19
of the source paper, not a new research claim. It also follows directly
by the usual height+width induction.

Set M_c=(2,0,0,c) and N_c=(1,1,0,c), c>=1. M has options
(1,0,0,c), M_{c-1}, (2,0,c), (2,0,0).
The hook has value 0 for odd c and 3 for even c; the third option has
value 1 for odd c and 2 for even c; the last is a width-two height-three
rectangle of SG 2. M_0=(2,0,0,0) is P. Thus parity induction gives
G(M_c)=3 for odd c and 0 for even c.

The complete N options are
(1,0,c), (1,0,0,c), N_{c-1}, (2,0,c), (1,1,c), (1,1,0).
The first two hook values are respectively 3/0 and 0/3 (odd/even c).
The next two nonrecursive helpers after N_{c-1} both have odd value 1
and even value 2, and (1,1,0)=3. N_0=C is OAE, hence P. Therefore
G(N_c)=2 for odd c and 1 for even c, by induction.

Let A_c=C meld (c)=(1,1,0,0,c). Its complete options are
(1,0,0,c), (1,0,0,0,c), M_c, N_c, A_{c-1}, C.
The two hooks have values (0,3) for odd c and (3,0) for even c.
Together with M,N and C, the nonrecursive values are {0,2,3} for odd c
and {0,1,3} for even c. A_0=(1,1,0,0,0) is conjugate to (4,1),
already proved SG 3. This closes the recurrence and proves

G(C meld (c))=1 for odd c, and 2 for positive even c.

Let B_e=C meld (e,0). For positive even e, it is P by OAE-prefix
preservation of the EE-initial P suffix. For odd e>=3, all options
and their exclusions are:

| Child | Information |
|---|---|
| (1,0,0,e,0) | Has SG-2 reply: decrement leading 1 and trim to (e,0) |
| (1,0,0,0,e,0) | P: ENNNN -> state 7, E^odd ->8, NN ->2 |
| (2,0,0,e,0) | P by even-length protected ends |
| (1,1,0,e,0) | Has SG-2 reply: merge first two 1s to (2,0,e,0) |
| C meld (e-1,0) | P by the even case |
| C meld (e) | SG 1 by the just-proved row formula |

Thus 0 and 1 occur and all options avoid 2. Consequently
G(C meld (e,0))=2 for odd e>=3.

### 7. C-prefix F and the S4 prefix-move condition

Every C-prefix child of C meld F avoids 2 by Section 1, using the
bare/S/D F values. For q=0, even c,k=1, the two other suffix children
can drop their last 1 to C meld (c-1,0) and C meld (c), both proved 2
in Section 6. For q=0, odd d>=5,k=2, central decrement and a zero merge
reach the proved C meld F_{d-1,1}(0); the other child drops its last 1
to C meld (d,0), also 2. For q>=1 the old F response table preserves C
and reduces q by one. Zero and one witnesses are given in Section 1.
Hence both restricted C-prefix F families are SG 2 for every q>=0.

The table in Section 1 now proves an unconditional statement about
A=S4 meld F on either restricted domain: **every move in the S4 prefix
has an SG-2 reply**. These replies are S meld F, C meld F,
S meld F with first increment raised by 2, and R meld F. All are proved.

The target S4-prefix theorem itself is not proved by this part.
At q=0, even c>=4,k=1, after zero and one witnesses and the complete
prefix exclusions, only two suffix children remain:

S4 meld (c-1,0,1), and S4 meld (c,1).

At c=4 these are exactly (1^4,3,0,1) and (1^4,4,1).
Each still needs a no-SG-2 proof. The old responses dropping final 1
would require SG 2 for S4 meld (3,0) and S4 meld (4), respectively;
those values have not been assumed here. Part II proves the even-row value; Part III refutes the odd-rectangle value. If these two c=4 child
exclusions are proved, the old q-induction plus the already closed
prefix condition proves G(1^4,4,1^q,0,1)=2 for every q>=0, in particular
for the even q required by the selected route.

## Part II. Exact row values after S4

This part proves the exact row formula using the finite class of
prefix contractions established in Part I. It does not assume any S4-prefixed F
value and contains no recursive SG enumeration.

### Statement

For every positive c, put A_c=(1,1,1,1,c). Then
$$
\boxed{G(A_c)=1\quad(c\text{ odd}),\qquad
G(A_c)=2\quad(c\text{ even}).}
$$
The proof uses a separate analytic S5 base and a joint induction on c.

### Dependencies, with no S4 circularity

The published S2 note establishes the following formulas for c>=1:
$$
\begin{array}{c|cc}
 &c\text{ odd}&c\text{ even}\\\hline
I_c=(1,c),\ \bar I_c=(c,1)&0&3\\
L_c=(1,c,0)&3&1\\
K_c=(1,c,1)&1&2\\
(1,0,c),\ (2,c)&3&0\\
R^*_c=(1,1,c)&1&2.
\end{array}
$$
In particular S3=K_1 has value 1, and the even staircase S4 is P.
We also use the odd-spike odd-total P theorem, the protected-ends P/N
lemma, conjugation invariance, and the published hook formula. A hook
(1,0^k,c), k>=0,c>=1, has value 3 when k+c is even and 0 otherwise;
its width is c+1 and height k+2, both greater than one.

Part I, Sections 2 and 6, proves:
$$
\begin{array}{c|cc}
 &c\text{ odd}&c\text{ even}\\\hline
D_c=(2,0,c)&1&2\\
M_c=(2,0,0,c)&3&0\\
N_c=(1,1,0,c)&2&1\\
C_c=(1,1,0,0,c)&1&2.
\end{array}\tag{0.1}
$$
All four hold for positive c. Their proofs use only hooks, the published
S2 formulas, and smaller prefix families; none uses the target A_c.
The same draft proves the required row P/N identities by the pinned
DFA. The proof below supplies every additional positive-value input.

### 1. Elementary bases and the SG value of S5

Let B=(2,0,1). Its complete options have values
$$
G(1,0,1)=3,\quad G(2,0,0)=2,\quad G(2,1)=3,\quad G(2,0)=0,
$$
so G(B)=1.
Let C=(2,1,1). Its options are
$$
S_3,\quad B,\quad(2,1,0),\quad(3,1),\quad(2,2),\quad(2,1),
$$
with values 1,1,0,0,0,3, so G(C)=2.
The zero claims are fixed P/N identities; there is no unknown small
SG value in this list.

Let D=(2,2,0). Its complete options are
$$
(1,2,0),\quad(2,1,0),\quad(4,0),\quad(2,2),
$$
with values 1,0,0,0, hence G(D)=2.
Let E=(2,2,1). Its complete options are
$$
(1,2,1),\quad C,\quad D,\quad(4,1),\quad(2,3),\quad(2,2),
$$
with values 2,2,2,3,3,0, hence G(E)=1.

S5 is self-conjugate. Its endpoint row deletion gives S4 of value 0.
Every other row-deletion type has explicit options of values 0,1,2:

| Child of S5 | Its SG-0 option | Its SG-1 option | Its SG-2 option |
|---|---|---|---|
| (1,1,1,2) | decrement 2 to S4 | merge 1+2 to Rstar_3 | delete first 1 to Rstar_2 |
| (1,1,2,1) | decrement 2 to S4 | merge 2+1 to Rstar_3 | drop final 1 to Rstar_2 |
| (1,2,1,1) | decrement 2 to S4 | merge 2 with its first following 1 to K_3 | drop final 1 to K_2 |
| (2,1,1,1) | decrement 2 to S4 | merge its first two following 1s to E | drop final 1 to C |

Thus every internal row child has value at least 3 and is not SG 1.
Every column child is conjugate to a row child and has the same value.
The option set of S5 contains 0 and contains no 1. Therefore
$$
\boxed{G(S_5)=1.}\tag{1.1}
$$
This is the actual A_1 base, proved by a complete finite *type*
argument. It is not inferred from a table of enumerated SG values.

The same elementary C and the published values K_2=Rstar_2=2 show
that every nonendpoint child of S4 has SG 2: its three internal row
types are C, K_2 and Rstar_2, and its internal column types are their
conjugates. Its two endpoint move types instead give S3 of SG 1.

### 2. The positive SG-1 witness for every even c

We prove
$$
\boxed{G(Z_c)=1\quad(c\ge2\text{ even}),\qquad
Z_c=(1,1,0,1,c).}\tag{2.1}
$$
This is the child obtained by decrementing the third left 1 of A_c.

First define P_c=(1,0,1,c) and H_c=(1,0,0,1,c). Their complete
options are respectively
$$
I_c,\ (1,0,0,c),\ P_{c-1},\ R^*_c,\ (1,0,c+1),\ (1,0,1),
$$
and
$$
I_c,\ (1,0,0,0,c),\ H_{c-1},\ P_c,\ (1,0,0,c+1),\ (1,0,0,1).
$$
At zero, P_0=(1,0,1,0) is P by the fixed DFA; H_0=(1,0,0,1,0)
is conjugate to (2,3), whose value is 3 by the published S2 formulas.
Using the hook and S2 values gives the complete inductions
$$
G(P_c)=2\ (c\text{ odd}),\quad G(P_c)=0\ (c\text{ even}),
$$
$$
G(H_c)=1\ (c\text{ odd}),\quad G(H_c)=2\ (c\text{ even}).\tag{2.2}
$$
For P the odd option set is {0,1,3} and the even set is {2,3};
for H it is {0,2,3} at odd c and {0,1,3} at even c.
The actual zero-parameter positions above supply the c=1 starts.

The complete options of Z_c are
$$
P_c,\ H_c,\ C_c,\ Z_{c-1},\ J_c=(2,0,1,c),\
X_c(3,0),\ N_{c+1},\ B_*=(1,1,0,1).
$$
There is no assumption about a value denoted Z_0: the last option
B_* is obtained by deleting c, not by decrementing it to zero.
We have G(B_*)=2. Indeed its complete option-value set is {0,1,3}:
its children are (1,0,1) of value 3, the even-by-even hook
(1,0,0,1) of value 0, (1,1,0,0) of value 0, B=(2,0,1) of
value 1, S3 of value 1, and (1,1,0)=L_1 of value 3.

For positive even c:

- P_c=0, H_c=2 and C_c=2 by (2.2),(0.1).
- Z_(c-1) has a move decrementing its isolated 1 after the zero
  to C_(c-1), of SG 1 because c-1 is positive odd. Thus it is not 1.
- J_c merges its last two increments to D_(c+1), of value 1 by
  (0.1); hence it is not 1.
- X_c(3,0) drops c to S3 of value 1; hence it is not 1.
- N_(c+1)=2 by (0.1), and B_*=2 as just proved.

Thus there is an SG-0 option and no SG-1 option, proving (2.1).
Every claim remains valid at c=2; no nonexistent preceding 1 or
zero-parameter positive family is invoked.

### 3. Why every noncentral child of an even A_c avoids 2

Consider the eight prefix-letter deletions from A_c, with positive
suffix increment c. Exclude for the moment the first prefix E and
the last prefix N.

For every other prefix deletion, the last increment c is unchanged.
Deleting it next leaves exactly a nonendpoint child of S4. Every
such child has SG 2 by Section 1. Thus every internal prefix-move
child of A_c has an SG-2 option and is not 2.

Deleting the first prefix E gives X_c(3,0), while deleting the last
prefix N gives X_(c+1)(3,0). Neither has value 2:

- For odd spike >=3, these are P by the odd-spike odd-total lemma.
  The spike-one case is S4, also P.
- For even spike e>=2, X_e(3,0) has an SG-2 option Rstar_e by
  deleting its first left 1, an SG-1 option S3 by deleting e, and
  an SG-0 option X_(e-1)(3,0) by decrementing e. At e=2 this last
  option is S4; otherwise the odd-spike P theorem applies.
  Hence this whole even-spike family has SG at least 3.

The final-increment deletion from A_c gives S4 of value 0. Therefore
all A_c options other than its central predecessor A_(c-1) avoid 2.
This statement is independent of the parity induction for A.

### 4. SG-1 replies for every prefix child of an odd A_d

We first prove two helper facts without using any S4 value.

Set Y_c=(1,2,c). Its complete options are
$$
(2,c),\quad R^*_c,\quad Y_{c-1},\quad(3,c),\quad I_{c+2},\quad(1,2).
$$
Y_0=(1,2,0)=L_2 has value 1. The elementary two-row values
G(3,c)=0 for odd c and 2 for positive even c follow from their
four move types: at even c the decrement options are P and the
row options are odd rows of value 1; the odd case is P by the DFA.
It follows by induction that
$$
G(Y_c)=2\ (c\text{ odd}),\qquad G(Y_c)=1\ (c\text{ even}).\tag{4.1}
$$
The option sets are {0,1,3} and {0,2,3}, respectively.

For odd d>=3, both
$$
G(3,0,d)=3,\qquad G(2,1,d)=2\tag{4.2}
$$
follow from complete options. The former has children D_d=1,
(3,0,d-1)=P, (3,d)=P, and (3,0)=2. The latter has children
Rstar_d=1, D_d=1, (2,1,d-1)=P, (3,d)=P, (2,d+1)=P, and
(2,1)=3. The displayed P values follow from the fixed DFA or the
known two-row formulas, so the respective mex sets are {0,1,2}
and {0,1,3}.

Now let T_d=(2,1,0,d) for odd d>=3. Its complete options are
$$
N_d,\quad M_d,\quad T_{d-1},\quad(3,0,d),\quad(2,1,d),\quad(2,1,0).
$$
Here N_d=2 and M_d=3 by (0.1), the next two nonrecursive values
are 3 and 2 by (4.2), and (2,1,0) is P. The predecessor T_(d-1)
has an SG-1 option N_(d-1), because d-1 is positive even;
hence that predecessor cannot have value 1. Thus
$$
\boxed{G(T_d)=1\quad(d\ge3\text{ odd}).}\tag{4.3}
$$
There is a zero option and no one option. This uses no T_1 base.

Fix now an odd d>=3. Label prefix letters E1,N1,E2,N2,E3,N3,E4,N4
in A_d=(EN)^4 E^d N. Every prefix child has a legal SG-1 reply:

| First prefix deletion | Reply of SG 1 |
|---|---|
| E1 or E2 | Delete the other of E1,E2, obtaining S2 meld (d)=Rstar_d |
| E3 or E4 | Delete the other of E3,E4, obtaining C meld (d)=C_d |
| N3 or N4 | Delete the other of N3,N4, obtaining S2 meld (d+2)=Rstar_(d+2) |
| N1 | The child is (2,1,1,d); decrement the second of its two 1s to obtain T_d |
| N2 | The child is (1,2,1,d); merge its final 1 with d to obtain Y_(d+1) |

The first three rows are the legal paired-prefix contractions proved
in Part I, with global leading-zero normalization
and even horizontal spill handled there. The last two are the
explicit one-step moves displayed. All targets have value 1 by
(0.1), the S2 formulas, (4.1), or (4.3). Thus no prefix child of
A_d has value 1.

### 5. Joint induction on the final increment

The base A_1=S5 has value 1 by (1.1).
Suppose the values at all smaller positive increments are proved.

For even c>=2, dropping c gives S4 of value 0, and decrementing
the third left 1 gives Z_c of value 1 by Section 2. Every prefix
child avoids 2 by Section 3; the central predecessor A_(c-1) has
value 1 by induction, and the final-deletion child is 0. Thus the
complete mex contains 0 and 1 and excludes 2, proving G(A_c)=2.

For odd d>=3, every prefix child avoids 1 by Section 4. The central
predecessor A_(d-1) has value 2 by induction, while dropping d gives
S4 of value 0. These are all moves. Hence the mex contains 0 and
excludes 1, proving G(A_d)=1.

This proves the stated parity formula for every positive final
increment. In particular the S4-prefixed even-row helper needed by
the q=0 even-F proof is valid. This proof is independent of the
S4-prefixed odd-rectangle helper, which is separately refuted in
Part III of this note; it does not import any result about S4 F.

## Part III. Why the old odd-rectangle reply fails

This part gives a symbolic refutation of one proposed helper,
within the Q-only investigation at parent 23ad8b3. No recursive SG computation or finite parameter sweep is used.
All formulas below are proved by complete option recurrences or explicit
mex witnesses for arbitrary parameters.

### Result

For every odd d>=3,
$$
\boxed{G(1,2,1,d,0)=2.}
$$
Consequently
$$
\boxed{G(1,1,1,1,d,0)\ne2\quad(d\ge3\text{ odd}),}
$$
because merging the second and third left 1s reaches the first family.
Thus the old proposed q=0 reply
$$
(1^4,d,0,1)\longrightarrow(1^4,d,0)
$$
does not provide an SG-2 certificate. This does **not** refute
$G(1^4,4,1^q,0,1)=2$; it refutes only this proposed helper/reply.

One tempting repair is also false: for V_c=(1,3,c,0), its exact values are
$$
\boxed{G(V_c)=3\ (c\ge1\text{ odd}),\qquad
G(V_c)=2\ (c\ge2\text{ even}).}
$$
In particular the odd V value is not 2. The P/N shortcut that would
assert V_even is P uses a wrong DFA state: EN E^3 N ends at state 14,
not 12, and then E^(even)NN ends at rejecting state 9.

### Inputs already proved in the repository

We use conjugation invariance, the exact row and rectangle values, the
protected-ends P/N lemma, the odd-spike odd-total P lemma, and the S2
note's formulas
$$
\begin{array}{c|cc}
 & c\text{ odd}&c\text{ even}\\\hline
(1,c),(c,1)&0&3\\
(1,c,0)&3&1\\
(1,c,1)&1&2\\
(1,0,c),(2,c)&3&0\\
(1,1,c)&1&2\\
(1,1,c,0)&2&0.
\end{array}
$$
The final row in the published note has odd c>=3. Its c=1 case follows
from the elementary base below. The remaining rows hold for c>=1.

Hooks (1,0^k,c), k>=0,c>=1, have value 3 when k+c is even and 0 when
k+c is odd. This is exactly the already-public hook theorem: the
partition has width c+1 and height k+2, both at least 2, and SG is
3 when these dimensions have different parity and 0 otherwise.
A zero last increment is a column and is treated separately below.

We also use the following direct two-increment facts (or derive them
immediately by the four legal move types): (3,c) is P for odd c and
SG 2 for positive even c; (4,c) is P for even c and SG 3 for odd c.
For (3,c_even), the two decrement children are P and the two row
children are odd rows of value 1. For (4,c_odd), the two decrement
children are P and its row children have values 1 and 2.

### 1. Small base needed to include a width-one rectangle after S2

Let B=(2,0,1). Its distinct options have values
$$
G(1,0,1)=3,\quad G(2,0,0)=2,\quad G(2,1)=3,\quad G(2,0)=0,
$$
so G(B)=1.
Let C=(2,1,1). Its complete options are
$$
(1,1,1),\ (2,0,1),\ (2,1,0),\ (3,1),\ (2,2),\ (2,1).
$$
Their values are respectively 1,1,0,0,0,3, giving G(C)=2.
Here S3=(1,1,1)=1 is already proved by the S2 note's K_1 formula.
The three asserted zeros follow from the P/N automaton.
Since (1,1,1,0) is conjugate to C, it also has value 2.
Thus G(1,1,c,0)=2 holds for every positive odd c, including c=1.

### 2. Row and rectangle families ending after two leading zeros

Write
$$
D_c=(2,0,c),\quad R_c=(1,1,0,c).
$$
For positive c,
$$
G(D_c)=\begin{cases}1&c\text{ odd},\\2&c\text{ even},\end{cases}
\qquad
G(R_c)=\begin{cases}2&c\text{ odd},\\1&c\text{ even}.\end{cases}
\tag{2.1}
$$
D's complete options are
$$
(1,0,c),\quad D_{c-1},\quad(2,c),\quad(2,0).
$$
D_0=(2,0,0) has value 2. The option sets are {0,2,3} at odd c and
{0,1} at even c, proving the first recurrence.
R's complete options are
$$
(1,0,c),\ (1,0,0,c),\ R_{c-1},\ D_c,\ (1,1,c),\ (1,1,0).
$$
R_0=(1,1,0,0) is P. Using the hook and S2 values, odd c gives
{0,1,3} and even c gives {0,2,3}, proving the second recurrence.

Let D^0_c=(2,0,c,0). Then
$$
G(D^0_c)=2\ (c\text{ odd}),\qquad G(D^0_c)=0\ (c\text{ even}),
\tag{2.2}
$$
for positive c. Even c is protected-ends P. At odd c, the complete
options are (1,0,c,0), D^0_(c-1), (2,c,0), D_c. The first three
are P: the first follows from the fixed DFA chain ENN E^(odd)NN
ending in state 2, the second uses its even case (at c=1 it is the
2-by-4 rectangle), and the third is protected-ends even length.
The last option is 1 by (2.1). Thus mex is 2.

For clarity, the odd-run transition used above is
$$
0\xrightarrow{ENN}7\xrightarrow{E(EE)^m}8\xrightarrow{NN}2.
$$

Next set A_c=(1,0,c,0). Odd c is P by that same transition.
For positive even c, its complete options are
$$
(c,0),\quad A_{c-1},\quad(1,c,0),\quad(1,0,c),
$$
with values 0,0,1,0, so G(A_c)=2.

Set B_c=(1,0,0,c,0). Its complete options are
$$
(c,0),\quad B_{c-1},\quad A_c,\quad(1,0,0,c).
$$
B_0=(1,0,0,0,0) is an odd column of value 1. The recurrence gives
$$
G(B_c)=3\ (c\text{ odd}),\qquad G(B_c)=1\ (c\text{ even}).\tag{2.3}
$$
Indeed the odd option set is {0,1,2} and the even set is {0,2,3}.

Finally set N_c=(1,1,0,c,0). Its complete options are
$$
A_c,\ B_c,\ N_{c-1},\ D^0_c,\ (1,1,c,0),\ R_c.
$$
N_0=(1,1,0,0,0) is conjugate to (4,1), hence has value 3.
The previous formulas give
$$
\boxed{G(N_c)=1\ (c\text{ odd}),\qquad G(N_c)=3\ (c\text{ even}).}
\tag{2.4}
$$
The odd option set is {0,2,3}; the even option set is {0,1,2}.
All recurrences start at their displayed actual normalized positions.

### 3. Two short row families and the corrected V formula

Set Y_c=(1,2,c). Its complete options are
$$
(2,c),\ (1,1,c),\ Y_{c-1},\ (3,c),\ (1,c+2),\ (1,2).
$$
Y_0=(1,2,0) has value 1. The odd option set is {0,1,3} and the
even set is {0,2,3}. Thus
$$
G(Y_c)=2\ (c\text{ odd}),\qquad G(Y_c)=1\ (c\text{ even}).\tag{3.1}
$$

Set Z_c=(1,3,c). Its complete options are
$$
(3,c),\ Y_c,\ Z_{c-1},\ (4,c),\ (1,c+3),\ (1,3).
$$
Z_0=(1,3,0) has value 3. Odd c gives {0,2,3}, and even c gives
{0,1,2}. Therefore
$$
G(Z_c)=1\ (c\text{ odd}),\qquad G(Z_c)=3\ (c\text{ even}).\tag{3.2}
$$

Let U_c=(1,2,c,0). For odd c>=1, four explicit options have values
0,1,2,3:
$$
(2,c,0),\quad(3,c,0),\quad(1,1,c,0),\quad(1,c+2,0).
$$
The first is protected-ends P; the second is SG 1 because its
nonterminal deletions give protected-ends P and deleting either
last N gives the P position (3,c); the third is the S2 rectangle
value, including c=1 by Section 1; the fourth has value 3.
Hence G(U_c)>=4 for odd c.
For positive even c the complete U option list is
$$
(2,c,0),\ (1,1,c,0),\ U_{c-1},\ (3,c,0),\ (1,c+2,0),\ Y_c.
$$
Their values are 2,0,at least 4,0,1,1. The first value follows
from its options (1,c,0)=1 and three P types. Consequently
$$
G(U_c)=3\quad(c\ge2\text{ even}).\tag{3.3}
$$

Now V_c=(1,3,c,0) has complete options
$$
(3,c,0),\quad U_c,\quad V_{c-1},\quad(4,c,0),\quad(1,c+3,0),\quad Z_c.
$$
Its base V_0=(1,3,0,0) is conjugate to (3,0,0,1)=F_(3,2)(0),
whose value 2 was proved in Old Theorem 4.
At odd c, the six values are
$$
1,\quad\ge4,\quad2,\quad0,\quad1,\quad1,
$$
so mex is 3. At positive even c, they are
$$
0,\quad3,\quad3,\quad1,\quad3,\quad3,
$$
so mex is 2. Here (4,c_even,0)=1 follows because all its children
are P: all nonfinal deletions retain protected ends at even length,
and the two last-N deletions give (4,c_even), a P position.
This proves the claimed odd-3/even-2 formula for V by induction on c.

### 4. Three no-two witnesses used by the final family

For odd d>=3, let
$$
L_d=(1,1,1,d,0),\quad W_d=(1,2,0,d,0),\quad T_d=(1,2,1,d).
$$
Each has options of values 0,1,2, and therefore SG at least 3:

| Family | SG-0 option | SG-1 option | SG-2 option |
|---|---|---|---|
| L_d | drop zero to X_d(3,0), P | decrement the last left 1 to N_d | decrement first left 1 to (1,1,d,0) |
| W_d | merge first 1 and 2 to (3,0,d,0), protected-ends P | decrement 2 to N_d | decrement first 1 to D^0_d |
| T_d | decrement 2 to X_d(3,0), P | merge 1+d to Y_(d+1) | drop d to (1,2,1), whose value is 2 |

All are legitimate single moves, and every parameter belongs to the
proved domains above.

We need one more pair of facts for R=(3,1). For even c>=2,
$$
G(3,1,c)=1.
$$
All nonrecursive options of (3,1,c_even) are P, directly by the
fixed P/N transition or the two-row even-top-width case. Its central
predecessor (3,1,c-1_odd) avoids 1. This is proved simultaneously:
the odd-parameter base is (3,1,1)=X_3(0,2), which has SG-0 and SG-1 options and
an SG-2 option (3,2), so is at least 3; every later odd case has the
preceding even SG-1 position as an option. Induction closes the
assertion for every even c, and proves the odd values are not 1.

Consequently
$$
G(3,1,d,0)=1\quad(d\text{ odd}),\qquad
G(3,1,c,0)=0\quad(c\text{ even}).\tag{4.1}
$$
The even case is protected-ends P. In the odd case every deletion
except one of the last two Ns gives a protected-ends P position;
either exceptional deletion gives (3,1,d), whose value is not 1.
Thus the odd rectangle has 0 options and no 1 option.

Finally (2,1,c_even,0) has value 1: all its distinct children
(1,1,c,0), (2,0,c,0), (2,1,c-1,0), (3,c,0), (2,c+1,0), and
(2,1,c) are P. The first is S2 P preservation, the next four are
protected-ends even-length words, and the last ends in DFA state 2.

### 5. The exact middouble child and the failed S4 rectangle helper

Set H_c=(1,2,1,c,0). For positive even c, it has:

- an SG-0 option (3,1,c,0), by (4.1);
- an SG-1 option (2,1,c,0), by Section 4;
- an SG-2 option V_c, by Section 3.

Therefore G(H_c)>=3 for positive even c.

For odd d>=3 the complete H_d option list is
$$
(2,1,d,0),\quad L_d,\quad W_d,\quad H_{d-1},\quad
(3,1,d,0),\quad V_d,\quad U_{d+1},\quad T_d.
$$
Their values are respectively
$$
0,\quad\ge3,\quad\ge3,\quad\ge3,\quad1,\quad3,\quad3,\quad\ge3.
$$
The first is protected-ends P. The central predecessor d-1 is a
positive even number, so its >=3 result applies; no H_0/H_1 base
is assumed. This complete list supplies 0 and 1 and excludes 2,
proving
$$
\boxed{G(H_d)=G(1,2,1,d,0)=2\quad(d\ge3\text{ odd}).}
$$
The S4-prefixed odd rectangle (1,1,1,1,d,0) has the single legal
move merging the second and third left 1s to H_d. Therefore it is
not of value 2 for any odd d>=3. In particular the helper at d=3,
needed by the proposed c=4,q=0 F base, fails.

This audit does not claim that the target F value is false. An
alternative SG-2 reply or a different no-two proof for
(1^4,3,0,1) is still required if the S4 F theorem is to proceed.

## Part IV. Exact reduction and current research boundary

### 1. The one-position equivalence

Define
$$
F_q=(1,1,1,1,4,1^q,0,1),\qquad
B=(1,1,1,1,3,0,1).
$$
Then the following statements are equivalent:
$$
\begin{aligned}
&\text{(a)}\quad G(F_q)=2\quad\text{for every even }q\ge0;\\
&\text{(b)}\quad G(F_q)=2\quad\text{for every }q\ge0;\\
&\text{(c)}\quad G(B)\ne2.
\end{aligned}\tag{IV.1}
$$
This is a proved equivalence, not a proof that any of these statements
holds.

**The q=0 mex.** Every prefix-move child of F_0 has an SG-2 reply by
Part I. Its suffix moves consist of exactly four distinct positions:

| Suffix move | Child | Proved information |
|---|---|---|
| Decrement central 4 | B | This is the one unresolved exclusion |
| Decrement terminal 1 | $(1^4,4,0,0)$ | SG 1 by the protected-ends OAE-prefix argument in Part I |
| Merge 4 with zero, or zero with 1 | $(1^4,4,1)$ | Not 2: drop the final 1 to $(1^4,4)$, SG 2 by Part II |
| Drop terminal 1 | $(1^4,4,0)$ | P by OAE-prefix preservation of the even-width two-row rectangle |

Thus F_0 has values 0 and 1 among its options. Every option other
than B is proved not to have value 2. It follows exactly that
$$
G(F_0)=2\quad\Longleftrightarrow\quad G(B)\ne2.\tag{IV.2}
$$
In particular, if B were eventually proved SG 2, F_0 would have
options of values 0,1,2 and would have value at least 3; that would
refute this chosen F route at its actual q=0 boundary.
No such value for B is established here.

**The q-induction.** Assume (c). Equation (IV.2) supplies the base.
For q>=1, Part I handles every prefix-move child independently.
The last-1 drop and decrement again supply SG 0 and 1. Every other
suffix-move child has a legal reply to F_(q-1):

| First suffix move | Reply reaching F_(q-1) |
|---|---|
| Decrement central 4 | Merge it with the first following 1 |
| Decrement an internal 1 | Merge away the new zero, including merging it with the old zero if adjacent |
| Merge central 4 with the first following 1 | Decrement the resulting 5 |
| Merge two internal 1s | Decrement the resulting 2 |
| Merge involving the old zero | Decrement the penultimate 1 of the resulting suffix $(4,1^{q+1})$ |

The last move exists even at q=1 and returns exactly F_0. These
lists exhaust all moves. Induction therefore proves (b). Statement
(b) implies (a), while (a) includes q=0 and hence implies (c) by
(IV.2). This proves (IV.1), with no additional odd-q hypothesis.

### 2. Proven failure of the old drop reply

The apparently natural response from B is
$$
B\longrightarrow (1^4,3,0).
$$
Part III proves this reply does not have value 2. In fact its value
is at least 3: central decrement gives the P position $(1^4,2,0)$;
dropping its last zero gives $(1^4,3)$ of SG 1 by Part II; and
merging the second and third left 1s gives $(1,2,1,3,0)$ of SG 2
by Part III.

More generally,
$$
\boxed{G(1^4,d,0)\ge3\quad(d\ge3\text{ odd}).}\tag{IV.3}
$$
The corresponding zero option is always the even-width-rectangle
suffix after S4, the one option is the odd row formula from Part II,
and the two option is the Part III family.
This is a uniform refutation of the old helper, not merely a missing
proof of it. It does not refute F_q=2 or the main even-even X5 target.

Another natural reply also cannot supply SG 2:
$$
B\longrightarrow (1^3,3,0,1)
\longrightarrow (1^2,4,0,1).
$$
The second position in this chain is not of value 2 because the
third has SG 2 by the already proved S2 F theorem. The second move
merges the last left 1 with the central 3.

### 3. What is open, with the smallest selected input

The first unclosed mex condition in the selected F route is now
exactly $G(B)\ne2$. Every other F_0 condition, all prefix replies,
and the entire q-induction have been proved above. This is a single
concrete position, rather than an unproved infinite family.

One sufficient new input for a chosen reply would be
$$
G(1^4,2,0,1)=2,\tag{IV.4}
$$
since B can decrement its 3 to that position. Equation (IV.4) is
unproved and is not necessary for (IV.1). It must not be silently
assumed from the S2 version. Its zero option is available, but the
candidate one option $(1^4,2,0,0)$, conjugate to $(3,0,1^4)$,
has not been proved SG 1; a full no-SG-2 argument for (IV.4) would
still be required independently.

A different examined reply is $(2,1,1,3,0,1)$, obtained from B by
merging its first two left 1s. No exact value is claimed for it.
That route leaves, among other no-two checks, the three positions
$(2,2,3,0,1)$, $(2,1,1,3,1)$, and $(2,1,1,2,0,1)$ unresolved.
It has therefore not replaced the one-position obligation (IV.1).

### 4. Consequences that are actually available

Part II independently gives
$$
G(X_c(4,0))=1\ (c\ge1\text{ odd}),\qquad
G(X_c(4,0))=2\ (c\ge2\text{ even}).
$$
Consequently
$$
G(X_c(4,1))\ne2\quad(c\ge2\text{ even}),\tag{IV.5}
$$
by dropping the final 1. In particular Q(4,1)!=2 now has this
symbolic proof; its earlier finite exact Q=3 certificate is not
used here. No unbounded new Q(4,b) strip is asserted.

If the one remaining exclusion (IV.1c) is later proved, F_(b-2)
will exclude 2 from Q(4,b) for every b>=2; (IV.5) already handles
b=1. That is a conditional consequence, not a current theorem.
It would still not close every other option of X5(4,v).

The main even-even X5 status is unchanged:

| Original target domain (u,v even, u+v>=6) | Status |
|---|---|
| u=0, v>=6 | Exact SG 2 proved previously |
| u=2, v>=4 | Exact SG 2 proved previously |
| u>=4, v>=2 | Zero and one options proved; full no-two condition open |
| u>=6, v=0 | One-option and full no-two conditions open |

The new $G(X_5(4,0))=1$ value is below the target threshold u+v>=6
and is not a counterexample to that target. General Q!=2 and exact
Q=3 remain separate open goals. This checkpoint stays inside Q,
adds no finite SG sweep, changes no verifier or workflow, and
neither merges PR #5 nor changes its Draft status.
