# Independent review of the even central-child reduction

## Verdict and object binding

**APPROVE R2, with exactly the stated conditional scope.** The final
accepted object is `CRIM4_Q_SIX_LEFT_V2_CENTRAL_REDUCTION_R2.md`, SHA-256
`fea226a348761d6acffeed8a9efbbbb30c37bf187f4cb2f423194dad0c72e26a`, at fixed
accepted-source checkpoint `5275716774783ba7434176e07e4f6d64d6062fac`.

This review proves the restricted terminal supports and eight named
extensions used in the draft. The central conclusion is the equivalence

`G(X_c(6,2))=1 iff G(X_c(5,2))!=1`, for even `c>=4`.

Neither side is asserted unconditionally. The sufficient interface
`G(1^5,c+1,1)=1` is still unproved. The odd zero-gap candidate
`K_d=(1^6,d,0,1)` retains only the stated P/N inventory and conditional
reply route. No exact value of `X5(6,2)` follows.

The six actually consulted accepted sources and their exact hashes are
in `central_R2_source_manifest.json`. This is an independent reading and
new implementation. No author checker or author result was consulted;
the old DFA script was read only for literal assignments through AST.

## R1 finding, revision, and strict descent

The first handed-off object had SHA-256
`87a6b927b991a388f986a58dd428273a9e5f01991828e6ca57fc7907189e5381`.
I found one **P2 proof-description precision error** in Section 2.1:
the text said a paired contraction makes the total word shorter by
two letters. A paired column contraction can additionally trim leading
Ns. For the OAE prefix `S2`, deleting its two Es removes the prefix's
two Ns during canonicalization as well, decreasing total length by four.

The induction needs strict descent, so this defect did not invalidate
the theorem. I reported it before accepting the draft. The author saved
R2 separately, retaining R1. The only byte change says that total word
length drops by **at least** two letters and may lose additional leading
Ns. `central_R1_to_R2.diff` records the exact replacement; its hash is
`149049efed140c41eb769efc2317aa9eafad29fd80e8dfa8fd5796dbf4f7fa19`.
I independently bound both files and checked that this was the sole
change. R1 remains archived and is not the final accepted object.

The corrected argument is valid for arbitrary OAE prefix mu. The
suffix `(c,0,0)` has odd canonical length `c+3`, begins with at
least four Es, and ends with three Ns. Every suffix move is P and
retains an EE-initial suffix. The fixed OAE lemma preserves those
zeros. A paired prefix contraction gives a shorter OAE prefix and
the same c or `c+t` with nonnegative even t; it stays even and at
least four. Exactly two selected letters are removed, with possible
additional leading-N trimming, so total canonical length strictly
decreases. The fixed partner-survival lemma supplies legality. This
is a complete strong-induction proof of the specified suffix lift,
not positive-value preservation for arbitrary suffixes.

## New static execution

The reviewer-owned `check_central.py` ran once to completion with actual
**exit 0**, using the previously frozen, unchanged `static_core.py`.
It checks only the new central-draft obligations. It does not rerun the
completed parent or L-interface tables; the repeated old-parent M78
reply is reused from the earlier review.

| Artifact | SHA-256 |
|---|---|
| `check_central.py` | `b40a9d5c93c2e8967cbfb6a10cf8cbfecf8b6d1dcaf7094131a2a90d799557fa` |
| `static_core.py` | `15e36ad2524a93052e0de72f591becf7021d54198da76c8ca8e2ca9090425125` |
| `central_raw.log` | `97bb9ab44bf69917f1a1183f8fcc696c62883229c96d1f5785d14f9e8313f74c` |

`central_execution_receipt.json` records the actual command and exit;
`central_observations.json` records all 27 named inventories, every
single-move reply, domain assertion, finite DFA seed/orbit/suffix, and
1,879 complete pairwise affine collision decisions. These are exact
symbolic families, not numerical parameter tests. Some legal operations
coincide because of zero coordinates; all such coincidences are retained
as explicit groups.

The 27 inventories are the bare suffix, sixteen terminal-support
families, eight extended families, the central parent and the odd
zero-gap candidate. Counts for the key parents are:

| Family | Raw operations | Distinct children |
|---|---:|---:|
| E_T and E_J, each | 15 | 14 |
| H_c=X_c(6,2), even c>=4 | 18 | 18 |
| K_d=(1^6,d,0,1), odd d>=3 | 17 | 16 |

All new DFA assertions have finite exact orbit certificates. No
rejecting state is converted into a positive nimber.

## Terminal supports and eight extensions

The ten A/B families for V,U,R,W,R0 have only P options, each
ending in state 2. All option types are covered, including zero
merges and final deletions. Their mex is therefore one.

For A_S and B_S, the only non-P operations are D1 and M23. The
first child really decrements its leading 1 to A_R0 or B_R0;
the M23 child really merges its leading 1+4 to A_W or B_W.
Those earlier families have value one. Every other option is P,
so the complete mex is again one.

For T and J, both B and C terminal families are all-P. The draft
correctly avoids claiming that the unused `(P,c-1,1,0)` families
are all-P for these prefixes.

For the V/U/R/W/R0 extensions, exactly three operation classes are
non-P: central decrement, decrement of the first following 1, and
final deletion. Their actual replies reach the corresponding A,
B, and accepted fixed even row. The S extension has exactly two
additional non-P children, with replies to the already proved E_R0
and E_W. For each T/J extension the non-P operations are precisely
D7, M56, M67 and Drop; their targets are B_T/J, E_V/U, C_T/J,
and the accepted fixed T/J row. The new proof order is acyclic.

Every fixed positive source is used inside its exact domain. In
particular V/U/R/W/S rows allow even parameters at least zero,
T/J allow even parameters at least two, and Four's R0 row allows
even parameters at least two. All current calls are at even c>=4.
Trailing zero coordinates are retained in all literal replies.

## The central conditional mex

The complete 18-row table matches the independently constructed
affine one-step images. All pairwise collision equations have no
solution in the even `c>=4` domain. Its ten P rows are

`D2,D4,D6,D9,M12,M34,M56,M67,M78,M89`.

Seven other rows have actual value-one replies:

| Row | Reply target |
|---|---|
| D3 | E_T(c) |
| D5 | E_J(c) |
| D7 | `(1^6,c-1,1,0)` by Old's specific lift |
| D8 | `(1^6,c,0,0)` by the new restricted lift |
| M23 | E_R(c) |
| M45 | E_S(c) |
| Drop | Fixed `X_c(6,0)=1` |

D7 uses odd `c-1>=3`, OAE S6 and tail length one, exactly as
required by Old Theorem 3. Thus seventeen rows avoid one and zero
is present independently of D1. The mex equivalence follows in
both directions. If D1 is one, the data show only that the parent
is at least two. The explicit sufficient interface is reached by
a legal merge from D1 but remains a hypothesis.

The even threshold matters: application to an odd parent's central
child requires `d-1>=4`, hence odd `d>=5`. The selected `d=5`
fits. No extension to the `d=3` central child `c=2` is supplied.

## K_d, failed substitution, and conclusion

The K table is exact: 17 operations, 16 children, only M78=M89.
Its seven distinct P children and nine N children match every
stated final DFA state, including the central parameter `d-1=2`
at the least endpoint. The proposed central move reaches exactly
`(1^6,d-1,0,1)`. No value-two theorem for that target is proved
or substituted from a four-left family. In particular the new
terminal-zero one-witness does not settle its whole mex.

Final severity: **P0=0, P1=0; the R1 P2 is corrected in R2**.
Approval covers the proved supports, exact conditional central
reduction, and K inventory only. There was no SG evaluation,
recursive game-tree expansion, parameter sweep, old checker/test
execution or CI run. Publication must bind R2 by bytes/diff and
must not rerun this completed mathematical check.
