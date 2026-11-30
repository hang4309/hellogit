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

### Current Q checkpoint: O-D2 closed; one global noncentral O condition remains

[Q Section 36](CRIM4_Q_FAMILY_SYMBOLIC_REDUCTION.md#36-a-complete-value-two-reply-closes-the-local-o-d2-row-1-december-2026)
is the current entry. The [complete C proof](CRIM4_Q_O_D2_REPLY_TWO.md)
establishes G(1,0,1,0,0,1,d,0,1)=2 for every odd d>=3.
Its table contains 14 raw operations and ten distinct children:
drop is zero, D9 is the exact T1 value one, and each of the
other eight children has an actual value-two reply. The O-D2
child A_d=(1,0,1,0,0,1,d,1,1) has D8 to C, so exactly
O-local D2 is closed. No exact A value is claimed.

The new C value-two target is different from the old central
B_d=(1,1,1,0,0,1,d-1,1,1), historically named C in earlier
notes. The sole universal noncentral residual is O-M89:

$$V_d=(1,1,1,0,0,1,d,2),\qquad G(V_d)\ne2
\quad(d\ge3\text{ odd}).$$

For a fixed odd d>=3, the exact O criterion still has both
G(B_d)!=2 and G(V_d)!=2. At d=3 the actual B3 --D7--> O1=2
reply leaves only V3. At larger d, O_(d-2)=2 must already be
proved before the same central reply can be used. With the actual
O1 base and decreasing rank (d-1)/2, all-odd O=2 is equivalent
to the whole-domain M89 exclusion. Neither side is proved.

The [short support](CRIM4_Q_O_D2_SHORT_SUPPORT.md) proves
L_d=(1,0,0,0,0,1,d)=1 for positive odd d, starting at its
actual L1=old F4(1), and K_d=(1,0,1,0,0,1,d)=2 only at
odd d>=3. The [terminal support](CRIM4_Q_O_D2_C_TERMINAL_SUPPORTS.md)
uses L to prove J4_d=(1,0,0,0,0,1,d,0)=2, alongside
J0_d=(1,0,0,1,d,0)=2 and T1_d=(1,0,1,0,0,1,d,0,0)=1.
The separate [D3 obstruction](CRIM4_Q_O_D2_D3_REPLY_OBSTRUCTION.md)
concerns J_d=(1,0,0,0,0,1,d,2); it is not this J4 ending in
zero and is not a dependency of the main C proof.

The [even central support](CRIM4_Q_O_D2_EVEN_CENTRAL_SUPPORT.md)
proves T_c=(1,0,1,0,0,0,c,0,1)=2 for even c>=2 from the
actual T2 base, followed by induction on (c-2)/2. Its fixed
E2=(1,0,1,0,0,0,2)=2 has a separate complete proof. The
two new fixed conjugacies are
(1,0,0,0,0,0,2,0) congruent to (2,0,6)=2 and
(1,0,1,0,0,0,1,0) congruent to (2,4,2)=2. The base also
uses its Z2=1, old actual CF2 and R3(2); old S2 is a separately
accepted fixed input. It calls neither T0 nor a c>=4 theorem at
two. The main d=3 case reaches exactly T2.

The [even zero-gap support](CRIM4_Q_O_D2_EVEN_ZERO_REPLY.md)
proves P_c=(1,0,1,0,c,0,1)=2 only for even c>=4. Its
application uses c=d+1>=4. All other d+1 and c>=4 contracts
keep their stated lower bounds; no arbitrary zero shift or OAE
positive-value preservation is assumed.

The original parent remains 13/18 at odd d>=5 and 12/18 at
d=3. Its open rows are D3,D4,D5,M23,M45, plus original D7
at d=3. O=2, original D4, parent equality, general Q=3 and the
staircase formula remain unproved. Earlier O closures and completed
original-parent rows remain in place; old even A/Y/K keep c>=4.

The six frozen manuscripts contain 14 complete tables, 158 raw
operations, 102 rows summed within tables, 320 affine plus 15
fixed pair comparisons, 93 EE profiles plus nine fixed child
words, two new fixed conjugacies and 13 complete mex arguments.
The D3 candidate inventory has no exact mex; the actual T2
specialization is not counted twice. These are symbolic proof
objects, not globally unique positions or SG samples.

**Next:** stay in Q and attack the complete one-layer table of
O-M89=(1,1,1,0,0,1,d,2). Preserve the central hypothesis,
the actual O1/T2 bases, exact domains and qualified local names.
Do not reopen O-D2, O-D8 or O-M12, or repeat the failed
Kshort/W/S/R/H/L^M45 routes.

The six frozen mathematical manuscripts have completed separate
Reviewer and fresh-context Verifier acceptance. The
[O-D2 audit](../audit/CRIM4_Q_O_D2_REVIEW.md) and
[acceptance_gate.json](../audit/q_od2_reply/acceptance_gate.json) define
the exact accepted scope, with actual records in the
[evidence directory](../audit/q_od2_reply/). Author bookkeeping and
this navigation entry do not constitute independent acceptance. No SG evaluator,
recursive game tree, parameter sweep, old mathematical checker or
CI is run. Keep PR #5 Draft; no merge, main edit or baseline sync.

