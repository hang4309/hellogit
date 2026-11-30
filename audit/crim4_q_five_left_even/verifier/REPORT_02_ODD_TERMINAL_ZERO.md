# Fresh-context Verifier — odd five-left terminal-zero theorem

## Verdict

**ACCEPT in the frozen manuscript's stated scope**, using the separately
accepted run-01 M45 support. For every odd integer d >= 3:

- G(2,1,1,0,d,0) = 1;
- G(1,1,1,1,1,d,0) = 1;
- G(1,1,1,1,1,d,1) != 1.

No P0, P1, or P2 defect was found. The odd I_d=1 candidate is excluded, not
used as a premise. These results alone give no exact value for L_d, T_d, an
even interface, or X_d(6,2).

## Frozen object and real execution

The main manuscript was hash-verified before reading:

`f141326d85cb4af9cffe3cbee56d89050c46fc8f7248bed1fc393ffee136d7b3`

Path: `/workspace/scratch/261f044369bd/even5_zero_author/CRIM4_Q_FIVE_LEFT_ODD_TERMINAL_ZERO.md`.

The accepted repository remains fixed at
`afe4b9966ab4cc5b2ae1cc478ef231bd405a7205`. All listed fixed-source hashes
match. Newly encountered accepted positive-value statements were read only
after their hashes matched. Their proofs and any old programs were not
rerun. The run-01 mathematical check was not rerun.

The new `check_02_odd_terminal_zero.py` was actually executed once with the
unchanged new verifier core. Actual exit code: **0**. Its retained raw log
records **150 assertions, 0 failures**. The command, UTC execution times,
core hash, checker hash, and raw-log hash are in the execution record.
There was no failed execution at this stage.

## Checks bearing on the conclusion

The new U-star table contains precisely 10 legal operations and 8 distinct
children. Full affine coordinate-equation solving finds exactly the two
claimed duplicate groups, M34=M45 and M56=drop, with no additional endpoint
or interior collision. Seven distinct children are P by full finite EE
orbit proofs; the final class is exactly the accepted (2,1,1,0,d)=2 in its
odd d>=3 domain. Its whole option set therefore excludes 1 and includes 0.

The base word of Z1 is exactly (EN)^6 N. Reversing and swapping E/N gives
EEN(EN)^5, the canonical word of the accepted K=(2,1,1,1,1,1)=1. The retained
terminal zero is essential and was checked explicitly. Z1 is not I1=S7.
No Z1 successor tree or K proof was evaluated.

The full Z_d table has exactly 13 operations and 12 distinct children; only
M67=drop coincides. All pairwise affine equations are solved on the complete
domain d=3+2h, h>=0. The six P classes have exactly the states stated in the
manuscript, including accepting state 14 for M67/drop. Every entry of the
manuscript's intermediate DFA-state table also matches the literal data and
its exact singleton EE orbit. Non-P rows were checked only as N; no positive
value was inferred from a rejecting state.

All six literal replies are legal and equal their named targets. Fixed
Four row values are valid at every positive odd parameter; V-star, H, and
odd-U are valid starting at odd d=3. The new M45 support and new U-star
support also start at d=3. The only self-reference is the D6 reply to
Z_(d-2). Its target is positive, odd, and strictly smaller; h=0 gives exactly
the separately established Z1, while h>=1 returns to the claimed d>=3
domain. No theorem whose domain starts at d=5 is called at d=3.

The complete Z option set contains 0 and omits 1, so the odd induction
proves value 1. The displayed I_d D7 edge reaches this Z_d and therefore
proves I_d != 1. This proof depends on no even-interface result.

## Independence and restrictions

Only the frozen manuscript, the separately frozen M45 manuscript already
accepted by this verifier, and fixed accepted Markdown/literal DFA data
were consulted. No author checker, JSON, log, other reviewer material, old
script, test, certificate, or CI was used. The new check is static affine
algebra and named one-step verification; it contains no SG-value routine,
SG recursion, exploratory expansion, parameter sampling, or sweep.
