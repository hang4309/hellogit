#!/usr/bin/env python3
"""Independent reviewer checks; no author implementation is imported or read.

Finite arithmetic and rank attacks are diagnostic.  They do not prove an
unbounded claim.  The accompanying review audits the all-size proof separately.
No graphs are generated: exhaustive objects below are permutations on at most
seven labels, used to cross-check rank/unrank against a separate representation.
"""
import argparse
from fractions import Fraction as Q
from functools import lru_cache
from hashlib import sha256
from itertools import permutations
from math import comb, factorial
from pathlib import Path

EXPECTED = '5b3094911bfbaa6fa9a1b6720dad1a9f5815016a2831fa077a77b933cc3924cd'
parser = argparse.ArgumentParser(description=__doc__)
parser.add_argument('--draft', type=Path, help='Optional reviewed proof file; verify its frozen SHA-256 before testing the mathematical model.')
args = parser.parse_args()
if args.draft is not None:
    actual = sha256(args.draft.read_bytes()).hexdigest()
    assert actual == EXPECTED, (actual, EXPECTED)
    print('INPUT_SHA256', actual)
else:
    print('INPUT_SHA256 not checked: self-contained model; use --draft PATH to verify the reviewed proof file.')
print('Method: exact rationals, independent cycle-type counts, permutation-map oracle, recursive ranks.')


def poly_add(a, b):
    n = max(len(a), len(b))
    result = [(a[i] if i < len(a) else 0) + (b[i] if i < len(b) else 0) for i in range(n)]
    while len(result) > 1 and result[-1] == 0:
        result.pop()
    return result


def poly_scale(a, x):
    return [v * x for v in a]


def poly_mul(a, b, limit=None):
    n = len(a) + len(b) - 1
    if limit is not None:
        n = min(n, limit + 1)
    out = [Q(0) for _ in range(n)]
    for i, x in enumerate(a):
        for j, y in enumerate(b[:max(0, n-i)]):
            out[i+j] += x * y
    return out


# Symbolic polynomial numerator checks for the factorization of Delta D.
x2minus2 = [-2, 2]
fourx2minus1 = [-1, 0, 4]
anum = [1, -2, 4]
two_x_minus3, two_x_plus1 = [-3, 2], [1, 2]
coeff_identity = poly_add(poly_add(fourx2minus1, poly_scale(x2minus2, -1)), poly_scale(anum, -1))
constant_identity = poly_add(
    poly_add(poly_mul(x2minus2, two_x_plus1), poly_mul([0, 2], poly_mul(x2minus2, two_x_minus3))),
    poly_scale(poly_add(poly_mul(anum, two_x_minus3), two_x_plus1), -1))
bound_gap = poly_add(anum, poly_scale(poly_mul(two_x_plus1, two_x_minus3), -1))
assert coeff_identity == [0] and constant_identity == [0]
assert bound_gap == [4, 2]
print('SYMBOLIC_NUMERATORS delta-r=0 delta-constant=0 threshold-cross-product=2*k+4')


# Build series by multiplication from the individual cycle series, rather than
# from the draft's normalized recurrence.
DEGREE = 65
E = [Q(comb(j, j//2), 2**j) if j % 2 == 0 else Q(0) for j in range(DEGREE+1)]
O = [Q(1, j) if j >= 3 and j % 2 else Q(0) for j in range(DEGREE+1)]
F = [E]
for r in range(1, DEGREE//3 + 1):
    F.append(poly_scale(poly_mul(F[-1], O, DEGREE), Q(1, r)))


def coeff(r, degree):
    if r < 0 or degree < 0 or r >= len(F):
        return Q(0)
    return F[r][degree]


for r in range(len(F)):
    for j in range(DEGREE):
        left = (j+1) * coeff(r, j+1) - (j-1) * coeff(r, j-1)
        right = coeff(r, j-1) + coeff(r-1, j-2)
        assert left == right, ('differential identity', r, j, left, right)
print(f'FORMAL_SERIES_CHECK differential identity: r=0..{len(F)-1}, coefficient degrees=0..{DEGREE-1}')

last_D = None
rows = []
for k in range((DEGREE-1)//2 + 1):
    a, b, c = coeff(0, 2*k), coeff(1, 2*k+1), coeff(2, 2*k)
    rk, tk = b/a, c/a
    dk = 1 + tk - rk
    assert dk > 0, ('capacity', k, dk)
    if k:
        rprev = coeff(1, 2*k-1) / coeff(0, 2*k-2)
        assert rk == Q(4*k*k*rprev + 2*k, 4*k*k-1)
        assert rk - rprev > Q(1, 2*k), ('harmonic lower bound', k)
    if k >= 2:
        tprev = coeff(2, 2*k-2) / coeff(0, 2*k-2)
        rprev2 = coeff(1, 2*k-3) / coeff(0, 2*k-4)
        assert tk-tprev == Q((2*k-2)*rprev2, (2*k-1)*(2*k-3))
        assert tk-tprev == rprev/Q(2*k-2) - Q(1, (2*k-1)*(2*k-3))
        ak = Q(4*k*k-2*k+1, (2*k-2)*(4*k*k-1))
        hk = 1 + Q(2*k+1, (2*k-3)*(4*k*k-2*k+1))
        assert dk-last_D == ak*(rprev-hk)
        if k >= 4:
            assert hk <= 1 + Q(1, (2*k-3)**2) <= Q(26,25)
            assert rprev >= Q(206,175) > hk
            assert dk > last_D
    last_D = dk
    if k <= 7:
        rows.append((k, rk, tk, dk))
print('NORMALIZED_VALUES k | r_k | t_k | D_k')
for row in rows:
    print(' | '.join(map(str, row)))
print('RECURRENCE_CHECK exact series versus normalized recurrences, k=0..32; D_k>0, and D_k>D_(k-1) for k=4..32')


@lru_cache(None)
def cycle_count(t, r):
    if t < 0 or r < 0:
        return 0
    if t == 0:
        return int(r == 0)
    if 3*r > t:
        return 0
    return sum(factorial(t-1)//factorial(t-length) * cycle_count(t-length, r-length%2)
               for length in range(2, t+1))


def cycle_type_oracle(n):
    """Enumerate integer cycle multiplicities, not first-cycle decompositions."""
    out = [0] * (n//3+1)
    def visit(length, remaining, odd_count, denominator):
        if remaining == 0:
            quotient, residue = divmod(factorial(n), denominator)
            assert residue == 0
            out[odd_count] += quotient
            return
        if length > remaining:
            return
        for multiplicity in range(remaining//length+1):
            visit(length+1, remaining-multiplicity*length,
                  odd_count + multiplicity*(length%2),
                  denominator * length**multiplicity * factorial(multiplicity))
    visit(2, n, 0, 1)
    return out


for n in range(23):
    independently_counted = cycle_type_oracle(n)
    for r in range(n//3+1):
        cr = cycle_count(n, r)
        assert cr == independently_counted[r] == factorial(n)*coeff(r, n), (n,r,cr)
print('COUNT_ORACLES agree for n=0..22 and every possible odd-cycle count: cycle types, EGF, first-cycle recurrence')


def derangement(n):
    if n == 0:
        return 1
    a, b = 1, 0
    for m in range(2, n+1):
        a, b = b, (m-1)*(a+b)
    return b


print('ACTUAL_COUNTS n | S1 | T0 | T2 | T0+T2-S1 | Sodd | allT-Sodd | T0+T2-Sodd')
for n in range(1, DEGREE+1, 2):
    s1 = cycle_count(n,1)
    t0, t2 = n*cycle_count(n-1,0), n*cycle_count(n-1,2)
    sodd = sum(cycle_count(n,r) for r in range(1,n//3+1,2))
    allt = n*sum(cycle_count(n-1,r) for r in range(0,(n-1)//3+1,2))
    assert sodd == derangement(n)
    assert allt == n*derangement(n-1)
    assert allt-sodd == 1
    assert t0+t2-s1 > 0
    for r in range(11):
        truncated = n*sum(cycle_count(n-1,2*h) for h in range(r+1))
        gap = truncated-sodd
        omitted = allt-truncated
        assert gap == 1-omitted
        if n <= 6*r+5:
            assert omitted == 0 and gap == 1
        else:
            assert n >= 6*r+7 and omitted > 1 and gap < 0
    if n <= 15:
        print(n, s1, t0, t2, t0+t2-s1, sodd, allt-sodd, t0+t2-sodd, sep=' | ')
print('CUTOFF_CHECK odd n=1..65, r=0..10; exact boundary 6*r+7, including the n=1 formal singleton convention')


def falling(n, m):
    return factorial(n)//factorial(n-m)


def word_rank(pool, word):
    available = list(pool)
    total = 0
    for j, label in enumerate(word):
        ix = available.index(label)
        total += ix * falling(len(available)-1, len(word)-j-1)
        available.pop(ix)
    return total


def word_unrank(pool, size, q):
    available, word = list(pool), []
    assert 0 <= q < falling(len(pool), size)
    for j in range(size):
        block = falling(len(available)-1, size-j-1)
        ix, q = divmod(q, block)
        word.append(available.pop(ix))
    assert q == 0
    return tuple(word)


def cover_rank(labels, r, cover):
    if not labels:
        assert r == 0 and not cover
        return 0
    first = cover[0]
    assert first[0] == min(labels)
    length = len(first)
    total = sum(falling(len(labels)-1, ell-1)*cycle_count(len(labels)-ell,r-ell%2)
                for ell in range(2,length))
    remaining = tuple(label for label in labels if label not in first)
    tail_r = r-length%2
    block = cycle_count(len(remaining),tail_r)
    assert block > 0
    total += word_rank(labels[1:],first[1:]) * block
    total += cover_rank(remaining,tail_r,cover[1:])
    return total


def cover_unrank(labels, r, q):
    assert 0 <= q < cycle_count(len(labels),r)
    if not labels:
        return ()
    for length in range(2,len(labels)+1):
        block = cycle_count(len(labels)-length,r-length%2)
        length_total = falling(len(labels)-1,length-1)*block
        if q >= length_total:
            q -= length_total
            continue
        word_index, tail_q = divmod(q,block)
        first = (labels[0],) + word_unrank(labels[1:],length-1,word_index)
        remaining = tuple(label for label in labels if label not in first)
        return (first,) + cover_unrank(remaining,r-length%2,tail_q)
    raise AssertionError('rank fell outside all candidate blocks')


def permutation_cycles(labels, values):
    """Separate mapping-to-cycles oracle; no recursive rank code is used."""
    mapping = dict(zip(labels,values))
    unseen = set(labels)
    cover = []
    while unseen:
        start = min(unseen)
        current, cycle = start, []
        while current in unseen:
            unseen.remove(current)
            cycle.append(current)
            current = mapping[current]
        assert current == start
        cover.append(tuple(cycle))
    return tuple(cover)


tested = 0
for n in range(8):
    labels = tuple(range(1,n+1))
    groups = {}
    for values in permutations(labels):
        if any(a == b for a,b in zip(labels,values)):
            continue
        cover = permutation_cycles(labels,values)
        r = sum(len(cycle)%2 for cycle in cover)
        groups.setdefault(r,[]).append(cover)
    for r,covers in groups.items():
        # Independent sort by actual anchored cycles, without block arithmetic.
        covers.sort(key=lambda cover: tuple((len(cycle),cycle[1:]) for cycle in cover))
        assert len(set(covers)) == len(covers) == cycle_count(n,r)
        for expected_rank,cover in enumerate(covers):
            assert cover_rank(labels,r,cover) == expected_rank
            assert cover_unrank(labels,r,expected_rank) == cover
            tested += 1
assert cycle_count(2,0) == 1
assert cycle_count(3,1) == 2
assert cover_rank((1,2,3),1,((1,2,3),)) != cover_rank((1,2,3),1,((1,3,2),))
print(f'RANK_ORACLE exhaustive permutation-map cross-check: n=0..7, {tested} actual covers, all ranks and both inverse identities')
print('ORIENTATION_CHECK two-cycle count=1; directed triangle count=2; reversed triangle ranks differ')


def target_unrank(labels,q):
    n = len(labels)
    c0, c2 = cycle_count(n-1,0), cycle_count(n-1,2)
    root_ix, residual = divmod(q,c0+c2)
    assert root_ix < n
    root = labels[root_ix]
    remaining = tuple(label for label in labels if label != root)
    r = 0 if residual < c0 else 2
    if r == 2:
        residual -= c0
    return root,r,cover_unrank(remaining,r,residual)


def target_rank(labels,target):
    root,r,cover = target
    c0, c2 = cycle_count(len(labels)-1,0), cycle_count(len(labels)-1,2)
    remaining = tuple(label for label in labels if label != root)
    return labels.index(root)*(c0+c2) + (c0 if r == 2 else 0) + cover_rank(remaining,r,cover)


source_tests = target_tests = outside_image = 0
for n in (1,3,5,7):
    labels = tuple(range(1,n+1))
    ns = cycle_count(n,1)
    nt = n*(cycle_count(n-1,0)+cycle_count(n-1,2))
    targets = set()
    for q in range(nt):
        target = target_unrank(labels,q)
        assert target_rank(labels,target) == q
        assert target not in targets
        targets.add(target)
        target_tests += 1
        if q < ns:
            source = cover_unrank(labels,1,q)
            assert cover_rank(labels,1,source) == q
            recovered = cover_unrank(labels,1,target_rank(labels,target))
            assert recovered == source
            source_tests += 1
        else:
            outside_image += 1
    assert len(targets) == nt
print(f'INJECTION_CHECK exhaustive odd n=1..7: sources={source_tests}, targets={target_tests}, correctly unused targets={outside_image}')

sampled = 0
for n in (9,13,21,41,65):
    labels = tuple(7*j+11 for j in range(n))
    ns = cycle_count(n,1)
    block = cycle_count(n-1,0)+cycle_count(n-1,2)
    candidates = {0,1,ns//2,ns-2,ns-1}
    candidates.update(q for v in range(n) for q in (v*block-1,v*block,v*block+cycle_count(n-1,0)) if 0 <= q < ns)
    for q in sorted(candidates):
        source = cover_unrank(labels,1,q)
        assert cover_rank(labels,1,source) == q
        target = target_unrank(labels,q)
        assert target_rank(labels,target) == q
        assert cover_unrank(labels,1,target_rank(labels,target)) == source
        sampled += 1
print(f'INJECTION_BOUNDARIES n=9,13,21,41,65: {sampled} source ranks, including block boundaries and nonconsecutive labels')
print('RESULT: no finite arithmetic or rank counterexample found. Unbounded conclusions depend on the audited mathematical proof, not these tests.')
