# Independent Reviewer verdict: the R one-witness reduction

**Verdict: APPROVE the exact replies and conditional equivalences below. P0: none. P1: none. P2: author execution-history certification is excluded.**

Reviewed frozen manuscript: `CRIM4_Q_D4_R_ONE_WITNESS_REDUCTION.md`, SHA-256:

`31fc70bcdf3715d59ae6064bca540094f108018d278af239318b38541548ef48`

The fixed accepted checkpoint is `629f24039300527772a9952a8ee9517f85623701`. The manuscript hash was matched before reading. Five fixed source files were retrieved and hash-checked at that checkpoint before their mathematical contracts were used. The O mathematical verdict was completed and sealed before this R manuscript was read. No author program, actual output, manifest, exploratory inventory or new Verifier verdict was read.

## 1. Precise accepted scope

With the manuscript's exact original-D4 notation, the two new exclusions are

\[
G(E^R_d)\ne1\quad(d\ge3\text{ odd}),\qquad
G(C^R_d)\ne1\quad(d\ge5\text{ odd}).
\]

For odd d>=5, define

\[
W_d:\quad G(M^R_d)=1\ \text{or}\ G(T^R_d)=1.
\]

At d=3 define the different condition

\[
W_3:\quad G(C^R_3)=1\ \text{or}\ G(M^R_3)=1\ \text{or}\ G(T^R_3)=1.
\]

Then the manuscript's exact statements are correct:

\[
G(R_d)\ne1\iff W_d,
\]

and

\[
G(R_d)=2\iff\mathcal N_d\ \text{and}\ W_d,
\]

where all four independent no-two requirements remain:

\[
\mathcal N_d:\quad
G(C^R_d),G(M^R_d),G(I_d),G(E^R_d)\ne2.
\]

The notation W_d in these displays uses the two-candidate definition only for odd d>=5 and the explicit three-candidate definition at d=3. No witness is proved to equal one, and no no-two conjunct is removed.

Section 5 is valid conditional on the separately accepted O theorem:

\[
G(H_d)=1\iff G(S^{end}_d)\ne1\ \text{and}\ W_d.
\]

This is an equivalence for H=1, not an equivalence for H!=2. Neither side is established by this manuscript. No exact value of R, H, M^R, T^R or C^R_3 is accepted, and no original-parent obligation is declared closed.

## 2. Both new edges and their different domains are correct

The actual E row and its reply are

\[
E^R_d=(1,1,1,0,1,d+1,1)
\xrightarrow{D7}(1,1,1,0,1,d+1,0).
\]

The seventh coordinate is a positive 1, and the resulting terminal zero is retained. The target is exactly B_c from the accepted FiveEven note, Section 4.2, at c=d+1. That note's scope for this support is even c>=4. Writing arbitrary odd d>=3 as 3+2k gives c=4+2k, so the source theorem applies throughout the claimed domain. At d=3 the target is `(1,1,1,0,1,4,0)`, the allowed c=4 endpoint. A value-one option excludes the source from one; it does not exclude it from two.

The actual C row and its reply are

\[
C^R_d=(1,1,1,0,1,1,d-1,1)
\xrightarrow{M34}(1,1,1,1,1,d-1,1).
\]

This merges the displayed third and fourth coordinates 1 and 0. The target is exactly the accepted five-left even interface at c=d-1. Writing odd d>=5 as 5+2k gives c=4+2k, inside its even c>=4 theorem. The least accepted d=5 reaches c=4.

At d=3 the same move is legal but reaches `(1,1,1,1,1,2,1)`. The cited theorem does **not** cover c=2. The manuscript correctly assigns no value to that target and preserves C^R_3 as a possible one-witness. This boundary is necessary, and it is maintained in every subsequent equivalence.

I independently checked the two affine tuple identities and their exact domain arithmetic. This involved no extension of a prefix theorem, parameter sampling or positive-value inference from a DFA state.

## 3. The R!=1 equivalences use the required zero witness

The old complete R table is an accepted input, not a new table claim here. It has eight zero-valued rows and the six named nonzero rows A, C^R, M^R, I, E^R, T^R. In particular its D2 child `(1,0,1,0,1,1,d,1)` is zero for every odd d>=3.

For any such complete option set, zero is present. Therefore:

- If no option has value one, the mex is exactly one.
- If an option has value one, the mex cannot equal one.

Thus R=1 is equivalent to the absence of a one-valued option, and negation gives R!=1 exactly when at least one option is one. This uses both directions and does not infer mex one merely from the absence of a one option.

The old A>=3 theorem removes A from the one-witness candidates, and the accepted odd-I obstruction removes I. The new E exclusion removes E^R for every odd d>=3. The new C exclusion removes C^R only for odd d>=5. This leaves exactly M^R/T^R on the larger odd domain, and C^R_3/M^R_3/T^R_3 at the endpoint.

The older T^R reply has value two. It proves T^R!=2, which does not remove T^R from either one-witness disjunction. The manuscript keeps that distinction correctly.

## 4. The R=2 and H integrations do not overclaim

The accepted R=2 equivalence already has the four no-two obligations on C^R, M^R, I and E^R, plus a separate one-witness requirement. A!=2 and T^R!=2 were already established, and the eight zero options already supply zero.

The new facts only simplify the one-witness requirement. They do not resolve any of the four no-two obligations. In particular, an option of value one does not exclude a position from value two, and I!=1 says nothing about I!=2. All four inequalities are retained in (4a) and (4b).

The independent O review was sealed first:

- Frozen O manuscript SHA-256: `50760575ade89e4663358b1143f1291f8bf274f3b5c8b96e344b9ab88f41e206`.
- Separate Reviewer report SHA-256: `da85adc64576f0d0fc7117e2ea9582cab39bd7dcce7155e655e4784ccdfb5c50`.

That report accepts O!=1 for all odd d>=3 and the resulting old H residual with S_end and R. Its proof does not use this R manuscript. Only after sealing that report did I read the present R text.

Consequently Section 5's substitution is legitimate under its explicit O-acceptance condition. It replaces R!=1 by the appropriate one-witness disjunction and retains S_end!=1. No new S_end theorem is assumed. The separate sufficient route H -> R=2 remains distinct from the H=1 equivalence. Original D4 and the original parent remain open under this manuscript alone.

## 5. Source binding and review method

I read the exact accepted statements, source domains and relevant complete-table logic in these pinned files:

| Source | SHA-256 |
|---|---|
| `CRIM4_COMPOSITION_GAME.md` | `4c2eca80442b11a3bc44334c7830ba93dbdb5440015d6912247baeb42dc7cb67` |
| `CRIM4_Q_ORIGINAL_D4_REDUCTION.md` | `e4b3f8b5a7e516e3fc0c746f97b63fd6b13ce7455e0e6d63de127651a02cc6f2` |
| `CRIM4_Q_FIVE_LEFT_EVEN_INTERFACE.md` | `89f0e441bba2935dd9918ee396d9f893554895f968af07050fcbb0e32f3acc58` |
| `CRIM4_Q_FIVE_LEFT_ODD_TERMINAL_ZERO.md` | `6c67668167c390e86075a00db03baf96cb8e2870e65e71e51b4d558eaa7f70b3` |
| `CRIM4_Q_D4_U2_OBSTRUCTION.md` | `20bdb1929bc5549322daddb0b50dd635f9146ad43932dc1d16a172a887979975` |

The old mathematical contracts were not re-proved, and the old full R table was not reconstructed or re-executed. A new narrow record checked the two literal edges, the distinct affine lower bounds, the retained d=3 target, the witness-set substitutions and the preserved four-condition no-two conjunction. The mathematical justification for the mex and conditional equivalences is given explicitly above; the executable bookkeeping is not a substitute for that reasoning.

The new edge/logic program ran once, with actual exit 0 and empty stderr. The separate intake and accepted-source retrieval runs also exited 0. Captures retain exact source, command, stdout/stderr, status and hashes. No failed new review execution occurred or was removed.

Program source SHA-256:

`aa48df8d614342a51a8950db16f463d23423c7c79be179a1a5ec34b510d9c2a2`

Stdout SHA-256:

`1431f727b6919a9ed54c25c91553e3b0cb6a7de781be9388532420accc3c0998`

Empty stderr SHA-256:

`e3b0c44298fc1c149afbf4c8996fb92427ae41e4649b934ca495991b7852b855`

Detailed evidence: [EVIDENCE_R_LOGIC.json](EVIDENCE_R_LOGIC.json), SHA-256:

`1ffcfdaa94f985c3ed82709c635801783309bf3841d9e0a693e91e2d77c5c3f5`

## 6. Severity and stopping point

**P0/P1:** no false move, incorrect source-domain call, missing d=3 exception, invalid mex direction, deleted no-two condition, circular dependency or overclaimed H/D4 conclusion found.

**P2:** the author's execution-history and exploration claims are not certified. Their actual programs, outputs and manifest were excluded from the independent reading set. Publication assembly and remote state are outside this mathematical verdict. The O integration remains scoped to its separately bound mathematical premise.

No SG evaluator, SG recursion, recursive game-tree expansion, parameter sweep, DFA computation, old mathematical program/test/certificate, CI request or repository edit was performed. No candidate value was guessed. The exact frozen R manuscript needs no correction in its stated scope; no broader search is required for this verdict.
