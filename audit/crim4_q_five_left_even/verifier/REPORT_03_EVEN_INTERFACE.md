# Fresh-context Verifier — even five-left interface

## Verdict

**ACCEPT in the frozen manuscript's original scope.** With the new odd Z
theorem independently accepted in run 02, the proof establishes

G(X_c(5,1)) = G(1,1,1,1,1,c,1) = 1 for every even c >= 4.

The four H_i helpers, Theta, and A/B/C all have value 1 on their stated
even c>=4 domains. Dropping the final 1 of X_c(5,2) reaches this interface,
so X_c(5,2) != 1. No exact value of X_c(5,2) or the parent X5(6,2) is proved
by this manuscript alone. No P0, P1, or P2 defect was identified.

## Frozen object and execution

The manuscript hash matched before its body was read:

`fc1f2a5282fc91439dd2714c42fc068c653ef1637fd01a61c35007a86333f06c`

Path: `/workspace/scratch/261f044369bd/even5_interface_author/CRIM4_Q_FIVE_LEFT_EVEN_INTERFACE.md`.

The independently written `check_03_even_interface.py` was executed once.
Its actual exit code is **0**, and the unmodified raw log contains
**517 assertions, 0 failures**. The execution record preserves the command,
UTC times, core/checker hashes, and raw-log hash. No failed run occurred and
no failed result was removed. The verifier did not read or execute any
author evidence program, JSON, or log listed in the manuscript.

## Complete tables verified

| Named parent | Legal operations | Distinct children | Duplicate groups |
|---|---:|---:|---|
| H1 | 9 | 6 | M12=M23=M34; M56=drop |
| H2 | 9 | 6 | M23=M34=M45; M56=drop |
| H3 | 8 | 6 | M12=M23; M45=drop |
| H4 | 7 | 6 | M34=drop |
| Theta | 10 | 8 | M12=M23; M56=drop |
| A | 12 | 10 | M12=M23; M67=drop |
| B | 12 | 10 | M34=M45; M67=drop |
| C | 11 | 10 | M56=drop |
| E | 14 | 14 | None |

Every positive decrement, adjacent merge, and final deletion from these
explicit new parents was derived independently from the composition rules
and matched against the literal manuscript table. Every pair of results
was compared by solving all affine coordinate equalities over c=4+2h,
integer h>=0. The listed groups are exhaustive; no extra collision occurs
at c=4 or at any interior parameter.

Every displayed DFA state in the nine tables equals the state obtained
from the literal transition data through an exact finite EE orbit. Each
orbit here is a singleton after its explicit constant E offset. This covers
the entire parameter domain. The H_i parent lengths, protected children,
two first-E exceptions, and four terminal-N exception identities also
match. Every N entry is only a nonzero classification; positive SG values
come from the complete mex arguments and correctly scoped earlier inputs.

## Replies, scopes, and dependency direction

All 17 non-P child classes across the new tables have the displayed single
legal reply, with the specified local index, exactly matching a previously
established value-one tuple. In E itself the six P rows are D3, D5, M23,
M45, M56, and M67. The remaining eight have the following targets:

| E child | Literal reply | Exact value-one target |
|---|---|---|
| D1 | M56 | (1^4,c+1), fixed Four odd-row formula |
| D2 | D7 | New A_c |
| D4 | D7 | New B_c |
| D6 | D7 | New Z_(c-1) |
| D7 | M12 | (2,1,1,1,c,0), fixed FirstMerge |
| M12 | D6 | The same fixed FirstMerge value |
| M34 | D6 | New C_c |
| drop | drop | Fixed S5=1 |

The old even helper formulas are valid for even c>=2, so all present c>=4
calls lie inside them. The Four row call uses odd c+1>=5 inside its positive
odd domain. The only new external Z call is E/D6, at odd c-1>=3, including
c=4. The H_i, Theta, A/B/C derivations never call Z or E.

New dependencies are checked in the order H1,H2,H3,H4,Theta,A,B,C,E; each
reply target is available before the corresponding mex conclusion. The
previous M45 and Z mathematics was reused at its verified scope, not rerun.
The resulting E table contains 0 and omits 1 in its complete option set,
which proves mex 1. There is no induction in c and no assumption I_d=1.

## Restrictions observed

The fixed repository stayed at afe4b9966ab4cc5b2ae1cc478ef231bd405a7205.
Only fixed accepted Markdown and AST-extracted DFA literals were read.
No old script or imported old module, SG evaluator/recursion, game-tree
search, parameter sampling/sweep, test/certificate execution, CI, or other
reviewer's work was used. No repository or author file was changed.
