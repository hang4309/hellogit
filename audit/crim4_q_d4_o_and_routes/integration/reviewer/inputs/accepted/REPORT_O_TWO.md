# Independent Reviewer verdict: O=2 residual reduction, revision 1

**Verdict: APPROVE the exact scope below. P0: none. P1: none. P2: author execution history and exploratory inventories are excluded; one read-only navigation error has a disclosed exit-capture limitation.**

The only new author manuscript reviewed was revision 1 of `CRIM4_Q_D4_O_TWO_REDUCTION.md`, SHA-256:

`7d143218eb5c3f2fd56990aa2af5cfcb38b758885d70f39b3345204433831ebe`

It was hash-checked before reading. The earlier `09704...` manuscript was not read. Fixed repository sources were retrieved and hash-checked at `629f24039300527772a9952a8ee9517f85623701`; working-tree source edits were not used. The separate terminal theorem was supplied and checked at frozen hash `50760575ade89e4663358b1143f1291f8bf274f3b5c8b96e344b9ab88f41e206`, already independently accepted. No author program, actual output, manifest, coauthor diagnostic or new Verifier report was read.

## 1. Accepted claims, with the quantifiers retained

For odd d>=3, let

\[
O_d=(1,1,1,0,0,1,d,1,1),\quad
T_d=(1,1,1,0,0,1,d,1,0),\quad
C_d=(1,1,1,0,0,1,d-1,1,1).
\]

The manuscript correctly establishes:

- O_d>=2 in Grundy value, from actual zero and one options.
- The common zero-merge child J^O_d=(1,1,1,0,1,d,1,1) differs from two.
- The actual fixed base O_1 has Grundy value two, by explicit conjugation.
- C_3 differs from two, and O_(d-2)=2 implies C_d!=2 for each odd d>=5.
- The fixed K_1=(1,1,1,0,0,1,1) differs from two.

Let the nine named noncentral rows be exactly the manuscript's

\[
\mathcal R_d=\{U2(d),U3(d),U6(d),U8(d),V12(d),V23(d),V67(d),V78(d),V89(d)\}.
\]

Then its **pointwise** criterion is correct:

\[
G(O_d)=2\iff G(C_d)\ne2\ \land\
\bigl(\forall Y\in\mathcal R_d,\ G(Y)\ne2\bigr).
\]

There are ten inequalities in that general pointwise criterion. At d=3 the central one is established, leaving exactly nine unresolved conditions. At a larger isolated d, the nine noncentral inequalities alone do not remove the central condition.

The **global** equivalence is also correct:

\[
\bigl(\forall d\ge3\text{ odd},\ G(O_d)=2\bigr)
\iff
\bigl(\forall d\ge3\text{ odd},\ \forall Y\in\mathcal R_d,\ G(Y)\ne2\bigr).
\]

Neither side of this global equivalence is proved. No exact O_d value for any d>=3, no noncentral residual value, and no H/original-D4 exclusion of two is certified here. The pointwise negative form—O_d!=2 exactly when at least one of its ten residual options is two—is valid with the same retained scope.

## 2. Complete table, exact collisions and DFA identities

I independently generated the one-step table of only the named O parent. Its seven positive decrements, eight adjacent merges and drop give sixteen operations. The sole duplicate group is the literal triple M34=M45=M56, yielding fourteen different child tuples.

Every displayed operation, tuple and group matches that independently generated table. All 91 distinct-row equality obligations were solved using exact affine coordinate equations over the full odd d>=3 domain. No extra collision occurs, including at d=3. In particular, M67/M78 can agree only at d=0; the stated M67/M89 and M67/drop comparisons do not create an allowed equality.

I parsed only the literal transition tuple and the literal set inside ACCEPTING from the pinned DFA file, without importing or executing the old program. Its initial state, E/N columns and accepting states match the declared 17-state data.

For all fourteen distinct child tuples, I reconstructed their canonical words `u E^(d+b) v` and checked all printed values

\[
q=\delta(0,u),\quad r=\delta(q,E^{3+b}),\quad
\delta(r,EE)=r,\quad s=\delta(r,v).
\]

Every printed prefix, seed exponent, state, EE identity and tail matches. Writing d=3+2k makes these whole-domain identities, not sampled SG evidence. D1 and drop are the two P rows, ending in states 14 and 2. The other twelve rows are non-P; their DFA states are not positive nimbers.

## 3. Completed row and actual mex witnesses

The actual single reply from the common merge child is

\[
J^O_d=(1,1,1,0,1,d,1,1)
\xrightarrow{M34}(1,1,1,1,d,1,1)=X_d(4,2).
\]

The accepted `CRIM4_Q_FOUR_LEFT_BASE_D3.md`, equation (1), proves this target has value two for **every odd d>=3**, including d=3. Its actual source expressly combines the proved d=3 endpoint with the older d>=5 theorem. This call does not lower an old theorem's threshold by assumption.

Therefore J^O_d!=2. The two-step chain O -> J^O -> X_d(4,2) is not misrepresented as an O option of value two. The scoped J^O tuple is different from the five-left-ones I family and uses no I theorem.

O D9 is exactly T_d, with its terminal zero retained. The accepted terminal theorem supplies G(T_d)=1 on the same odd d>=3 domain. Together with O's actual zero rows, this proves O_d>=2. The complete table then leaves only C_d and the nine noncentral rows as no-two obligations, establishing the pointwise mex equivalence in both directions.

## 4. Actual O1 base and conditional induction

The fixed tuple is

\[
O_1=(1,1,1,0,0,1,1,1,1).
\]

I computed its canonical word and the reverse/exchange conjugate literally:

| Object | Exact word or tuple |
|---|---|
| O1 word | `ENENENNNENENENEN` |
| Reversed word with E/N exchanged | `ENENENENEEENENEN` |
| Conjugate composition | `(1,1,1,1,3,1,1)=X_3(4,2)` |

Conjugation exchanges row and column deletion and preserves Grundy value. The accepted Four-left endpoint theorem includes precisely X_3(4,2)=2. Thus O1=2 is a real fixed base, independent of the desired O_d theorem for d>=3. The terminal-witness theorem is not extended to d=1.

The central row has the legal one-step reply

\[
C_d\xrightarrow{D7}O_{d-2}.
\]

Its seventh coordinate is d-1>=2, so the move is legal throughout the domain and reaches the exact canonical tuple. At d=3 it reaches O1, proving C3!=2. For larger d the implication is conditional on O_(d-2)=2; it is not an unconditional elimination of C_d.

For the global reverse implication, assume all nine noncentral inequalities for **all** odd d>=3. Start from O1=2 and induct on n=(d-1)/2. At each n>=1, the known predecessor O_(d-2)=2 supplies C_d!=2. The nine assumed exclusions at the current d, together with the fixed zero/one witnesses and J^O exclusion, give O_d=2 by the complete pointwise mex. The rank decreases by one, including the first d=3 call. No other simultaneous positive-value assumption occurs.

For the forward implication, every member of the nine-element set is a legal option of its corresponding O_d, so it cannot share the assumed parent value two. This proves the equivalence, not either quantified assertion separately. At d=5 the induction would still require the unproved O3 conditions first.

## 5. Fixed K1 obstruction and conditional candidate edges

The only additional K claims reviewed are the manuscript's explicit edges and fixed conjugation, not the coauthor's inventory.

For K_d=(1,1,1,0,0,1,d), the two candidate edges are exact:

\[
V89(d)\xrightarrow{drop}K_d,\qquad
V78(d)\xrightarrow{M78}K_{d+2}.
\]

They give exclusions from two only if the respective K targets are separately proved to have value two. No such K family theorem is assumed or concluded.

The fixed base check is:

| Object | Exact word or tuple |
|---|---|
| K1=(1,1,1,0,0,1,1) word | `ENENENNNENEN` |
| Reverse/exchange word | `ENENEEENENEN` |
| Conjugate | `(1,1,3,1,1)` |
| Conjugate's M45 target | `(1,1,3,2)` |

The accepted two-left source, Section 2.4, proves G(1,1,c,2)=2 for odd c>=3. The actual call c=3 is valid. The conjugate therefore has a value-two option and cannot itself be two; conjugation gives K1!=2. The M45 operation is on the displayed conjugate, not on K1's differently placed coordinates.

This refutes only the proposed K1=2 starting point. It does not refute a possible K_d=2 theorem restricted to odd d>=3, establish a central K3 exclusion, or assign an exact value to K1.

## 6. Source/dependency boundary and original D4

The fixed mathematical inputs were bound as follows:

| Input | SHA-256 |
|---|---|
| Composition rules | `4c2eca80442b11a3bc44334c7830ba93dbdb5440015d6912247baeb42dc7cb67` |
| Literal DFA source | `74c0a8d24c7156c167249ec96c67c6e64993e58092fefcc12da68ff5c77c3a66` |
| Four-left d=3 endpoint and full odd theorem | `d022cb39249eaa4eabd3fe6b9f61cad00b40f9397a0bc2be5121738e9cfcfefd` |
| Original D4 reduction | `e4b3f8b5a7e516e3fc0c746f97b63fd6b13ce7455e0e6d63de127651a02cc6f2` |
| Two-left endpoint theorem | `8b8edb6232abf95dd0000267d123f4fda0032efaf223530adc88b1369ea16fb1` |
| Separately accepted T=1 theorem | `50760575ade89e4663358b1143f1291f8bf274f3b5c8b96e344b9ab88f41e206` |

The earlier independent terminal Reviewer report remains bound at `da85adc64576f0d0fc7117e2ea9582cab39bd7dcce7155e655e4784ccdfb5c50`. No completed mathematical checker from that earlier review was rerun.

I also checked the literal H D5 -> O edge. A future O=2 theorem would consequently imply H!=2. This implication is one-way and conditional; the present note does not supply its missing premise. No H=1, R=2, I=2, A=1 or external finite positive-value report is used to prove the O reduction.

## 7. Captured evidence and the retained navigation error

The new mathematical checker ran once: actual exit 0, empty stderr. It expanded only O's complete table, and separately checked four core edges, two fixed conjugations and three K-related edges. It did not expand the author's additional B/W/K exploratory inventories or certify their operation counts. The hash-first intake and fixed-source retrieval also returned actual exit 0.

Mathematical checker source SHA-256:

`acce068277392a78bca8ba6232963b9dabd2125597aae7de6fb7e2d86fb6e4df`

Stdout SHA-256:

`2b982d57819dc0d20a52b57713b768bc89146efe4c37348ef7a9b73a831958b6`

Empty stderr SHA-256:

`e3b0c44298fc1c149afbf4c8996fb92427ae41e4649b934ca495991b7852b855`

Detailed evidence: [EVIDENCE_O_TWO.json](EVIDENCE_O_TWO.json), SHA-256:

`4ead7335765131332e3d5f1e8b365cd8bec1d2fa97f98939664baf42089b3ece`

A separate read-only source-navigation command had an invalid `rg` regular expression. The following `sed` in the same shell command succeeded, so the observed **outer** exit was 0; the failed `rg` subcommand's individual exit was not captured. This is preserved honestly in [NAVIGATION_FAILURE.json](NAVIGATION_FAILURE.json), with the actual error and command. It is not counted as a successful search, assigned an invented subcommand exit, or erased. The correct bound Section 2.4 was then read by explicit line range. No mathematical source, proof or checker was changed because of that navigation error, and no mathematical check failed.

## 8. Severity and stopping point

**P0/P1:** no missing move, hidden domain collision, bad printed DFA identity, wrong conjugation, invalid endpoint call, incorrect local reply, circular or nondecreasing induction, pointwise/global quantifier confusion, or unqualified O=2/K theorem found.

**P2:** author execution history, B/W exploratory counts and the coauthor K inventory are outside this mathematical verdict. The source-navigation error has the explicit subcommand-exit capture limitation just described. Publication assembly, new navigation and external finite-report reproducibility are not certified here.

No SG evaluator, recursive SG/game-tree computation, parameter scan, old mathematical program/test/certificate, CI request or repository modification occurred. Revision 1 needs no mathematical correction within the accepted scope. O=2 at d>=3, its nine global noncentral obligations and the original-D4 no-two goal remain unproved.
