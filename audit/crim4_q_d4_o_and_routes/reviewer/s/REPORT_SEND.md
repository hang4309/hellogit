# Independent Reviewer verdict: the S endpoint and its first candidate

**Verdict: APPROVE the exact conditional scope below. P0: none. P1: none. P2: author execution-history certification is excluded.**

Reviewed frozen manuscript: `CRIM4_Q_D4_SEND_CONDITIONAL_REDUCTION.md`, SHA-256:

`b2761e65787497dd3c0c58d7995338abe0670c71c07603dee1ccb2622c86a2e5`

The hash was checked before reading. All nine cited fixed source files were separately retrieved and hash-checked at accepted checkpoint `629f24039300527772a9952a8ee9517f85623701`. The preceding R review had been sealed before this manuscript was opened. This review used only the frozen S mathematical text and its fixed accepted mathematical sources. It did not read the author's programs, actual outputs, manifest or any new Verifier verdict. It does not use the new O or R manuscripts as mathematical premises.

## 1. Exact accepted conclusions

All statements in this section have domain **every odd integer d>=3**. Let

\[
S_d=(1,1,0,1,1,d,1,1),\qquad P_d=(1,0,1,1,d,1,1),
\]

and retain the distinct tuples

\[
\begin{aligned}
C^S_d&=(1,1,0,1,1,d-1,1,1),\\
E^S_d&=(1,1,0,1,d+1,1,1),\\
Z^S_d&=(1,1,0,1,1,d,2),\\
Q_d&=(1,0,0,1,d,1,1),\\
J_d&=(1,0,1,1,d,0,1).
\end{aligned}
\]

The complete tables establish precisely

\[
G(S_d)=1\iff
G(P_d),G(C^S_d),G(E^S_d),G(Z^S_d)\ne1,
\]

with four separate inequalities on the right, and hence

\[
G(S_d)\ne1\iff
1\in\{G(P_d),G(C^S_d),G(E^S_d),G(Z^S_d)\}.
\]

The first candidate has the independent exact reduction

\[
G(P_d)=1\iff G(Q_d)\ne1\ \text{and}\ G(J_d)\ne1.
\]

Substituting this into the S one-witness disjunction is valid:

\[
\begin{split}
G(S_d)\ne1\iff{}&
\bigl(G(Q_d)\ne1\ \text{and}\ G(J_d)\ne1\bigr)\\
&\text{or }G(C^S_d)=1\text{ or }G(E^S_d)=1\text{ or }G(Z^S_d)=1.
\end{split}
\]

No alternative is established by this review. No exact value is assigned to S, P, Q, J, C^S, E^S or Z^S. If Q or J is one, the P table really contains options 0, 1 and 2, so the manuscript's conditional G(P)>=3 statement is also valid. It is a conditional lower bound, not an exact value.

Original D4's S no-one obligation remains open under this manuscript. No H/R conclusion or original-parent closure is added.

## 2. Exact accepted contracts and source domains

I read the source statements used in the actual positive calls:

- Old Theorem 3 has the exact class `mu meld (d,1^n,0)`, with mu OAE, odd d>=3 and odd n>=1. Meld is boundary-word concatenation. All three applications here use n=1 and the specific prefixes checked below.
- The accepted A theorem gives G(1,1,0,1,1,d,1)>=3, including d=3. It gives no exact A value and is used only to exclude one from S's drop child.
- FirstZero gives G(1,0,1,1,d,1)=2 for odd d>=3. Its actual source also records the corresponding P!=2 and J!=2 consequences; neither is a no-one conclusion.
- D6V gives G(1,0,1,0,d,1,0)=1 for odd d>=3.
- D4V2 gives G(1,0,2,d,1,0)=1 for odd d>=3.
- Theta gives G(1,0,1,1,c,0)=1 only within the source's stated even c>=4 scope. This manuscript calls it at c=d+1>=4, never at c=d-1=2.

These contracts are accepted fixed premises, not new theorem projects reopened here. Their target tuples, local operation indices and parameter substitutions agree exactly. No positive-value claim from an arbitrary OAE prefix or from DFA rejection is used.

### Three specific OAE prefixes

I reconstructed the partitions directly from the prefix increments and calculated their columns. The results match the mathematical text:

| Prefix increments | Top-to-bottom rows | Left-to-right columns | Value-one target after the exact suffix `(d,1,0)` |
|---|---|---|---|
| `(2,0,1,1)` | `(4,3,2,2)` | `(4,4,2,1)` | D=(2,0,1,1,d,1,0) |
| `(1,1,1,1)` | `(4,3,2,1)` | `(4,3,2,1)` | F=(1,1,1,1,d,1,0) |
| `(1,1)` | `(2,1)` | `(2,1)` | T=(1,1,d,1,0) |

Every odd-indexed row and column entry is even, counting rows from the top and columns from the left as required by the accepted definition. Concatenating the exact canonical prefix word with the suffix gives each displayed target, without a different prefix or suffix being silently substituted. Old Theorem 3 therefore supplies these three target values on the full odd d>=3 domain, including d=3.

## 3. Complete tables, all-domain distinctness and DFA profiles

I wrote a new independent one-step generator for only the named S and P parents, with exact affine coordinates. It lists every positive-coordinate decrement, every adjacent merge and drop. Only leading zeros are trimmed; internal and terminal zeros remain.

Every operation and every grouped row in the frozen tables matches the independent result:

| Table | Raw operations | Distinct rows | Zero rows | Remaining row classification |
|---|---:|---:|---:|---|
| S | 15 | 14 | 6 | Three literal value-one replies, one A>=3 exclusion, four unresolved candidates |
| P | 13 | 12 | 5 | Four literal value-one replies, one exact value-two child, two unresolved candidates |

The only duplicates are S M23=M34 and P M12=M23. The exact affine coordinate equations were solved for all **91 S pairs and 66 P pairs**, totaling 157. No pair of different displayed rows coincides anywhere on odd d>=3. No numerical parameter box was used.

I extracted only the literal transition tuple and the literal set argument in ACCEPTING's `frozenset(...)` assignment from the pinned DFA source using AST. No old function, module or checker was imported or executed. Initial state 0, E/N columns and accepting set `{0,1,2,4,10,14,16}` match the accepted data.

For all 26 distinct children I independently reconstructed `u E^(d+b) v` and checked the complete printed identity

\[
q=\delta(0,u),\quad r=\delta(q,E^{3+b}),\quad
\delta(r,EE)=r,\quad s=\delta(r,v).
\]

Every prefix, seed exponent, state, fixed-point equality, tail and final state agrees with the manuscript. Writing any odd d>=3 as 3+2k proves the final state uniformly. The relevant accepting states are 2 and 14; rejecting states supply no exact positive values.

At the least parameter d=3, the d-1 coordinates are exactly 2, not discarded zeros. The S central-decrement row remains an explicit unresolved candidate. The P central-decrement row is zero by its own complete-domain DFA identity. Theta is called at c=4. No unproved d=1 base, parameter induction or positive theorem below its lower bound is required.

## 4. Seven complete one-step replies

Every edge below was independently checked on its literal displayed child, including the correct local index:

| Parent row | Child | Reply | Accepted value-one target |
|---|---|---|---|
| S D8 | `(1,1,0,1,1,d,1,0)` | M12 | D=(2,0,1,1,d,1,0) by the first OAE prefix |
| S M12 | `(2,0,1,1,d,1,1)` | D7 | The same D |
| S M23/M34 | `(1,1,1,1,d,1,1)` | D7 | F=(1,1,1,1,d,1,0) by the second OAE prefix |
| P D1 | `(1,1,d,1,1)` | D5 | T=(1,1,d,1,0) by the third OAE prefix |
| P D4 | `(1,0,1,0,d,1,1)` | D7 | D6V=(1,0,1,0,d,1,0) |
| P M34 | `(1,0,2,d,1,1)` | D6 | D4V2=(1,0,2,d,1,0) |
| P M56 | `(1,0,1,1,d+1,1)` | D6 | Theta_(d+1)=(1,0,1,1,d+1,0) |

For P's first decrement, the resulting two leading zeros are both trimmed, leaving a five-coordinate child; D5 is consequently the correct final decrement. All final-decrement replies retain the new terminal zero. The three S replies and four P replies exclude one from their **sources** because their targets have value one. They do not establish any of the unresolved candidates as value one.

Separately, S drop is exactly the accepted A tuple, and P drop is exactly FirstZero of value two. J can merge either side of its final internal zero to FirstZero, proving only J!=2. These value-two and lower-bound facts are not confused with value-one replies.

## 5. Logical direction and dependency boundary

Both complete tables have actual zero options. Therefore a parent has mex one exactly when all its options avoid one. The verified classifications leave four and only four unresolved one-valued possibilities for S, and two and only two unresolved no-one conditions for P. This proves both directions of the displayed equivalences.

Negating S=1 gives an existential value-one witness among P,C^S,E^S,Z^S. Replacing the P=1 alternative by the conjunction Q!=1 and J!=1 is exact. It does not assert either conjunct. A reply to a value-one position would instead exclude the candidate from one and would not establish an S witness.

The actual P drop is two, and a zero option is already present. Thus, conditional on Q=1 or J=1, all of 0,1,2 occur and the lower bound P>=3 follows. This is consistent with the accepted P!=2 fact and still leaves P's value undecided.

The dependency direction is solely fixed accepted contracts -> exact OAE calls and two complete tables -> conditional statements. No value of a new unresolved family is an input. I checked the contextual H D1 edge to S, but did not integrate the later new O or R conclusions; that is outside this manuscript's scope. No original-parent row is closed here.

## 6. Fixed inputs and captured evidence

All source hashes matched the manuscript appendix:

| Source | SHA-256 |
|---|---|
| `CRIM4_COMPOSITION_GAME.md` | `4c2eca80442b11a3bc44334c7830ba93dbdb5440015d6912247baeb42dc7cb67` |
| `crim4_family_automaton_check.py` | `74c0a8d24c7156c167249ec96c67c6e64993e58092fefcc12da68ff5c77c3a66` |
| `CRIM4_Q_POSITIVE_AUXILIARY_LEMMAS.md` | `9e0a8aa504a3b20c3f900f8f4f246e5d5aec85c7ed8afc242ec65d561c19a415` |
| `CRIM4_Q_D4_U2_OBSTRUCTION.md` | `20bdb1929bc5549322daddb0b50dd635f9146ad43932dc1d16a172a887979975` |
| `CRIM4_Q_FIRST_ZERO_LAST_REPLY.md` | `329b955f3fbc90dc2f33ce94eb7247c523e19b9e7773f30ce3d5d3a8715ac68a` |
| `CRIM4_Q_SIX_LEFT_D6_TERMINAL_SUPPORTS.md` | `0b17e2660d89c2273a60a7b4dcda1410dc9707442ef96568c3658e851c992583` |
| `CRIM4_Q_D4_TERMINAL_SUPPORTS.md` | `4e6ac4192d119a944fd372c759c36623fffd211910c5625dd5b23393c5890031` |
| `CRIM4_Q_FIVE_LEFT_EVEN_INTERFACE.md` | `89f0e441bba2935dd9918ee396d9f893554895f968af07050fcbb0e32f3acc58` |
| `CRIM4_Q_ORIGINAL_D4_REDUCTION.md` | `e4b3f8b5a7e516e3fc0c746f97b63fd6b13ce7455e0e6d63de127651a02cc6f2` |

The newly written mathematical checker was run once, with actual exit 0 and empty stderr. The separate intake and accepted-source retrieval runs also exited 0. Captures retain exact executed sources, command arguments, stdout/stderr, actual exits and hashes. No failed new review execution occurred or was removed.

New checker source SHA-256:

`3ebc5eb58a7af246cbe4b6ec50a2fa3b8bad741ab36db323205c7ae714207e3b`

Stdout SHA-256:

`1fe7b0dc3c0faf687e403f4849a03e806c49cc2cb3a0b0294f25c53ea3d75cfd`

Empty stderr SHA-256:

`e3b0c44298fc1c149afbf4c8996fb92427ae41e4649b934ca495991b7852b855`

Detailed evidence is [EVIDENCE_SEND.json](EVIDENCE_SEND.json), SHA-256:

`a92c754a95809bda62fce0bd795163abf6fe421c92c03977d9b846218a0f034a`

## 7. Severity and remaining scope

**P0/P1:** no missing move, hidden whole-domain collision, incorrect profile, bad local reply index, false OAE premise, out-of-domain positive call, circular dependency or reversed mex implication found.

**P2:** the author's execution-history claims, including its disclosed source-navigation failure and unused exploration, were not independently audited. Actual author programs, outputs and manifest were excluded. Their descriptions in the mathematical manuscript supply no verification credit. Publication assembly, remote state and later H integration are outside this verdict.

No SG evaluation, SG recursion, recursive game-tree expansion, parameter sweep, old mathematical program/test/certificate execution, CI request or repository edit occurred. This is independent symbolic review, not a Lean formalization. The exact frozen S/P conditional manuscript needs no correction within the reviewed scope. The unresolved one-valued candidates remain unresolved.
