# Fresh Verifier report: even-spike K and two local O closures

## Verdict

**Accept, relative to the fixed accepted repository and the independently checked terminal companion. No P0, P1 or P2 defect was found in this frozen mathematical manuscript.**

Frozen artifact: `CRIM4_Q_O_EVEN_GAP_REPLY.md`, SHA-256 `c62f4451e8ac4c433fd30b945264b3b877ffc04c55fd32c23f17a481606dcd15`. Its bytes were checked before reading. Repository input is commit `72d33fcc7e748547fafff40c010b604be76cd7a2`. All nine explicitly listed source hashes match that commit; the independent final run also required working files to equal those pinned bytes.

The accepted new conclusion is

\[
G(1,1,1,0,0,0,c,1)=2\qquad(c\ge4\text{ even}).
\]

For every odd d>=3, it proves the two actual no-two exclusions for O's local D6 and M78 children. It does not prove O=2, original D4, an additional original-parent row, or an even-K statement at c=2.

This Verifier has not read the Reviewer report, author exploration, or author checking code. No old mathematical checker, SG evaluator, recursive game tree, numeric parameter sweep or CI was executed. The code parses only literal DFA assignments from the pinned program. Positive conclusions are supplied by the mathematical arguments below, not by interpreting a rejecting DFA state as a positive nimber.

## Independently observed finite proof objects

The final portable verifier reconstructs all legal operations independently from each literal source tuple, compares the complete public table, derives boundary words from the children, and solves all pairwise affine collision equations on even c>=4.

| Family | Raw operations | Distinct rows | Pair comparisons | Variable profiles | Fixed words |
|---|---:|---:|---:|---:|---:|
| E | 10 | 6 | 15 | 5 | 1 |
| T | 7 | 6 | 15 | 5 | 1 |
| F | 7 | 4 | 6 | 4 | 0 |
| J | 10 | 8 | 28 | 8 | 0 |
| N | 10 | 6 | 15 | 6 | 0 |
| M | 11 | 8 | 28 | 8 | 0 |
| K | 13 | 10 | 45 | 10 | 0 |
| Total | 68 | 48 | 152 | 46 | 2 |

Every raw label and full child tuple matched. The declared duplicate groups are complete; no additional pair has a solution in the parity domain, including the c=4 endpoint. All 46 variable profile seeds reach an EE-fixed run state, and all prefix/run/suffix cells agree with independently derived transitions. The two fixed words are `ENNENNNN` and `EENENN`, both ending at accepting state 2. The four lower-bound zero witnesses were checked separately by their own whole-domain profiles and all end in accepting states: 2, 2, 14 and 2, in manuscript order.

All 12 lower-bound witness moves, 17 nontrivial response moves and four source/closure moves were independently checked as literal single steps. The lower-bound sources are not advertised as completely evaluated positions: only their displayed 0/1/2 options are used, which suffices for value at least 3.

## Companion premise binding and old domains

The required terminal companion is the exact frozen object with SHA-256 `55cdfee12fd9c613c4de6ef8cd02208289e789c380aac28c4bbba9ee753e4b9c`, independently accepted in this Verifier session. Its two used conclusions are:

1. C1: `(3,0,0,0,c,0)=1` for even c>=2, obtained from terminal E(d) by d=c+1.
2. C2: `(1,2,0,0,0,t,1)=2` for odd t>=1, used only at t=c-1>=3.

The substitutions were checked as affine tuple identities, not by family names. The first companion theorem is direct from all-P children; the second has its actual t=1 conjugate base and a strict odd-parameter induction. Neither uses the new even K theorem, so the dependency chain is acyclic.

The exact positive contracts were read in the fixed mathematical sources. In particular:

- Old T, Wj and the old rectangle K are restricted to odd t>=3; every occurrence uses c-1>=3.
- EvenL is restricted to even c>=4, and that bound is retained in M's zero-merge response.
- Short V's odd branch begins at 3 and is used at c+1>=5; its false t=1 extension is never invoked.
- Short R/L and Short V's even branch begin at 2 and are used only at c>=4.
- Ej, R2/R3/R4/F3/F4 admit the displayed even parameters.
- C-row, Old L and the three-two-zero row cover the positive odd c+1 parameters; their actual minimum here is 5.
- The hook applications use k=3 or k=5 and even c, giving zero because k+c is odd.

At the smallest c=4, all predecessor calls are at odd 3, direct even calls are at 4, and successor calls are at odd 5. This is a direct proof for each c>=4; it requires no c=2 base and makes no such assertion.

## Mathematical dependency audit

E's complete table contains zero and its even-short-L child of value one. Its only other potentially two-valued child has the exact M12 reply to Old L at c-1, hence avoids two. Thus E=2.

T's entire option-value set is {0,1}: its central predecessor is Old T(c-1)=1, first child N-row=1, and the remaining four rows are zero. F similarly has exactly {0,1}, using R2(c)=1 and three zero rows. Therefore T=F=2.

The four sources A^J, A^N, B^N and A^K each have the displayed three legal options of values 0,1,2. Their zero witnesses are proved by exact DFA profiles. The one- and two-valued targets are old contracts within their actual domains. Thus each source has value at least 3, sufficient to exclude two without claiming its exact value.

J has a zero drop and exact one-valued D5/D6 children supplied by Wj(c-1) and Ej(c). Its remaining children either reply to an accepted/new value-two target or equal the established A^J lower-bound source. Hence all J options avoid two and J=2.

N has a zero first-decrement child and the companion C1 child of value one. Its D2 and last rows have the established lower bounds; its central child replies to old rectangle K(c-1)=2, and its zero-merge child replies to F=2. Therefore N=2.

M has zero children. Its central predecessor is the already accepted odd C2 value two, and its final-decrement child is N=2. Every other potentially one-valued row replies in one legal step to F3(c)=1, C1=1, EvenL(c)=1 or short even L(c)=1. Thus M avoids one on every option while having zero, and M=1. The use of C2 is a prior odd theorem; it is not a circular assumption about new even M.

Finally K has zero D1/drop children and the exact M23 child M=1. Its other rows have single replies to E=2, F4(c)=2, companion C2=2, N=2, Short V_even=2 or J=2, or equal the A^K lower-bound source. The complete option set therefore includes zero and one and excludes two. This proves K=2.

## The exact two local closures

For odd d>=3, the verified chains are

\[
O_d\xrightarrow{D6}U_d=(1,1,1,0,0,0,d,1,1)
\xrightarrow{M78}K_{d+1},
\]

\[
O_d\xrightarrow{M78}V78_d=(1,1,1,0,0,1,d+1,1)
\xrightarrow{D6}K_{d+1}.
\]

The value-two replies are the second arrows, originating in U and V78. Their common target has even parameter d+1>=4. Hence U!=2 and V78!=2. These are the exact two no-two obligations in O's table; the argument does not credit either two-move chain as an option from O to K.

The fixed mathematical ledger already excludes O-D3, so removing D6 and M78 from its eight noncentral residual labels leaves exactly `D2,D8,M12,M23,M67,M89`. The separate central predecessor remains. At d=3 its no-two property is supplied by the old actual O1=2 base; at larger d the decreasing reply may only use an already established O(d-2)=2. Neither global O equality nor that whole induction is completed here.

The original X_d(6,2) ledger remains 13/18 closed for odd d>=5 and 12/18 at d=3, as explicitly stated in the fixed source Section 31.4. O's local D6 is not the original parent's D6. Odd terminal K!=2 from the companion and even K=2 here concern different parity domains and are compatible.

## Execution evidence

The result is part of the final explicit-argument execution of `verify_all.py`, which exited 0 with empty stderr. `final_run/observations.json` retains each independently generated tuple, every exact collision comparison, DFA orbit, lower-bound witness and response edge. `final_run.execution.json` records the real command, timestamps, code digest, stdout/stderr digests and observation digest. The final source and evidence digests are listed in `SHA256SUMS_FINAL.txt`.
