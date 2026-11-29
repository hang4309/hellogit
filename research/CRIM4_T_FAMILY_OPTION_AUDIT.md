# CRIM T-family: exhaustive option taxonomy and finite mex audit

**Target:** prove `G(T(a,b))=2` for `a,b>=0`, `a+b=m` even, `m>=6`.
**Current status:** exact move taxonomy proved from the increment-game encoding; finite mex masks pass; the infinite no-SG-2 lemma is still open.

## 1. Parent family and candidate mex

`T(a,b)=(1^a,3,1^b)`. Its boundary word is `(EN)^a EEEN (EN)^b`.

The unrestricted P/N automaton gives `T(x,y)` SG 0 iff `x,y` have opposite parity. Since `a,b` have the same parity, both end reductions below give P-positions:

- If `a>=1`, decrement the first increment `1`; leading zero trimming gives `T(a-1,b)`, with opposite outer parities.
- If `b>=1`, delete the last increment; this gives `T(a,b-1)`, also with opposite outer parities.
- If `b=0`, then `a=m` is even; deleting the final increment `3` gives the even staircase `S_a`, which is P by the source theorem.

Thus the SG-zero option required for mex 2 is available in every case. The candidate SG-one option is the local zero-gap construction recorded in Section 4.

## 2. Complete legal-option taxonomy

Every legal move in the increment game is exactly one of: decrement a positive increment, merge an adjacent pair, or delete the final increment. Applying those three move types to `T(a,b)` gives the following exhaustive list.

### A. Decrement moves

1. **First left `1`** (if `a>=1`): `T(a-1,b)` after leading-zero trimming. This is P by the automaton.
2. **Internal left `1`**, at position `j` with `2<=j<=a`: 
   `U_L(p,q,r)=(1^p,0,1^q,3,1^r)`, where `p=j-1>=1`, `q=a-j>=0`, `r=b`, and `p+q+r=m-1`.
3. **Central `3`**: `P(a,b)=(1^a,2,1^b)`. It is never P by the rank theorem / automaton, but its exact positive Grundy value is not yet proved in general.
4. **Right `1`**, at position `j` with `1<=j<=b`: 
   `U_R(p,q,r)=(1^p,3,1^q,0,1^r)`, where `p=a`, `q=j-1`, `r=b-j`, and `p+q+r=m-1`.

### B. Adjacent-merge moves

1. **Two adjacent left `1`s**, at `j,j+1` with `1<=j<a`: 
   `V_L(p,q,r)=(1^p,2,1^q,3,1^r)`, where `p=j-1`, `q=a-j-1`, `r=b`, and `p+q+r=m-2`.
2. **Left `1` with central `3`** (if `a>=1`): `Q(a-1,b)=(1^(a-1),4,1^b)`.
3. **Central `3` with right `1`** (if `b>=1`): `Q(a,b-1)=(1^a,4,1^(b-1))`.
4. **Two adjacent right `1`s**, at `j,j+1` with `1<=j<b`: 
   `V_R(p,q,r)=(1^p,3,1^q,2,1^r)`, where `p=a`, `q=j-1`, `r=b-j-1`, and `p+q+r=m-2`.

### C. Final-increment deletion

- If `b>=1`, deleting the last `1` gives `T(a,b-1)`, which is P by opposite outer parity.
- If `b=0`, deleting the final `3` gives `S_a`; here `a=m` is even, so this is P.

No other move types exist in the merge-and-decrement encoding, so this list is exhaustive. Empty parameter ranges simply mean the corresponding move is unavailable.

## 3. Exact mex obligations

To prove `G(T(a,b))=2`, it is necessary and sufficient to show:

- some option has SG 0: supplied by the P-options in Sections 1 and 2C;
- some option has SG 1: finite data suggest the following witness;
- no option has SG 2: **this is the unresolved obligation**.

### Candidate SG-one witness

- If `a>b`, decrement the left `1` immediately adjacent to `3`, obtaining `U_L(a-1,0,b)`.
- If `a<=b`, decrement the second `1` to the right of `3`, obtaining `U_R(a,1,b-2)`.

Both are defined in the stated range `a+b>=6` even: in the second case `b>=3`. Finite recursion finds each witness has SG 1, but a proof must show it has a P-option and no SG-one option for all parameters.

### No-SG-two obligation

Every option belongs to one of `T`-reduction, `P`, `U_L`, `U_R`, `V_L`, `V_R`, or `Q`. To rule out SG 2, prove that each such option either is P, or has a reply to a position already proved SG 2, or otherwise has a mex certificate excluding 2. The P/N automaton alone does not supply this positive-nimber information.

## 4. Finite audit

The branch C checker and independent Python recursion explicitly verify the T mex mask: every tested `T(a,b)` has options of SG 0 and 1 and no option of SG 2, and the candidate SG-one witness has SG 1 with its own mex mask checked.

- C checks all 40 splits with even totals `m=6,8,10,12` in [run 46245096213](https://github.com/hang4309/open-math-research/actions/runs/46245096213). Its T-option Grundy union is `{0,1,3,4,5}`.
- Independent Python now checks the same 40 splits through `m=12`, including all candidate SG-one witnesses, in [run 46245359361](https://github.com/hang4309/open-math-research/actions/runs/46245359361). It independently obtains the same option-value union `{0,1,3,4,5}` and reports 1,062,270 memoized states.

**Family-by-family finite breakdown.** The new independent checker also matches the symbolic option taxonomy against literal deletion of every boundary-word letter for all 40 parent splits. It records the following child-family value ranges:

| Option family | Instances | Observed SG values |
|---|---:|---|
| End reductions to `T` / staircase | 76 | `{0}` |
| `P(a,b)` after decrementing `3` | 40 | `{1,3,4,5}` |
| `U_L` | 154 | `{1,3}` |
| `U_R` | 190 | `{1,3}` |
| `V_L` | 154 | `{1,3}` |
| `V_R` | 154 | `{1,3,4,5}` |
| `Q` (single `4`) | 72 | `{3}` |

All 840 categorized child instances avoided SG 2 in this finite range. The category-specific value sets are useful proof targets, but none is yet an infinite theorem. In particular, the `P`, `U`, `V`, and `Q` rows still need independent structural proofs.

CI evidence: [run 46246815508](https://github.com/hang4309/open-math-research/actions/runs/46246815508) passed the exact taxonomy-vs-literal-deletion comparison, the 40 T mex masks, and the 40 candidate SG-one witness checks. It also rechecked the unrestricted automaton transcription through total 40.

All of these are finite checks, not an infinite proof. In particular, the observed option-value union is not a theorem about arbitrary `a,b`.
## 5. Next proof target

Do not attempt to prove the SG values of all `U/V/Q` positions indiscriminately. First seek a **response map** for each non-P child of `T`: after the first move to `Y`, exhibit a second move to a smaller member of a known SG-two family. If no such closed response exists, enlarge the family list only when a concrete move forces it. Keep the `P(a,b)` positive-nimber classification separate; it is also needed for the one-domino staircase induction.