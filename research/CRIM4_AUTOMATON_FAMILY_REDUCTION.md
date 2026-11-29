# CRIM child-family P/N classification from the public 17-state automaton

**Purpose:** close the zero-Grundy half of all four child-family conjectures by applying an existing complete P/N classification. This is an application of prior public work, not a new automaton and not a priority claim.

**Prior result used:** Raghav's [R07 CRIM solution](https://github.com/raghavs1729/Research-Math/blob/2fbe0ded702af68698f28916cbdf5a5f3521caef/2026-11-number-theory-q-series/07-other/conj-sweep/R07-crim.md), Theorem 1, gives a 17-state DFA accepting exactly the losing positions of CRIM. Its novelty section records Zijian Zeng's earlier public boundary-word classification (29 August 2026) as prior work; Raghav's automaton is an independent proof. The [adversarial audit](https://github.com/raghavs1729/Research-Math/blob/2fbe0ded702af68698f28916cbdf5a5f3521caef/2026-11-number-theory-q-series/07-other/conj-sweep/AUDIT-2.md) checked the automaton proof and source encoding.

## 1. Boundary-word blocks

In the increment encoding, an increment `1` contributes `EN`, an increment `2` contributes `EEN`, an increment `3` contributes `EEEN`, and an increment `0` contributes `N`. Hence

```
Z_L(u,v,w) = (1^u,0,1^v,2,1^w)  ->  (EN)^u N (EN)^v EEN (EN)^w,
Z_R(u,v,w) = (1^u,2,1^v,0,1^w)  ->  (EN)^u EEN (EN)^v N (EN)^w,
D(a,b,c)   = (1^a,2,1^b,2,1^c) ->  (EN)^a EEN (EN)^b EEN (EN)^c,
T(a,b)     = (1^a,3,1^b)        ->  (EN)^a EEEN (EN)^b,
P(a,b)     = (1^a,2,1^b)        ->  (EN)^a EEN (EN)^b.
```

## 2. Only the automaton transitions needed

Let `A`, `B`, `C`, and `D` denote the state transformations induced by the words `EN`, `EEN`, `N`, and `EEEN`, respectively. The initial state is `0`. The accepting states in Raghav's table are `{0,1,2,4,10,14,16}`.

The following entries are read directly from the published 17-state transition table:

- `A^n(0)=0` for `n=0`, `3` for positive odd `n`, and `10` for positive even `n`.
- `A^n(5)=5` and `A^n(12)=12` for every `n>=0`.
- `A^n(7)=7` if `n=0`, otherwise `5`; and `A^n(13)=13` if `n=0`, otherwise `12`.
- `A^n(2)=2` for even `n` and `8` for odd `n`.
- `A^n(9)=9` for even `n` and `14` for odd `n`.
- `B(0)=5`, `B(3)=12`, `B(10)=5`, `B(5)=2`, `B(12)=9`, `B(7)=2`, and `B(13)=9`.
- `C(3)=7` and `C(10)=13`.
- `D(0)=8`, `D(10)=8`, and `D(3)=14`.

Thus the final states needed below are always among `{2,8,9,14}`; exactly `2` and `14` are accepting.

## 3. Four exact SG-zero branches

### Z_L: zero iff the middle gap is odd

Assume `u>=1` and `u+v+w` is even. The word is `A^u C A^v B A^w`.

- If `u` is odd, the state after `A^u C` is `7`; after `A^v B` it is `2`, whether `v=0` or `v>0`. The final state is `2` for even `w` and `8` for odd `w`.
- If `u` is even, the state after `A^u C` is `13`; after `A^v B` it is `9`, whether `v=0` or `v>0`. The final state is `9` for even `w` and `14` for odd `w`.

The automaton therefore accepts exactly when `u,w` have opposite parity. Since `u+v+w` is even, this is equivalent to `v` being odd. Consequently

```
G(Z_L(u,v,w)) = 0  iff  v is odd,   when u+v+w is even.
```

### Z_R: zero iff the middle gap is even

Assume `u+v+w` is even. The word is `A^u B A^v C A^w`.

- If `u` is even (including `u=0`), the state after `A^u B` is `5`; `A^v` fixes `5`, and `C` sends it to `2`. The final state is accepting exactly when `w` is even.
- If `u` is odd, the state after `A^u B` is `12`; `A^v` fixes `12`, and `C` sends it to `9`. The final state is accepting exactly when `w` is odd.

The automaton accepts exactly when `u,w` have the same parity. Since the total `u+v+w` is even, this is equivalent to `v` being even. Consequently

```
G(Z_R(u,v,w)) = 0  iff  v is even,   when u+v+w is even.
```

This settles the previously open `Z_R` P-position case with odd outer lengths and positive even middle gap as well as the even-outer case.

### D: zero iff the middle gap is odd

Assume `a+b+c` is odd. The word is `A^a B A^b B A^c`.

- If `a` is even (including zero), the state after `A^a B A^b B` is `2`; the final state is accepting exactly when `c` is even.
- If `a` is odd, the state after `A^a B A^b B` is `9`; the final state is accepting exactly when `c` is odd.

The automaton accepts exactly when `a,c` have the same parity. Since `a+b+c` is odd, this is equivalent to `b` being odd. Consequently

```
G(D(a,b,c)) = 0  iff  b is odd,   when a+b+c is odd.
```

This proves the SG-zero branch for all parameter triples, not merely the endpoint `D(0,b,0)`.

### T: zero iff the total is odd

The word is `A^a D A^b`.

- If `a` is even, the state after `A^a D` is `8`; the final state is `2` for odd `b` and `8` for even `b`.
- If `a` is odd, the state after `A^a D` is `14`; the final state is `14` for even `b` and `9` for odd `b`.

The automaton accepts exactly when `a,b` have opposite parity. Consequently

```
G(T(a,b)) = 0  iff  a+b is odd.
```

## 4. P(a,b) is never a P-position

The word of `P(a,b)` is `A^a B A^b`. If `a` is even, `A^a B` sends the initial state to `5`; if `a` is odd, it sends it to `12`. Both states are fixed by `A`, and neither is accepting. Therefore

```
G(P(a,b)) != 0  for all a,b>=0.
```

This also follows from the source's rank theorem: `P(a,b)` has rank one, while every losing CRIM position has even rank. The transition calculation gives the exact automaton witness.

## 5. State fingerprints of the four families

The calculation gives a little more than the accepting/rejecting bit. Under the same total-parity hypotheses, the final automaton state is:

| Family | Parameter parity | Final state |
|---|---|---:|
| `Z_L` | `u` odd, `w` even | 2 |
| `Z_L` | `u` odd, `w` odd | 8 |
| `Z_L` | `u` even, `w` even | 9 |
| `Z_L` | `u` even, `w` odd | 14 |
| `Z_R` | `u` even, `w` even | 2 |
| `Z_R` | `u` even, `w` odd | 8 |
| `Z_R` | `u` odd, `w` even | 9 |
| `Z_R` | `u` odd, `w` odd | 14 |
| `D` | `a` even, `c` even | 2 |
| `D` | `a` even, `c` odd | 8 |
| `D` | `a` odd, `c` even | 9 |
| `D` | `a` odd, `c` odd | 14 |
| `T` | `a` even, `b` even | 8 |
| `T` | `a` even, `b` odd | 2 |
| `T` | `a` odd, `b` even | 14 |
| `T` | `a` odd, `b` odd | 9 |

Thus the conjectured SG-zero branches land in accepting states 2 or 14, while every complementary branch lands in rejecting states 8 or 9. This is a useful fingerprint for the next proof search, **not** an interpretation of states 8 and 9 as Grundy value 2: outside these four restricted word families, those states contain positions with several different Grundy values.
## 6. What this does and does not prove

The automaton proves the complete SG-zero branch of all four child-family patterns:

| Family | Parameter range | Exact SG-zero condition |
|---|---|---|
| `Z_L(u,v,w)` | `u>=1`, `u+v+w` even | `v` odd |
| `Z_R(u,v,w)` | `u+v+w` even | `v` even |
| `D(a,b,c)` | `a+b+c` odd | `b` odd |
| `T(a,b)` | all `a,b>=0` | `a+b` odd |

It also proves that no `P(a,b)` position has SG zero. These are P/N statements only. The automaton does **not** distinguish Grundy values 1, 2, 3, 4, or 5. In particular, it does not prove that the complementary nonzero branches of `Z_L`, `Z_R`, `D`, and `T` have SG exactly 2, nor the off-diagonal SG 1/3 and diagonal SG 4/5 formula for even-sum `P`.

**Finite transcription audit:** the branch script [crim4_family_automaton_check.py](https://github.com/hang4309/open-math-research/blob/crim4-staircase-sg-20261129/research/crim4_family_automaton_check.py) checks the automaton-table transcription against the four family formulas through total 40. [CI run 46212083008](https://github.com/hang4309/open-math-research/actions/runs/46212083008) passed: 5,937 `Z_L`, 6,369 `Z_R`, 5,937 `D`, 861 `T`, and 861 `P` parameter tuples (19,965 total). This is a finite consistency check; the infinite claims above follow from the symbolic transition calculation and the cited automaton theorem.

**Research consequence:** the four-family induction is now reduced to positive-nimber control. The missing work is to prove the exact mex sets on the nonzero branches and the exact SG values of the even-sum `P` positions. No infinite proof of CRIM Conjecture 4 is claimed.