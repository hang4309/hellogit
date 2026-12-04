# Final R50 analytical manuscript review

Reviewer: `/root/coupling_geometry`, separate from the root manuscript
drafter, witness drafter, Lean implementer and fresh verification agents.
This report does not modify any earlier review or failed evidence.

## Verified bytes and verdict

The submitted manuscript SHA256 was recomputed before reading:

```
b5759f8eb8fc139ebfcc803886be17f46376f379426ae594c3988092b4f50504
```

That version clarified the common-row sufficient condition and added
executed control/Lean evidence without changing the already approved
graph construction or unbounded proof. A final notation correction then
defined pi=0 on zero-loss rows. Its SHA256 was recomputed before reading
the changed text:

```
3eae26b9f8ca137629dc5d886bcab2d2fc932ced81c18378af0ddc9008afd9ff
```

**APPROVED for the exact 3eae26b… manuscript bytes as an analytical
auxiliary result, including the added N=52 arithmetic and the accurately
scoped existing execution evidence.** No unresolved P0/P1 remains. The
previous literal-input errors remain explicitly documented; approval does
not erase those failed or wrong-input attempts. No main-conjecture proof
or unrestricted R36 theorem is claimed.

The earlier full mathematical audit is in `manuscript_review.md` and
applies to the retained unchanged §§2--7 proof. The present review checks
the new generic-condition wording, numerical additions and evidence scope.

## §1: combined-row sufficient condition and zero loss

The revised condition now asks for a nonempty actual legal exit set only
when ell_s>0, and explicitly extends its distribution by zero outside A_s.
For ell_s=0 it sets pi_st=0 for every target and leaves the old row
unchanged, with no A_s choice required. Thus the displayed full sum
`Delta_t=sum_s ell_s*pi_st` is defined on every row.

This correction has no hidden pool-accounting exception. Every removed
term rho_t*f_st is nonnegative. If their finite sum ell_s is zero, each
such term is zero. Leaving that row unchanged is therefore exactly the
same as applying the prescribed zero removals; the column-level formula
`H_t(1-rho_t)+h_t` still accounts for every old row. Positive-loss rows
keep the existing disjoint/legal-exit, nonnegativity and unit-distribution
hypotheses, so the full row sum remains one without an assumed
conservation equation.

The manuscript also explicitly defines x_b as the TOTAL increment from
ALL selected inverse directions of one actual physical block. Together
with actual missing-direction witnesses, the within-cluster union and
between-cluster slot disjointness, this supplies the exact R49 sufficient
condition. It neither duplicates direction claims nor assumes arbitrary
graphs satisfy the local cardinality inequality.

The intermediate b5759f8… version left the zero-row contribution to the
sum implicit; that was a P2 notation issue and is resolved in 3eae26b….

## §8: exact arithmetic recomputed independently

This reviewer used Python `Fraction` arithmetic on the manuscript's two
displayed V-pool H values, without importing the witness verifier, to
recompute all coefficients and losses. The results were then compared
with the archived scientific files. The check is recorded in
`final_numeric_binding.json`.

The two different complete loads are

```
H0=2153852006789/2502721000260,
H2=107231084551/125136050013.
```

Both exceed 1/2 and are unequal. The corresponding coefficients are

```
rho0=902491506659/2153852006789,
rho2=89326119089/214462169102.
```

With c=1/520, two pools of each pattern, and all four T coefficients
equal to one, direct recomputation gives exactly

```
ell_T=4c=1/130,
ell_V=c*(2rho0+2rho2)
     =385945526972737067545439/120099141058172788208704280,
ell_T+ell_V
     =261957014714813241522479/24019828211634557641740856.
```

All three manuscript fractions agree exactly. Both type losses are
positive. The one-row equality `1-ell+4*(ell/4)=1` and the two-direction
bound `ell/2<=3/520<4/520` were also checked exactly.

For all twelve archived columns, the reviewer recomputed
`H+S0+SK+SW=1` from their actual fraction fields. Each of the eight pools
has the displayed pure contribution `104/151>1/2`. Each of four exits
has `SK=3/260=6*(1/520)`. Adding the above ell/2 to each complete exit
H yields the exact archived final load, strictly below one in each case.
These checks retain the complete recorded H and do not copy the H of one
attachment pattern to the other.

The selected-source data agree with `r=23,D=520,K=W=1,c=1/520`.
The two compressed ledgers were actually decompressed and their records
counted: 6,240 direction-slot records and 5,528 reconstructed-row records.
This is the same fixed N=52 control; no input parameter or graph sweep
was added by this review.

## Public replay and compiler evidence binding

The public replay receipt has actual return code 0 and the six expected
scientific outputs. The reviewer independently recomputed all six
original hashes and directly compared each original file with its local
replayed counterpart. All six files are byte-for-byte identical, including
both compressed full ledgers. This is direct file comparison, not reliance
only on a `byte_identical=true` field. It is a replay of the public control,
not an independent mathematical derivation.

The root eight-target build receipt reports the actual eight research
targets and return code 0. The declaration compiler receipt is separately
successful. Its first parser gate is recorded with return code 1 and
the corrected parser gate with return code 0, matching the manuscript's
leading-@ explanation. The compiler output actually contains the four
definitions and public theorem declarations; no parser success is being
substituted for a compiler success.

The fresh verifier's source compilation record has exit 0. Its first
frozen-wrapper record has exit 1 and actual error diagnostics. The
separate proof-adapter-repair wrapper record has exit 0 and no errors.
The report and exact source/spec/wrapper hashes distinguish these
attempts, preserve theorem signatures and independent definition checks,
and restrict the passed contracts to finite algebra. The recorded eight
public/wrapper axiom closures contain only propext, Classical.choice and
Quot.sound. The manuscript correctly declines to count recovery
declarations from the failed wrapper as a successful certificate.

This reviewer bound these claims to the actual existing logs and records;
it did not rerun the Lean compiler or represent itself as the fresh Lean
verifier. The manuscript makes the same distinction between algebraic
Lean, analytical graph facts, finite diagnostic, public replay and remote
CI. Remote CI is still explicitly a separate post-publication check at
the reviewed bytes. No future CI result is assumed.

## Scope of approval

All previous all-q/all-cover conclusions retain the original K gate,
complete W, one row per actual direction and one physical-column ledger.
The new wording or numerical additions introduce no extra mathematical
coverage. The settled result is the prescribed two-active-type allocation
on the already covered +68 carrier, with an unbounded double-positive
same-row witness. Arbitrary coupled graphs, a universal legal-exit/slot
union theorem, unrestricted R36 cuts and the main Narayanan inequality
remain outside the proved scope.

Later purely factual additions about independently completed numerical
verification or real CI SHAs need their own evidence binding. This report
does not approve any unobserved execution or preapprove future altered
analytical claims.
