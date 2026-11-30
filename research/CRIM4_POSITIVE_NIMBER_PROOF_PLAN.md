# CRIM Conjecture 4: positive-nimber proof plan after the unrestricted P/N reduction

**Status:** research plan, not a proof.  
**Source:** Bašić–Gottlieb–Krnc, arXiv:2606.16828v1, Conjecture 4.  
**Prerequisite now proved:** [unrestricted family P/N classification](https://github.com/hang4309/open-math-research/blob/main/research/CRIM4_AUTOMATON_FAMILY_REDUCTION.md), obtained by applying Raghav's public 17-state automaton.

## 1. Exact remaining Grundy targets

The automaton gives the zero branch for every parameter tuple. The finite SG data suggest these complementary branches have SG exactly 2 once the small exceptional boundary is passed:

| Family | SG 0 (proved, all parameters) | Candidate SG 2 branch |
|---|---|---|
| `Z_L(u,v,w)`, `u>=1` | `u,w` opposite parity | `u,w` same parity, `u+v+w>=6` |
| `Z_R(u,v,w)` | `u,w` same parity | `u,w` opposite parity, `u+v+w>=5` |
| `D(a,b,c)` | `a,c` same parity | `a,c` opposite parity, `a+b+c>=5` |
| `T(a,b)` | `a,b` opposite parity | `a,b` same parity, `a+b>=6` |

The one-domino family `P(a,b)` has no SG-zero positions. Its finite-data candidate values are recorded in [CRIM4_ONE_DOMINO_OPTIONS.md](CRIM4_ONE_DOMINO_OPTIONS.md): odd totals have SG 3 for totals 1 and 3, then SG 3 when `a>b` and SG 1 when `a<b`; even totals have the small exceptions at 0, 2, 4, and the diagonal total 6, then the off-diagonal 1/3 split and diagonal 4 for even totals at least 8.

These are conjectural positive-nimber formulas. The automaton proves only the zero/nonzero split.

## 2. The exact mex obligations

For any proposed SG-2 family position `X`, the proof must establish:

1. **A zero option:** exhibit a legal move to a P-position. The automaton now classifies P/N for all members of the child families, so this part can be searched symbolically by parameter parity.
2. **A one option:** exhibit a legal move to a position already proved to have SG 1. The candidate may be a one-domino `P`-position or a new auxiliary shape; it must not be inferred from finite data.
3. **No two option:** for every legal move `X -> Y`, prove `G(Y) != 2`. A sufficient certificate is either (a) `Y` is P, or (b) `Y` has a legal move to a position of SG 2. This is the central response-pairing obligation.

For proposed SG-1 positions `X`, prove that they have a zero option and that no option has SG 1. A sufficient exclusion certificate for each child `Y` is either `Y` is P, or `Y` has an option of SG 1. Keep these two certificate types separate; a P/N classification alone cannot exclude positive nimbers.

## 3. Where the current option taxonomy leads

For `P(a,b)=(1^a,2,1^b)`, the exhaustive move list in [CRIM4_ONE_DOMINO_OPTIONS.md](CRIM4_ONE_DOMINO_OPTIONS.md) produces:
- zero-containing `Z_L/Z_R` positions from decrementing an internal 1;
- two-domino `D` positions from merging adjacent 1s;
- three-increment `T` positions from merging the central 2 with a neighboring 1;
- one-domino positions of smaller total from end moves;
- an odd staircase from decrementing the central 2.

The unrestricted P/N theorem now determines exactly which of these options are zero. This removes the old need to split the proof by total parity just to locate P-options.

For `Z_L,Z_R,D,T`, however, a move can create an additional zero, an additional 2, or a larger increment (4 or more). The current four-family list is therefore not closed under all options. A proof cannot simply assume the four candidate formulas recursively. It needs either:
- a finite set of auxiliary shape families closed under a chosen response map; or
- a direct pairing that sends every non-P child to a known SG-2 position; or
- a stronger invariant that controls the mex without classifying every child individually.

## 4. Immediate research task

Build a symbolic **mex-witness matrix** for the four candidate SG-2 branches:
- rows: parity classes of the family parameters and boundary cases where a parameter is 0 or 1;
- columns: zero-option witness, one-option witness, and the response map excluding SG 2;
- each witness: an explicit move index and the resulting composition, with its SG claim supported by an earlier lemma.

Start with `T(a,b)` because it has one exceptional increment and its option taxonomy is shortest. Then attack `Z_L/Z_R`, followed by `D`. Do not add a family formula to the proved section until the three mex obligations are closed for every parameter value in its stated range.

## 5. First attack: the T(a,b) family

The exhaustive move taxonomy and current finite mex-mask evidence are recorded in [CRIM4_T_FAMILY_OPTION_AUDIT.md](CRIM4_T_FAMILY_OPTION_AUDIT.md). The key unresolved point is still the infinite no-SG-2 response map.


Take `a+b=m` even with `m>=6`, so the candidate is `G(T(a,b))=2`.

**Zero option is now explicit.** If `b>0`, delete the last increment to reach `T(a,b-1)`, whose two outer lengths have opposite parity; the unrestricted P/N automaton says it is P. If `b=0`, then `a=m` is even and deleting the final increment `3` leaves the even staircase `S_a`, which is P by the source theorem.

**Candidate one-option is explicit but not yet proved.** Finite recursion suggests the following child always has SG 1:
- If `a>b`, decrement the `1` immediately to the left of `3`, giving `(1^(a-1),0,3,1^b)`.
- If `a<=b`, decrement the second `1` to the right of `3`, giving `(1^a,3,1,0,1^(b-2))`.

The C and independent Python checks now include this proposed witness and verify its local mex mask (an option of SG 0, no option of SG 1). C checked all 40 splits with even totals 6, 8, 10, and 12 in [run 46245096213](https://github.com/hang4309/open-math-research/actions/runs/46245096213). Independent Python now checked the same 40 splits and candidate witnesses in [run 46245359361](https://github.com/hang4309/open-math-research/actions/runs/46245359361), independently finding option-value union `{0,1,3,4,5}`. This is not yet an infinite lemma.

The latest checker also verifies that the symbolic option-family list exactly matches literal deletion of each letter in the boundary word. Across 40 T positions it audited 840 categorized children: end reductions `{0}`, `P` `{1,3,4,5}`, `U_L/U_R` `{1,3}`, `V_L` `{1,3}`, `V_R` `{1,3,4,5}`, and `Q` `{3}`. Full breakdown: [CRIM4_T_FAMILY_OPTION_AUDIT.md](CRIM4_T_FAMILY_OPTION_AUDIT.md), [CI run 46246815508](https://github.com/hang4309/open-math-research/actions/runs/46246815508). These are finite observations, not general family theorems.

**Remaining T obligation:** for every legal option `Y` of `T(a,b)`, prove `G(Y)!=2`. The next search is for a uniform reply from each non-P child to a previously proved SG-2 position, or a pair of explicit options of SG 0, 1, and 2 showing `G(Y)>=3`. Do not promote the T formula until this no-two-option condition is proved.

## 6. Validation policy

- The unrestricted automaton checker [crim4_family_automaton_check.py](crim4_family_automaton_check.py) verifies only the P/N transcription; it is not an SG proof.
- The C/Python recursion is finite evidence only.
- Every symbolic response map must handle empty/zero boundary parameters explicitly.
- Formalize the final family lemmas in Lean only after the combinatorial induction is stable.


## 7. Q-family positive-Grundy module (30 November 2026)

Dedicated proof note: [CRIM4_Q_FAMILY_SYMBOLIC_REDUCTION.md](CRIM4_Q_FAMILY_SYMBOLIC_REDUCTION.md).

Target: `Q(a,b)=X_4(a,b)=(1^a,4,1^b)`, `a+b` odd and at least 5; conjectured `G(Q)=3`.

### Proved ingredients

- The odd-spike P lemma: `X_d(a,b)` is P for odd `d>=3` and odd `a+b`, by source Theorem 1 (OAE) and Theorem 2 (EAO with even Dyson rank and more than one row and column).
- The exact single-spike move taxonomy.
- The cross-axis index-matching response map for every noncentral move, with `a=0` and `b=0` boundaries.
- The Q total-five base case: all six splits have exact option-SG sets `{0,1,2}`, `{0,1,2,4}`, or `{0,1,2,4,5}`, so every split has mex 3. Checker: [crim4_q_base_case_check.py](crim4_q_base_case_check.py).
- The complete first-level option taxonomy for general Q, including the two distinct ordered double-spike families `D24,D42`.
- Applying Raghav's public 17-state DFA and its `E^k` two-step periodicity proves the SG-zero fingerprints:
  - `ZL4(p,q,r)` is P iff `p,r` have opposite parity;
  - `ZR4(p,q,r)` is P iff `p,r` have the same parity;
  - `D24(p,q,r)` and `D42(p,q,r)` are P iff `p,r` have the same parity.
  These are P/N results only.

### Stronger sufficient package for exact Q=3 (not the current narrow target)

A sufficient simultaneous positive-Grundy package is:

1. `G(X_4(u,v))=1` for even `u+v>=6`.
2. `G(X_5(u,v))=2` for even `u+v>=6`.
3. `G(ZL4),G(ZR4) in {0,2}` for even total at least 6.
4. `G(D24),G(D42) in {0,2}` for odd total at least 5.
5. For the one-sided boundary `b=0`, `G(S_a)!=3` for odd `a>=7`.

These conditions give Q options of SG 0, 1, and 2 and exclude SG 3 from every child. The stable-range formulas are conjectural, not proved. The DFA only distinguishes P from N; its rejecting states 8 and 9 do not mean SG 2.

### Critical logic correction

A reply to an SG-1 position proves only that the parent child is not SG 1. It does not exclude SG 3. The previous attempt to use the cross-axis response as a no-SG-3 certificate was withdrawn. A genuine SG-3 option or an independent exclusion certificate is required for every noncentral child.

**Status:** Q remains open. The module has an exact finite N=5 base case and a complete symbolic first-level child closure, but the positive-Grundy lemmas above are still open. Do not switch to T/U/V/D until the Q module is either proved or its obstruction is explicitly isolated. PR #5 remains Draft.

### Current Q checkpoint: the eighteen-child six-left two-right reduction

[Q Section 22](CRIM4_Q_FAMILY_SYMBOLIC_REDUCTION.md#22-six-left-two-right-complete-ledger-and-exact-residual-conditions-30-november-2026)
is the current entry. The complete eighteen-child table for X_d(6,2),
odd d>=3, closes eight parent exclusions from fixed inputs:
D1,D2,D9,M56,M67,M78,M89 and final deletion. The ten other exclusions
D3,D4,D5,D6,D7,D8,M12,M23,M34,M45 remain open. Zero and one witnesses
are already proved; no exact X5(6,2) value is asserted.

The [central reduction R2](CRIM4_Q_SIX_LEFT_V2_CENTRAL_REDUCTION_R2.md)
proves G(X_c(6,2))=1 iff G(X_c(5,2))!=1 for even c>=4, with eight
independently proved extended even SG-1 row families. The
[first-merge reduction](CRIM4_Q_SIX_LEFT_V2_FIRST_MERGE_REDUCTION.md)
proves G(2,1^4,d,1,1)=1 iff G(2,1^4,d,1)!=1 for odd d>=3.
Both are exact conditional statements, not completed parent exclusions.

**Next selected task:** attack X4(5,2)!=1 directly, or the independent
first-merge residual (2,1^4,5,1)!=1. The proposed I_d=(1^5,d,1)=1
could suffice, but its complete fourteen-child table still has eight
open exclusions of 1. It is neither an accepted input nor a compulsory
detour. The other parent obligations remain separate.

The [M45 interface ledger](CRIM4_Q_SIX_LEFT_V2_INTERFACE_REDUCTION.md)
and the central note's D8 table record their exact unresolved conditions.
Do not append two ones to the old B=2 theorem: that new tuple has an
actual SG-2 option and is not 2. Do not use the failed S2 shifted inputs,
start the I_d=1 induction at I1=S7, or call the
[Delta terminal reply](CRIM4_Q_SIX_LEFT_V2_ZERO_REPLY_OBSTRUCTION.md)
SG 1; each shortcut has a concrete contrary certificate.

The accepted X_d(6,0)=2 for odd d>=3, X_c(6,0)=1 for even c>=2,
u=4 strip, and Q(7,0)/Q(6,1) exclusions are reused unchanged.
General Q!=2, exact Q=3 and the staircase conclusion remain open.
Use only new named symbolic one-step tables, explicit replies,
finite DFA identities and source/domain checks. No SG evaluator,
recursion, game-tree expansion, parameter sweeps, old programs or CI.
The [current audit](../audit/CRIM4_Q_SIX_LEFT_TWO_RIGHT_REVIEW.md)
binds separate Reviewer and fresh-context Verifier evidence and
publication bytes. PR #5 remains Draft; do not merge, synchronize the
base or modify main.
