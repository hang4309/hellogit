# Narayanan round 15 — corrected status and withdrawn full-row flow

Date: 2026-12-02 (UTC+8). This file supersedes the invalid §3–§5 conclusion in the original round-15 version. The round-14 Hamilton-path carrier, original-Gamma qualification, and local overload remain valid. The claimed 12 private targets **per fixed D row** and the resulting 1/12 full-row flow are withdrawn.

## 1. The precise counting error

A D source has one fixed matching \(M\) on \(S\setminus\{v\}\), consisting of two S-S pairs, together with the removed consecutive R pair. The three possible matchings are three distinct D source rows, not three choices within one fixed row.

For one fixed row, selecting either of its two S-S pairs, choosing one of the two orientations of the new triangle, and releasing the even endpoint gives only
\[
2\cdot2\cdot1=4
\]
private mixed P targets. The factor 3 from the three possible matchings counts other source rows and cannot be used to inflate the degree or private target count of this row.

Consequently the asserted 12-target partition \(T(o)\), the \(1/12\)-per-target assignment, and the claimed complete clearing of the Hamilton carrier in the original round-15 §5 are invalid. This is a genuine proof gap, not a cosmetic counting issue.

## 2. Results from round 14 that remain valid

For \(e=6k\ge18\), \(F[R]=C_e\), \(F[S]=K_5\), and the ten G-cross-edges
\(s_jr_{2j-2},s_jr_{2j}\), the explicit Hamilton path, \(z_s\ge e-4\), B source with \(\Xi=0\), original qualification \(K\ge2-14/e>1\), and the post-round-8 local D overload lower bound
\[
\mathcal H_D\ge\frac{30(e-4)}{8e-6}\left(1-\frac{24}{7e-1}\right)>1
\]
are unaffected. These facts do not imply post-round-9/global infeasibility.

## 3. The single-column residual estimate remains a separate claim

The original round-15 §4 attempted to bound the external load on a mixed P target by counting all possible S/C/P inverse identities. That estimate must be re-audited independently of the invalid factor 3 in the private-target count. It is not enough to show that a target has large residual capacity; the number of such targets per *fixed source row* and the overlaps between their source sets must also be correct.

Until the orbit-by-orbit inverse inventory and current-row weights are fully checked, the statement
\[
c_Z(t)\ge e/(7e-1)
\]
is retained only as an **unverified candidate estimate**, not a proved fact. It must not be used to claim a full flow.

## 4. Corrected round-15 conclusion

- Strictly proved and inherited: the round-14 Hamilton-path carrier; its high-z bound; its original-Gamma-qualified D ancestors; its post-round-8 local overload.
- Withdrawn: 12 private P targets per fixed D row; disjointness of those 12-target sets; the \(1/12\) full-row transfer; zero external occupation after that transfer; closure of the local 44-row K5 pool for this carrier.
- Unresolved: exact \(c_Z(t)\), correct private target count, complete shared residual flow/cut, and the arbitrary-n Narayanan inequality.
- No Lean, Lake, or CI was run.

The round-16 note records the attempted repair and its remaining proof obligations.