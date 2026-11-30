import json,pathlib
P=pathlib.Path('/workspace/scratch/ed9e1de5dec9/q_d4_author')
out=P/'CRIM4_Q_ORIGINAL_D4_DROP_REDUCTION.md'
text=out.read_text().replace('# Q: the original D4 drop route has four no-two conditions and one witness condition','# Q: exact original-D4 reductions and narrow short supports',1)
text=text.replace('**Status:** author draft; independent review required. No exact new positive value of the drop interface is claimed.','**Status:** author draft; independent review required. The new positive assertions are exactly E_c=(2,0,2,c,0)=1 for even c>=2, Y_d=(2,0,2,d,1)=1 for odd d>=3, and L_c=(2,0,0,c,1)=1 for even c>=4. The larger H, A and R interfaces remain conditional; original D4 is not closed.',1)
out.write_text(text)
allrows={}
for name in ('inventory_v1.json','inventory_v2.json','inventory_v3.json','inventory_v4.json','inventory_v5.json'):
 data=json.loads((P/name).read_text())
 if isinstance(data,dict):data=[data]
 for row in data:allrows[row['name']]=row

def render_tuple(x,param='d'):
 bits=[]
 for a,b in x:
  if a==0:bits.append(str(b));continue
  if param=='c':b+=1
  bits.append(param+('+'+str(b) if b>0 else str(b) if b<0 else ''))
 return '('+','.join(bits)+')'
def table(f,name,reasons,param='d'):
 f.write('| Operation(s) | Complete child | State | Value or exact reason |\n|---|---|---:|---|\n')
 for r in allrows[name]['rows']:
  op=','.join(r['ops']);reason='P, value 0' if r['P'] else reasons[op]
  f.write(f"| {op} | `{render_tuple(r['tuple'],param)}` | {r['profile']['state']} | {reason} |\n")
def profiles(f,name,param='d',minimum=3):
 f.write('| Row | u | q | Seed exponent | EE-fixed r | v | Final state |\n|---|---|---:|---:|---:|---|---:|\n')
 for r in allrows[name]['rows']:
  p=r['profile'];seed=p['seed_exponent']+(minimum-2 if param=='c' else minimum-3)
  f.write(f"| {','.join(r['ops'])} | `{p['prefix']}` | {p['q']} | {seed} | {p['r']} | `{p['tail']}` | {p['state']} |\n")
with out.open('a') as f:
 f.write(r'''
## 6. A short value-one reply for A's middle merge

These short positive assertions use, in addition to Game/DFA, the following precise accepted inputs:

- **OldB:** `CRIM4_Q_SIX_LEFT_D6_ODD_SUPPORT.md`, Section 3.1, equation (3): G(2,0,1,d,0)=1 for odd d>=3.
- **Old22:** `CRIM4_Q_SIX_LEFT_M34_ODD_SUPPORT.md`, Section 4.1: B_d=(2,2,d) has value 1 for every positive odd d. Here only d>=3 is used.

### 6.1 E_c=(2,0,2,c,0) has value one for even c>=2

There are three positive decrements, four adjacent merges and final deletion: eight raw operations, six distinct children. The only duplicate groups are M12=M23 and M45=drop. Every child is P.

''')
 table(f,'EY',{},'c')
 f.write('\nThe complete option-value set is {0}, so G(E_c)=1 for every even c>=2. In particular E_2 is proved by this same full table; its central-decrement child has actual last positive parameter 1. No larger-domain old positive theorem is substituted at 1 or 2.\n\n')
 profiles(f,'EY','c',2)
 f.write(r'''
### 6.2 Y_d=(2,0,2,d,1) has value one for odd d>=3

This family has four positive decrements, four merges and final deletion: nine raw operations, eight distinct children. Only M12=M23 coincide. Five children are P; each of the other three has the following actual SG-1 reply.

''')
 table(f,'Y',{
 'D3':'D5 reduces the final 1 to OldB_d=(2,0,1,d,0)=1',
 'D4':'D5 reduces the final 1 to E_(d-1)=1 from Section 6.1',
 'drop':'M12 removes the initial internal zero, reaching Old22_d=(2,2,d)=1'
 })
 f.write('\nZero occurs and one is absent, so G(Y_d)=1. The only even use is c=d-1>=2, inside the newly proved full domain. The parameter d=3 therefore uses the actual E_2 table, not an assumed c>=4 result.\n\n')
 profiles(f,'Y')
 f.write(r'''
The literal application is

\[
(1,1,0,2,d,1)\xrightarrow{M12}(2,0,2,d,1)=Y_d,
\]

so this A-child cannot have value one. No value of A is a premise of either short proof.

## 7. A different proposed reply is rigorously excluded from value one

Let

\[
L_c=(2,0,0,c,1),\quad c\ge4\text{ even};\qquad
X_d=(2,0,0,1,d,1),\quad d\ge3\text{ odd}.
\]

We prove G(L_c)=1 and then G(X_d)!=1. The latter follows from the literal merge M45 in X, reaching L_(d+1). Thus X cannot be used as an SG-1 reply from A's D4 child.

The accepted additional positive contracts are:

| Contract | Exact source and domain |
|---|---|
| G(1,0,0,c,1)=2 and G(1,0,c,1)=1 | `CRIM4_Q_TERMINAL_TWO_SUPPORT.md`, Section 2, equation (6), positive even c |
| G(2,0,0,t,1)=2 | `CRIM4_Q_SECOND_ZERO_LAST_REPLY.md`, Section 2, equation (2), odd t>=3 |
| G(1,0,0,c,0)=1 | `CRIM4_Q_FOUR_LEFT_ONES_REDUCTION.md`, Part III Section 2, equation (2.3), positive even c |
| G(2,0,0,c)=0 for positive even c, and G(2,0,0,t)=3 for positive odd t | Four Part I Section 6 and Part II table (0.1) |

The eight operations give six distinct children, with only the three zero-adjacent merges M12=M23=M34 coinciding:

''')
 table(f,'R_even',{
 'D1':'Exactly 2 by TerminalTwoSupport (6), positive even c',
 'D4':'Exactly 2 by SecondZero (2), at odd t=c-1>=3',
 'D5':'D1 reaches old (1,0,0,c,0)=1; hence this child is not 1',
 'M12,M23,M34':'D1 reaches old (1,0,c,1)=1; hence this child is not 1',
 'M45':'Exactly 3 by the old odd M row at t=c+1>=5'
 },'c')
 f.write('\nThe drop is zero; all five remaining children avoid one. Therefore the complete mex is one for even c>=4. The lower bound 4 is retained because the central predecessor uses the old odd theorem at c-1>=3. No claim at c=2 is made here.\n\n')
 profiles(f,'R_even','c',4)
 f.write(r'''
Here the DFA profiles are written with the actual c=4 seed and EE increment. The author had also established the same P/N identities at c=2, but a P/N identity does not extend the positive-value theorem's domain. At X's least d=3 the target parameter is c=d+1=4, exactly inside the proved domain.

The attempted auxiliary Ezero_c=(2,0,0,c,0) is itself not one at even c>=2: its first decrement reaches the accepted (1,0,0,c,0)=1. It is therefore not a value-one replacement for L. This single-edge exclusion uses an old theorem and makes no exact Ezero value claim.

## 8. Complete short A table and its exact two remaining conditions

Set

\[
A_d=(1,1,0,1,1,d,1),\quad
B^{gap}_d=(1,0,0,1,1,d,1),\quad
C^{gap}_d=(1,1,0,0,1,d,1).
\]

No positive value for Bgap or Cgap is assumed in this manuscript. A has six positive decrements, six adjacent merges and drop: thirteen raw operations and twelve distinct children, with M23=M34 the sole duplicate. Four children are P.

Its accepted positive replies, besides Section 6's Y, are precisely:

| Name | Accepted source and exact use |
|---|---|
| ThreeOdd | `CRIM4_Q_THREE_LEFT_ONES_INTERFACE.md`, equation (1): G(1,1,1,d,1)=1 for positive odd d; used at d>=3 |
| Wv | `CRIM4_Q_SIX_LEFT_D6_ODD_SUPPORT.md`, Section 4.1, equation (4): G(2,0,1,0,d,1)=1, odd d>=3 |
| Delta | `CRIM4_Q_SIX_LEFT_V2_ZERO_REPLY_OBSTRUCTION.md`, equation (1): G(1,1,0,1,1,d,0)!=1 via M12 to Vstar=(2,0,1,1,d,0)=1, odd d>=3 |
| EvenV | `CRIM4_Q_SIX_LEFT_EVEN_ROW.md`, Section 2, equation (2): G(2,0,1,1,c)=1, every even c>=0; used at c=d+1>=4 |
| B | The accepted odd B theorem from Section 1, at the same d>=3 |

''')
 table(f,'A',{
 'D1':'M12 removes the zero and reaches ThreeOdd=(1,1,1,d,1)=1',
 'D2':'Bgap: OPEN exclusion of value 1',
 'D4':'Cgap: OPEN exclusion of value 1',
 'D5':'M12 reaches accepted Wv=(2,0,1,0,d,1)=1',
 'D7':'Accepted Delta!=1, by M12 to Vstar',
 'M45':'M12 reaches Y_d=1 by Section 6',
 'M67':'M12 reaches EvenV_(d+1)=(2,0,1,1,d+1)=1',
 'drop':'Exactly 2 by the accepted odd B theorem'
 })
 f.write(r'''
All six completed non-P exclusions are independent of A, Bgap and Cgap. Thus its complete mex gives the exact equivalence

\[
G(A_d)=1\quad\Longleftrightarrow\quad
G(B^{gap}_d)\ne1\ \text{and}\ G(C^{gap}_d)\ne1.
\tag{2}
\]

This is a conditional reduction, not a claim that either remaining inequality holds. In particular, a future proof G(Bgap)=1 would immediately refute A=1. Since A also has a zero child and its drop child B has value two, such a proof would establish the stronger lower bound G(A)>=3, without assigning an exact value.

Two natural proposed replies from Cgap must be kept separate:

- M12 reaches X_d=(2,0,0,1,d,1), which is **not one** by Section 7.
- M34 merges the two zeros and reaches (1,1,0,1,d,1), whose exact value is **two** by accepted `CRIM4_Q_SECOND_ZERO_LAST_REPLY.md`, Section 4, equation (1).

Neither can supply the missing SG-1 reply. The second edge does give Cgap!=2, but that is different from the inequality needed in (2).

''')
 profiles(f,'A')
 f.write(r'''
## 9. The original H table after the available terminal supports

The independent companion author manuscript `CRIM4_Q_D4_TERMINAL_SUPPORTS.md` was received at frozen SHA-256

`77f95920555b5e28e3b6d96ff79df5062a8610664595d820c680720df5aca7df`.

Its hash was verified before reading. It proves T2=(1,0,1,0,1,1,d,1,0)=1 and T56=(1,1,1,0,2,d,1,0)=1 for every odd d>=3, together with two shorter supports. It depends only on exact Old OAE suffix calls with S2/S4, not on H, A, R or any new value from this manuscript. Those companion results require independent review together with this note before these H-row exclusions are promoted.

Three other exact old inputs are used:

- `CRIM4_Q_SIX_LEFT_D6_TERMINAL_SUPPORTS.md`, Section 8: T2old=(1,1,1,0,1,0,d,1,0)=1, odd d>=3.
- `CRIM4_Q_SIX_LEFT_D8_ODD_SUPPORT.md`, Section 5, family B: (1,1,1,0,1,1,d,0,0)=1 on odd d>=3. This support includes d=3 independently of that note's initially narrower main D8 theorem.
- `CRIM4_Q_SIX_LEFT_V2_FIRST_MERGE_REDUCTION.md`, Section 2 equation (3), exact fixed prefix P1=(2,1,0,1,1): G(2,1,0,1,1,d,1,0)=1, odd d>=3. This is a proved specific prefix, not a generic positive-value lift.

For the H D3 row the terminal target is

\[
(1,1,0,0,1,1,d,1,0).
\]

Its exact prefix mu=(1,1,0,0,1,1) has word ENEN|NN|ENEN, top-to-bottom rows (4,3,2,2,2,1) and column heights (6,5,2,1). Every odd-indexed entry in each list is even. Therefore mu is OAE, and `CRIM4_Q_POSITIVE_AUXILIARY_LEMMAS.md`, Theorem 3, applied only to the precise suffix (d,1,0), gives this target value one.

Finally, `CRIM4_Q_FIVE_LEFT_EVEN_INTERFACE.md`, equation (1), proves G(1^5,c,1)=1 for even c>=4. It is used only at c=d+1>=4.

H has eight positive decrements, eight merges and drop: seventeen raw operations and sixteen distinct children. Only M34=M45 coincide. The complete table has six P rows and ten non-P rows.

''')
 table(f,'H',{
 'D1':'S_d=(1,1,0,1,1,d,1,1): OPEN exclusion of 1; drop reaches A, whose value is conditional',
 'D2':'D9 reaches companion T2=1',
 'D3':'D9 reaches the exact OAE-prefix terminal target above, value 1',
 'D5':'O_d=(1,1,1,0,0,1,d,1,1): OPEN exclusion of 1',
 'D6':'D9 reaches accepted D6 T2old=1',
 'D8':'D9 reaches accepted D8 family B=1',
 'M12':'D8 reaches the accepted exact P1-prefix terminal target, value 1',
 'M56':'D8 reaches companion T56=1',
 'M78':'M34 removes the internal zero, reaching (1^5,d+1,1)=1 by FiveEven',
 'drop':'R_d: OPEN exclusion of 1; D1 reaches A, whose value is conditional'
 })
 f.write(r'''
There are seven completed non-P exclusions in this table, and exactly three remaining ones. Therefore, relative to the companion's independent support proof, the exact mex equivalence is

\[
G(H_d)=1\quad\Longleftrightarrow\quad
G(S_d)\ne1,\quad G(O_d)\ne1,\quad G(R_d)\ne1.
\tag{3}
\]

Both endpoint children have an actual move to A: S drops its final 1, and R decrements its first 1 and trims. If A were one, those two endpoints would avoid one. Equation (2) records precisely why A cannot simply be assumed one.

The candidate final-decrement reply from O is (1,1,1,0,0,1,d,1,0). It is not proved to have value one in either frozen manuscript. Consequently O's inequality remains explicit; no terminal-zero suffix generalization is used to fill it.

Equation (3) does not assert H=1. Equation (1) is a different sufficient route toward H!=2, via H's actual drop to an SG-2 R if that separate mex were closed. Neither route is discharged here. In particular original D4 remains one of D3,D4,D5,M23,M45 in the original parent's open set for odd d>=5, and original D7 also remains open at d=3.

''')
 profiles(f,'H')
 f.write(r'''
## 10. Exact completeness, dependencies, and author boundary

The six tables promoted as mathematical objects in this manuscript are R, E, Y, L, A and H. Together they have 70 raw operations and 62 distinct successors. Their distinct-row affine equality obligations are respectively 91,15,28,15,66,120, totaling 335. All are solved over the complete domain; grouped labels exhaust the actual coincidences. Endpoint values d=3 and even c=2 or c=4 are covered by their exact table domains, not by sampling.

For E,Y,A,H and R, the finite seed and EE fixed-point identities use the least parameter in their stated domain. L's displayed c=4 profile is the same state reached from the author's c=2 classification after one more EE; its **positive-value proof is restricted to c>=4** because of the independent odd predecessor source.

The only new exact positive facts in this main manuscript are E_c=1, Y_d=1 and L_c=1, with their explicitly stated bounds. The positive dependency order is accepted sources -> E -> Y, and separately accepted sources -> L. L then excludes X from one. Y supplies one row in A's conditional reduction; no A value is assumed. Accepted sources and the independent companion supports supply seven rows of H; no H value is assumed. The R reduction uses only accepted old inputs. All three conditional equivalences are complete mex statements with their unresolved assumptions retained.

The author retained each executed source, output, exit status and prefreeze correction. In particular an early informal description incorrectly removed the A and drop rows from R's possible one-witness set merely because they had value-two replies. That logical error was caught and corrected before this manuscript was frozen. Section 3 explicitly preserves the correct witness set. An informal proposal to call the L central child P was also rejected by its exact state 5; the final proof uses its accepted exact value two and keeps c>=4.

Other inspected candidates, including EX=(2,0,0,1,c,0), the K=(2,c,1) table, Z=(1,0,0,2,d,1), and the full X option inventory, are preserved only as author exploration. Their positive values are not promoted or assumed unless explicitly proved above (only the single X!=1 exclusion is used). The complete Bgap one-step inventory is likewise exploratory here; a separate author may later prove it, but this frozen main manuscript assumes no such result.

All allowed computation was new symbolic one-step bookkeeping, exact affine equalities, literal reply checks and finite-state identities. No SG evaluator/recursion, game-tree expansion, numerical parameter sweep, old checker/test/certificate execution, or CI run occurred. This author's checks are not independent grades. Independent Reviewer and fresh-context Verifier acceptance must bind this mathematical object and the companion object before publication.
''')
