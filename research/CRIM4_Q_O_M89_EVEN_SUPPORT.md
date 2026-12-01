# Q: an even terminal-two support for the central O-M89 reply

**Coauthor mathematical manuscript.** Independent review and fresh verification are separate. This draft imports a precisely bound new fixed-endpoint companion; its mathematical use does not constitute acceptance of that companion or of this draft.

For every even integer c>=2 define the complete tuples

$$H_c=(3,0,0,0,c,2),\qquad L_c=(1,2,0,0,0,c,2).$$

We prove

$$\boxed{G(3,0,0,0,c,2)=1,\qquad G(1,2,0,0,0,c,2)=2
\quad(c\ge2\text{ even}).}\tag{1}$$

The letters H and L refer only to the displayed tuples and domain. In particular H is not the original-D4 family or any retired H=1 proposal.

For the exact even source

$$C_c=(1,2,0,0,1,c,2),\qquad c\ge2\text{ even},$$

there is the literal reply

$$C_c\xrightarrow{D5}L_c,$$

so (1) yields G(C_c)!=2. The application to W_d=(1,2,0,0,1,d,2), odd d>=3, is at c=d-1. This source exclusion supplies one row in W's table, but this manuscript does not itself claim W=2, O-M89!=2, O=2, original D4, the original-parent value, or general Q.

## 1. Exact rules and input contracts

Every move index is local to the displayed source tuple. The operations are decrement of a positive coordinate, with only newly leading zeros trimmed; merge of an adjacent pair; and deletion of the final coordinate. Internal and final zeros remain. These are `CRIM4_COMPOSITION_GAME.md`, Sections 1-2.

The zero input is the literal 17-state DFA in `crim4_family_automaton_check.py`, start state 0, columns E,N, and accepting states {0,1,2,4,10,14,16}. The old sweep program is not executed, and rejecting states never supply positive values.

The unchanged old positive inputs are:

| Contract name here | Complete value and precise source |
|---|---|
| Old terminal zero | G(3,0,0,0,c,0)=1 for every even c>=2. `CRIM4_Q_O_D6_TERMINAL_REPLY_OBSTRUCTION.md`, Section 3, equation (3), where c=d-1 and odd d>=3. The stated proof explicitly includes c=2. |
| Old T3 | G(1,0,0,0,c,2)=2 for every even c>=2. `CRIM4_Q_O_M67_TERMINAL_TWO_SUPPORT.md`, Section 3, equation (3). |
| Old odd M | G(1,2,0,0,0,t,1)=2 for every positive odd t, including its actual t=1 base. `CRIM4_Q_O_D6_TERMINAL_REPLY_OBSTRUCTION.md`, Section 5, equation (6). |
| Old short even R | G(2,0,0,0,e)=2 for every even e>=2. `CRIM4_Q_D4_SHORT_K_OBSTRUCTION.md`, Section 2, equation (2). |
| Old Q, unchanged domain | G(2,0,0,c,2)=2 for even c>=4 only. `CRIM4_Q_O_M23_M67_SHARED_REPLY.md`, Section 6.2, equation (12). |
| Old terminal-two R, unchanged domain | G(2,0,0,0,t,2)=2 for odd t>=3 only. `CRIM4_Q_O_D6_FOUR_ZERO_REPLY_OBSTRUCTION.md`, Section 2, equation (2). |

Two additional actual endpoint values come from the separately authored manuscript

`CRIM4_Q_O_M89_FIXED_ENDPOINTS.md`, SHA-256

`e9950546eed561a6ff9838c2d78a4953838003666ec15dc7029f351d50e3ae8b`.

Its hash was checked before use. Its Sections 2-3 give complete fixed proofs of

$$G(Q2)=G(2,0,0,2,2)=2,\qquad
G(R1)=G(2,0,0,0,1,2)=2.\tag{2}$$

Section 4, equations (4)-(5), combines these with the unchanged old ranges by explicit disjoint cases, giving

$$G(Q_c)=2,\quad Q_c=(2,0,0,c,2),\quad c\ge2\text{ even},\tag{3}$$

$$G(R_t)=2,\quad R_t=(2,0,0,0,t,2),\quad t\ge1\text{ odd}.\tag{4}$$

Calls at c=2 and t=1 use the actual new fixed proofs in (2). Calls at c>=4 or t>=3 use the corresponding unchanged old contracts. This is an explicit assembled domain, not a retroactive extension of the old theorems.

The dependency order is old Game/DFA and old terminal zero -> H; independently old inputs plus the two actual fixed endpoint proofs -> Q and R; then H,Q,R and the other old inputs -> L -> the displayed C exclusion. There is no W induction, assumed W1 value, smaller-L premise, or O premise.

## 2. Complete proof for H_c=(3,0,0,0,c,2)=1, even c>=2

H has three positive coordinates (1,5,6), five adjacent pairs and one final deletion: nine raw operations. Exactly M12=M23=M34=M45 coincide, leaving six different children.

| H operation(s) | Complete child | DFA state | Exact value or actual exclusion of one |
|---|---|---:|---|
| D1 | (2,0,0,0,c,2) | 2 | P, value 0 |
| D5 | (3,0,0,0,c-1,2) | 2 | P, value 0 |
| D6 | (3,0,0,0,c,1) | 8 | Its D6 reaches old (3,0,0,0,c,0)=1 |
| M12,M23,M34,M45 | (3,0,0,c,2) | 2 | P, value 0 |
| M56 | (3,0,0,0,c+2) | 2 | P, value 0 |
| drop | (3,0,0,0,c) | 2 | P, value 0 |

The one non-P child has a legal final decrement from 1 to 0, reaching the exact old terminal-zero value one. Therefore that child cannot have value one. Every other child is P by the whole-domain identities below. Zero occurs and one is excluded from all children, so the complete mex is

$$\boxed{G(H_c)=1\quad(c\ge2\text{ even}).}\tag{5}$$

At c=2 the central zero child is literally (3,0,0,0,1,2), and the old positive target is literally (3,0,0,0,2,0)=1. Both are covered directly; no H0, H1 or missing positive endpoint is assumed.

## 3. Complete proof for L_c=(1,2,0,0,0,c,2)=2, even c>=2

L has four positive coordinates (1,2,6,7), six adjacent pairs and one final deletion: eleven raw operations. Exactly M23=M34=M45=M56 coincide, leaving eight different children.

| L operation(s) | Complete child | Exact value or actual reply excluding two |
|---|---|---|
| D1, leading trim | (2,0,0,0,c,2) | P, value 0 |
| D2 | (1,1,0,0,0,c,2) | D1 with leading trim -> old T3=(1,0,0,0,c,2)=2 |
| D6 | (1,2,0,0,0,c-1,2) | D1 with leading trim -> R_(c-1)=(2,0,0,0,c-1,2)=2 by (4) |
| D7 | (1,2,0,0,0,c,1) | D6 -> old odd M_(c-1)=(1,2,0,0,0,c-1,1)=2 |
| M12 | H_c=(3,0,0,0,c,2) | Exactly 1 by (5) |
| M23,M34,M45,M56 | (1,2,0,0,c,2) | D1 with leading trim -> Q_c=(2,0,0,c,2)=2 by (3) |
| M67 | (1,2,0,0,0,c+2) | D1 with leading trim -> old short even R=(2,0,0,0,c+2)=2 |
| drop | (1,2,0,0,0,c) | D1 with leading trim -> old short even R=(2,0,0,0,c)=2 |

Every reply begins in that row's displayed L child. All final twos, ones, and internal zeros are retained exactly as shown. In particular the D7-row reply decrements the sixth coordinate c, not its final one. Its target has the positive odd parameter c-1.

The D1 row supplies zero and the M12 row supplies one. Each of the other six children has its own one-step value-two option and therefore avoids two. The complete mex proves

$$\boxed{G(L_c)=2\quad(c\ge2\text{ even}).}\tag{6}$$

### 3.1 The actual c=2 case

The two boundary-dependent reply targets are exactly

$$(1,2,0,0,0,1,2)\xrightarrow{D1}(2,0,0,0,1,2)=R1,$$

$$(1,2,0,0,2,2)\xrightarrow{D1}(2,0,0,2,2)=Q2.$$

They use the two actual new fixed proofs (2), not old contracts restricted to t>=3 or c>=4. The D7-row reply is

$$(1,2,0,0,0,2,1)\xrightarrow{D6}(1,2,0,0,0,1,1),$$

whose value two is the old odd-M theorem's explicit real t=1 base. The D2-row reply uses old T3(2)=2. The M67 and drop replies use the old short-even-R theorem at e=4 and e=2 respectively. H2=1 was proved directly in Section 2. Thus every row of L2 is covered without an omitted endpoint.

For even c>=4, R_(c-1) has odd parameter at least 3 and Q_c has even parameter at least 4, so those calls are already in the unchanged old ranges. All other calls remain in their stated ranges. The proof is direct for every c and needs no induction.

## 4. Actual application to the even central child

For every even c>=2, the fifth coordinate of

$$C_c=(1,2,0,0,1,c,2)$$

is a positive 1. Its legal D5 move is

$$C_c\xrightarrow{D5}(1,2,0,0,0,c,2)=L_c.$$

By (6), G(C_c)!=2. At odd d=3, the central D6 child of W_d is precisely C2, whose displayed reply reaches the fully proved L2. At larger odd d, c=d-1>=4 is within the same theorem. This application uses no W_(d-2) or W1 premise.

The two-edge path W_d -> C_(d-1) -> L_(d-1) is not a direct W option of value two. Only the second arrow supplies the central child's exclusion. Proving the other W rows belongs to the main manuscript.

## 5. Full-domain DFA identities

Write c=2+2n, n>=0. Each child word is u E^(c+b) v. For each row below, q=delta(0,u), the minimum exponent is 2+b, r is the resulting state, EE(r)=r exactly, and s=delta(r,v). Therefore the recorded state holds on the entire even c>=2 domain, including c=2.

### H_c=(3,0,0,0,c,2)

| Operation(s) | u | q | Seed exponent | r | EE(r) | v | s |
|---|---|---:|---:|---:|---:|---|---:|
| D1 | `EENNNN` | 2 | 2 | 2 | 2 | `NEEN` | 2 |
| D5 | `EEENNNN` | 5 | 1 | 8 | 8 | `NEEN` | 2 |
| D6 | `EEENNNN` | 5 | 2 | 5 | 5 | `NEN` | 8 |
| M12,M23,M34,M45 | `EEENNN` | 2 | 2 | 2 | 2 | `NEEN` | 2 |
| M56 | `EEENNNN` | 5 | 4 | 5 | 5 | `N` | 2 |
| drop | `EEENNNN` | 5 | 2 | 5 | 5 | `N` | 2 |

### L_c=(1,2,0,0,0,c,2)

| Operation(s) | u | q | Seed exponent | r | EE(r) | v | s |
|---|---|---:|---:|---:|---:|---|---:|
| D1 | `EENNNN` | 2 | 2 | 2 | 2 | `NEEN` | 2 |
| D2 | `ENENNNN` | 13 | 2 | 12 | 12 | `NEEN` | 12 |
| D6 | `ENEENNNN` | 9 | 1 | 11 | 11 | `NEEN` | 12 |
| D7 | `ENEENNNN` | 9 | 2 | 9 | 9 | `NEN` | 12 |
| M12 | `EEENNNN` | 5 | 2 | 5 | 5 | `NEEN` | 5 |
| M23,M34,M45,M56 | `ENEENNN` | 12 | 2 | 12 | 12 | `NEEN` | 12 |
| M67 | `ENEENNNN` | 9 | 4 | 9 | 9 | `N` | 12 |
| drop | `ENEENNNN` | 9 | 2 | 9 | 9 | `N` | 12 |

The central child profiles use the actual minimum exponent c-1=1. Their seed states are already EE-fixed, so there is no hidden transient or parity extension. H's five zero assertions and L's zero witness are the only zero facts needed for the mex arguments. The remaining rejecting states supply no positive value; the proof uses the explicit replies and exact inputs instead.

## 6. Completeness, distinctness, and proof objects

Every positive decrement, every adjacent pair, and final deletion appears in its corresponding table. The grouped operations are literal equal tuples, not value-based identifications.

For H, the three decrement rows have length six. The first is distinguished by its initial 2, and the other two by their final entry 2 or 1. The three shorter rows have length five: the zero-merge child has positive coordinate c at position 4, where the other two have zero, and the latter have different final entries c+2 and c. Since c>=2, no extra equality is possible.

For L, the full-length D2,D6,D7 rows have length seven and differ at coordinate 2,6, or 7. Among length-six rows, D1 begins with 2 and M12 begins with 3. The other three begin with 1; the zero-merge row has c at coordinate 5, where the other two have zero, and those two end in c+2 and c. This separates every pair, including c=2.

`L_EVEN_SUPPORT_CHECK_RECORD.json` embeds and hashes the exact new Python source that produced its structural observations. It reconstructs only these two named one-layer tables, solves all 43 affine row-pair equalities, checks 14 seed/EE/suffix identities, eight specified legal edges, and nine full-domain parameter inclusions. It also checks the bound endpoint-companion hash. The program computes no SG value and is author bookkeeping, not an independent verdict.

| Proof object | Count |
|---|---:|
| Complete family tables | 2 |
| Raw legal operations | 20 |
| Rows summed within the two tables | 14 |
| Exact affine row-pair comparisons | 43 |
| EE profiles | 14 |
| Specified reply/application edges | 8 |
| Full-domain parameter inclusions | 9 |
| Complete mex arguments | 2 |

The two fixed endpoint tables belong to the separately bound companion and are not counted again here. The 14 rows are summed within tables, not claimed globally distinct. No recursive SG evaluator, game-tree expansion, numerical parameter sweep, old mathematical checker, CI, or Lean formalization is used or claimed. The earlier exploratory S/W tables are not part of this deliverable.

## 7. Exact source byte bindings

The unchanged repository sources were read from the actual source files under `research/` at source HEAD `714b1451054e5e84dd2c3aa5712091d54ca929b8`. The following hashes bind the bytes actually used; no independent acceptance follows from hashing them.

| Source | SHA-256 |
|---|---|
| CRIM4_COMPOSITION_GAME.md | `4c2eca80442b11a3bc44334c7830ba93dbdb5440015d6912247baeb42dc7cb67` |
| crim4_family_automaton_check.py | `74c0a8d24c7156c167249ec96c67c6e64993e58092fefcc12da68ff5c77c3a66` |
| CRIM4_Q_O_D6_TERMINAL_REPLY_OBSTRUCTION.md | `55cdfee12fd9c613c4de6ef8cd02208289e789c380aac28c4bbba9ee753e4b9c` |
| CRIM4_Q_O_M67_TERMINAL_TWO_SUPPORT.md | `e5a45d2d15167d7a0f9f2c43b22585b1f406eca9427b7a6f0f4a8c87ab70789e` |
| CRIM4_Q_O_D6_FOUR_ZERO_REPLY_OBSTRUCTION.md | `dbdfed564be02cba2d3a76dbc65a400fb249ea1b4c5c0666a880e9924f87143d` |
| CRIM4_Q_O_M23_M67_SHARED_REPLY.md | `aa1a7a34c60b18a2374353782ce93969ca635db159008fb215ca12152978e155` |
| CRIM4_Q_D4_SHORT_K_OBSTRUCTION.md | `75333c4d70e74372b119adac680fef6c2a1173ad9a48351a5b22f847e082275a` |
| New CRIM4_Q_O_M89_FIXED_ENDPOINTS.md | `e9950546eed561a6ff9838c2d78a4953838003666ec15dc7029f351d50e3ae8b` |
