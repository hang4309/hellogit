# Separate-author review of the first R55 short result

Reviewed drafter file: `../short_math/DOUBLE_ORDINARY_SHORT_DRAFT_V1.md`.
Verified SHA256: a6074cf261873e35f27a291491440c71049bd6f122c4379b957a8970ff55c6b7.
Baseline: 805145cf9ff3cce775c50da097c60a4ea063ccda.

Verdict: approved as an unbounded SHORT-DIRECTION restoration lemma on
the exact two-ordinary-C4 profile, for every even e >= 28. This is not
yet a complete source-union proof. The root reviewer did not write the
short draft; its literal control is independent code, importing no old
verification module. This is separate-author review in the same project,
not a blind review or a fresh-session formal verification.

## Analytic checks

The produced normalization includes both actual C4s and the long circle:
A=(11e-8)/(6(e-1)). An affected short source has one core Q vertex and
exactly one ordinary matching pair. The original matching cross count
r=2m-4 and zero double-absent correction give complete K=W=(m+4)/(3A).
All satellite channels are zero. Only the ordinary matching pair can
be borrowed into a pool; all four legal outcomes are actual distinct
targets with the same recovered support. Thus one source has one loss
at most 4/[4(m+4)], independent of pool labels.

The canonical endpoint pair is a function of the complete source. Its
four outputs are legal and retain an ordinary matching pair, excluding
all original R25 pools. At a physical receiver the mixed C4's unique
core block recovers exactly two reverse modified directions. Inverting
the other ordinary C4 introduces a second ordinary matching pair; those
rows cannot have any R25 pool and cannot supply another repair account.

The receiver's complete short table has 4 structurally missing slots,
2 legal slots with original K<1, 2 changed qualified slots and 8 unchanged
qualified slots through the other actual C4. In particular its exact
short baseline is 1/[2(m+4)]+2/(m+5). Its total ledger retains every
actual long inverse as well. The single 4w4 missing reserve covers both
reverse arrivals, whose total is at most 2w4. All arithmetic, including
the original rejection K=max(0,8-m)/(3A)<1, follows from the displayed
cross-pattern counts and m>=3. No full-column capacity is issued twice.

The literal T10 construction covers n=e+33 vertices for every even
e>=28. All four pools have original h=1 and positive old occupation,
so their actual rho is 1, not just bounded by 1. Each old direction
therefore loses exactly 1/7 and each physical exit receives exactly
1/14 from its two reverse directions.

## Independent executable check

Command actually run successfully from the repository root:

    python3 audit/narayanan01/round55/root_review/independent_control.py --output audit/narayanan01/round55/root_review/named_e28_attempt01

Source SHA256: 1c7884e245d6d925ca448a276611c5815ccd68078fd8087e0ab1fea905f7a9cb.
The control independently constructs the graph, all actual forward
outputs, every original K and full W, all 72 formal inverse directions
per receiving column, every active pool withdrawal and every arrival.
The complete data are in `named_e28_attempt01/full_ledgers.json`.

At e=28, n=61 and q=29, the old short K=W=63/50, f=1/28 and loss=1/7.
All four physical short exits have exact complete values

    H=42621229253/95257124760,
    S0=7/25, SK=9/100,
    SW=86953796729/476285623800,
    Delta=1/14,
    final=49425309593/95257124760 < 1.

The control also records one genuinely positive long row and its full
receiving ledger, with both short baselines totaling 4/9. Those are
finite checks only; they do not independently certify the separate long
drafter's unbounded theorem. No finite range was extrapolated.

No P0/P1 defect was found in this short lemma. The explicit unresolved
scope is restoration of all long rows and the final simultaneous union.
