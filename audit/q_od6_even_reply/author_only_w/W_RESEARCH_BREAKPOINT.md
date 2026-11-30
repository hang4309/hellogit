# Author-only breakpoint: the local U-D8 candidate

This is an unfinished research note, not an independently accepted theorem.
Fixed repository input: 72d33fcc7e748547fafff40c010b604be76cd7a2.
It is separate from the frozen P/J manuscript in this directory.

For odd d>=3 put U=(1,1,1,0,0,0,d,1,1) and
W=(1,1,1,0,0,0,d,0,1)=U-D8. All operation indices are local.

## 1. Complete W inventory

Five positive decrements, eight adjacent merges, and drop give
14 operations and 10 distinct children.

| Operation | Child | DFA state | Information established or proposed below |
|---|---|---:|---|
| D1 | (1,1,0,0,0,d,0,1) | 14 | P |
| D2 | (1,0,1,0,0,0,d,0,1) | 5 | Drop to Qa=2 below |
| D3 | (1,1,0,0,0,0,d,0,1) | 5 | Drop to old R^O3=(1,1,0^4,d,0)=2 |
| D7 | (1,1,1,0,0,0,d-1,0,1) | 5 | OPEN at d=3; for d>=5 its last merge reaches K_(d-1)=(1^3,0^3,d-1,1), which root is separately investigating at even parameter>=4 |
| D9 | W00=(1,1,1,0,0,0,d,0,0) | 5 | Author proof of value one below, requires frozen companion G(1,0^3,d,0,0)=1 |
| M12 | (2,1,0,0,0,d,0,1) | 5 | Drop to Qb=2 below |
| M23 | (1,2,0,0,0,d,0,1) | 12 | M67 or M78 reaches new M_d=(1,2,0^3,d,1)=2 in frozen K6 obstruction draft |
| M34,M45,M56,M67 | (1,1,1,0,0,d,0,1) | 12 | OPEN no-two row |
| M78,M89 | K6_d=(1,1,1,0,0,0,d,1) | 5 | Not two by frozen K6 obstruction draft |
| drop | (1,1,1,0,0,0,d,0) | 2 | P |

The exact tuple constants were independently enumerated as a fresh author
one-layer calculation; this is not independent review of the proof.
The stable profiles all use the seed d=3 and an exact EE fixed point,
so the DFA labels are uniform on odd d>=3. No SG values were computed.

## 2. Two new direct terminal-zero supports

Qa=(1,0,1,0,0,0,d,0) has 11 raw moves / 6 distinct children:

| Operation | Child | State | Reason for no-two |
|---|---|---:|---|
| D1 | (1,0,0,0,d,0) | 2 | 0 |
| D3 | (1,0,0,0,0,0,d,0) | 2 | 0 |
| D7 | (1,0,1,0,0,0,d-1,0) | 2 | 0 |
| M12,M23 | (1,1,0,0,0,d,0) | 9 | Old N=1, Cgap §5(8) |
| M34,M45,M56,M67 | (1,0,1,0,0,d,0) | 2 | 0 |
| M78,drop | (1,0,1,0,0,0,d) | 8 | M12 reaches old L_d=(1,1,0^3,d)=2 |

Thus Qa=2 by complete mex, under the old accepted N/L contracts.
There is no new induction and no positive parameter below d>=3.

Qb=(2,1,0,0,0,d,0) has 10 raw moves / 6 distinct children:

| Operation | Child | State | Value |
|---|---|---:|---:|
| D1 | (1,1,0,0,0,d,0) | 9 | Old N=1 |
| D2 | (2,0,0,0,0,d,0) | 2 | 0 |
| D6 | (2,1,0,0,0,d-1,0) | 2 | 0 |
| M12 | (3,0,0,0,d,0) | 2 | 0 |
| M23,M34,M45,M56 | (2,1,0,0,d,0) | 2 | 0 |
| M67,drop | (2,1,0,0,0,d) | 8 | Old V=1, Short-K obstruction odd parameter>=3 |

Thus Qb=2 directly. The Old V statement is in
CRIM4_Q_D4_SHORT_K_OBSTRUCTION.md and was published before this turn.

## 3. Author proof of W00=1, with a precisely missing companion seal

The only new companion premise is

  B3_d=(1,0,0,0,d,0,0)=1, odd d>=3.

Agent recover_od3 is proving this in its finite zero-block chain.
The proof and hash must be read and accepted before the present
consequence is promoted. It must not be confused with F3(d) ending in 1.

First R=(2,1,0,0,d,0,0) has six distinct children, all P:

| Operation | Child | State |
|---|---|---:|
| D1 | (1,1,0,0,d,0,0) | 2 |
| D2 | (2,0,0,0,d,0,0) | 2 |
| D5 | (2,1,0,0,d-1,0,0) | 2 |
| M12 | (3,0,0,d,0,0) | 2 |
| M23,M34,M45 | (2,1,0,d,0,0) | 2 |
| M56,M67,drop | (2,1,0,0,d,0) | 2 |

The full 10-operation table gives R=1 with no boundary exception at d=3.

Second H=(3,0,0,0,d,0,0) has a canonical word beginning EEE and
ending NNN of total length d+10, odd. Therefore H=1 by the accepted
protected-ends Corollary 1.1 of Positive Auxiliary Lemmas.

The complete W00 table has 13 raw moves / 8 distinct children:

| Operation | Child | State | Why not one |
|---|---|---:|---|
| D1 | (1,1,0,0,0,d,0,0) | 12 | D1 trims to companion B3_d=1 |
| D2 | (1,0,1,0,0,0,d,0,0) | 2 | 0 |
| D3 | (1,1,0,0,0,0,d,0,0) | 2 | 0 |
| D7 | (1,1,1,0,0,0,d-1,0,0) | 2 | 0 |
| M12 | (2,1,0,0,0,d,0,0) | 2 | 0 |
| M23 | (1,2,0,0,0,d,0,0) | 9 | M12 reaches H=1 |
| M34,M45,M56,M67 | (1,1,1,0,0,d,0,0) | 9 | M12 reaches R=1 |
| M78,M89,drop | (1,1,1,0,0,0,d,0) | 2 | 0 |

This supplies zero and excludes one everywhere, so W00=1 follows
conditionally on the exact B3 companion. No central W00 induction is
used because its central child is P directly.

## 4. Exact remaining gap

Even with the preceding supports independently accepted, W=2 still
requires no-two for the central D7 child and the merged-zero child
(1,1,1,0,0,d,0,1). For d>=5 the central child would have a one-step
reply to root's proposed even K theorem at c=d-1>=4; the c=2 case
at d=3 cannot use that theorem. No exact W value is currently proved.

A tempting response from the merged-zero child is to merge its last
zero and 1, yielding (1,1,1,0,0,d,1). Existing
CRIM4_Q_SIX_LEFT_D6_ODD_SUPPORT.md shows only that this tuple is not
one, by M12 to (2,1,0,0,d,1)=1. It does not prove the tuple is two.
Its actual d=1 endpoint is conjugate to (1,1,3,1,1), so a value-two
d=1 induction base must not be presumed.

No change to any current O residual count follows from this unfinished
W branch. The independently reviewable P/J obstruction is in the
separate frozen manuscript, not in this scratch breakpoint.
