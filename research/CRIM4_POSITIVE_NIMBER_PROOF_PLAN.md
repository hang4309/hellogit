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


## 7. Q-family symbolic response reduction and Issue #6 audit (29 November 2026)

The current symbolic note is [CRIM4_Q_FAMILY_SYMBOLIC_REDUCTION.md](CRIM4_Q_FAMILY_SYMBOLIC_REDUCTION.md); the exact fixed-base checker is [crim4_q_base_case_check.py](crim4_q_base_case_check.py).

The Q note now contains:
- the single-spike partition and increment encodings;
- an exact perpendicular-response index table covering all decrement, merge, and top-row deletion cases, including (a=0), (b=0), and zero increments;
- the odd-spike SG-zero lemma, deduced from the source OAE and EAO theorems;
- a complete finite (N=5) Q base-case audit, with all six splits having option-SG sets among ({0,1,2}), ({0,1,2,4}), and ({0,1,2,4,5}), hence mex 3.

The fixed-base checker also runs a bounded transcription guard for the perpendicular-response map. Its finite range is not the proof; the index argument in the note is symbolic.

**Issue #6 from Claude Code was inspected and its findings accepted.** It correctly identified the (N=4) exceptions:
- (X_4(u,4-u)), (u=0,...,4): SG (1,1,1,2,2);
- (X_5(u,4-u)), (u=0,...,4): SG (2,2,4,1,1).

The stable-range candidate formulas must therefore start at total at least 6, not 4. The (N=5) Q cases are handled as a separate finite base case.

**Important logical correction:** a child having a reply to an SG-1 position is only thereby shown not to have SG 1; this does not exclude SG 3. The previous use of the perpendicular response for the no-SG-3 obligation is withdrawn. Q remains unproved. The remaining work is to prove the stable even-total (X_4)/(X_5) lemmas, construct a genuine SG-3 exclusion certificate for every non-central Q option, and handle the one-sided staircase boundary without assuming the staircase conjecture.

PR #5 remains Draft and must not be merged without explicit user approval.
