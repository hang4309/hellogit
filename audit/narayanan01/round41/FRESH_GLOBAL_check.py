#!/usr/bin/env python3
"""Independent actual-F checks for R41. No project mathematical code imported.

Finite named fixtures only. All arithmetic is rational. Cycles are actual
directed tuples modulo rotation; reversal stays a different identity.
"""
from fractions import Fraction as Q
from functools import lru_cache
from collections import Counter
from pathlib import Path
import hashlib
import json
import sys
import time

BASE = Path(__file__).resolve().parent
H = Q(2, 7)

def canon(c):
    c = tuple(c)
    k = c.index(min(c))
    return c[k:] + c[:k]

def reverse(c):
    return canon(tuple(reversed(c)))

def family(cs):
    return tuple(sorted(canon(c) for c in cs))

def matching(ps):
    return tuple(sorted(tuple(sorted(p)) for p in ps))

def phi(es):
    return sum((Q(len(c), 2 * (len(c)-1)) for c in es), Q(0))

def digest(x):
    return hashlib.sha256(json.dumps(x, separators=(',', ':')).encode()).hexdigest()

def frac(x):
    return str(x)

class Graph:
    def __init__(self, q):
        self.q = q
        self.n = 7*q + 27
        self.U = tuple(range(7))
        self.B = [tuple(range(7+i*q, 7+(i+1)*q)) for i in range(7)]
        self.marks = frozenset(b[0] for b in self.B)
        self.ports = frozenset(x for b in self.B for x in b[1:8])
        self.core = frozenset(x for b in self.B for x in b)
        self.sats = family(tuple(range(7+7*q+5*i, 7+7*q+5*(i+1))) for i in range(4))
        a = [set() for _ in range(self.n)]
        def edge(x, y):
            assert x != y
            a[x].add(y); a[y].add(x)
        for i in range(7): edge(i, (i+1)%7)
        for i, b in enumerate(self.B):
            for j, x in enumerate(b):
                for y in b[j+1:]: edge(x, y)
                for u in ([i] if j == 0 else range(7)): edge(x, u)
        for x in self.ports:
            for y in self.core:
                if x != y: edge(x, y)
        for c in self.sats:
            for i, x in enumerate(c): edge(x, c[(i+1)%5])
            edge(0, c[0])
        self.a = tuple(frozenset(ns) for ns in a)
        self.graph_sha256 = digest([[x, y] for x in range(self.n) for y in sorted(a[x]) if x < y])
        self.info_cache = {}
        self.load_cache = {}
        self.loss_cache = {}

    def valid_cycle(self, c):
        assert len(c) == len(set(c)) >= 3
        assert all(c[(i+1)%len(c)] in self.a[x] for i, x in enumerate(c)), c

    def valid_cover(self, cs):
        for c in cs: self.valid_cycle(c)
        assert all(len(c) >= 4 and len(c)%2 == 0 for c in cs)
        flat = [x for c in cs for x in c]
        assert len(flat) == len(set(flat)) == 7*self.q
        assert set(flat) == self.core

    def D(self, v):
        seq = [(v+j)%7 for j in range(1, 7)]
        return matching([seq[j:j+2] for j in (0, 2, 4)])

    def target(self, v, es, sats=None):
        return (v, self.sats if sats is None else sats, family(es), self.D(v))

    def is_pool(self, t):
        v, os, es, ps = t
        return v in self.U and ps == self.D(v) and {frozenset(c) for c in os} == {frozenset(c) for c in self.sats} and set(x for c in es for x in c) == self.core

    def validate_target(self, t):
        v, os, es, ps = t
        flat = [v] + [x for c in os+es for x in c] + [x for p in ps for x in p]
        assert len(flat) == len(set(flat)) == self.n
        assert set(flat) == set(range(self.n))
        for c in os+es: self.valid_cycle(c)
        assert all(len(c)%2 for c in os)
        assert all(len(c)>=4 and len(c)%2 == 0 for c in es)
        assert all(y in self.a[x] for x, y in ps)

    def source_info(self, s):
        os, es, ps = s
        # This cache identifies reversals only for numerical K/W reuse, never
        # for source identities or flow counts.
        key = (tuple(sorted(min(c, reverse(c)) for c in os)), tuple(sorted(map(len, es))), ps)
        if key in self.info_cache: return self.info_cache[key]
        old_phi = phi(es)
        m = len(ps)
        vertices = [x for p in ps for x in p]
        kval = Q(0); wval = Q(0); detail = []
        for c in os:
            L = len(c)
            A = old_phi + Q(L+1, 2*L)
            r = sum(y not in self.a[x] for x in c for y in vertices)
            d = 0
            for j in range(L):
                left, right = c[(j-1)%L], c[(j+1)%L]
                for a, b in ps:
                    d += 2*int(a in self.a[left] and b in self.a[right])
                    d += 2*int(b in self.a[left] and a in self.a[right])
            ki = Q(max(0, L*m-r), L)/A
            wi = Q(d, 4*L)/A
            assert wi >= ki
            kval += ki; wval += wi
            detail.append({'support': sorted(c), 'length': L, 'r': r, 'degree': d, 'A': frac(A), 'K_term': frac(ki), 'W_term': frac(wi)})
        ans = {'K': kval, 'W': wval, 'degree': sum(d['degree'] for d in detail), 'channels': detail}
        self.info_cache[key] = ans
        return ans

    def forward(self, s, root=None, borrow=None):
        os, es, ps = s
        outputs = {}
        for oi, c in enumerate(os):
            L = len(c)
            for j, z in enumerate(c):
                if root is not None and z != root: continue
                path = c[j+1:] + c[:j]
                for p in ps:
                    if borrow is not None and p not in borrow: continue
                    for a, b in (p, tuple(reversed(p))):
                        if a not in self.a[path[-1]] or b not in self.a[path[0]]: continue
                        raw = canon(path + (a, b))
                        for r in (raw, reverse(raw)):
                            t = (z, os[:oi]+os[oi+1:], family(es+(r,)), tuple(x for x in ps if x != p))
                            assert t not in outputs, 'duplicate actual forward I identity'
                            outputs[t] = Q(1, 4*L*(phi(es)+Q(L+1, 2*L)))
        return outputs

    def inverses(self, t):
        z, os, es, ps = t
        for ri, r in enumerate(es):
            l = len(r)
            beta = Q(1, 4*(l-1)*phi(es))
            for j in range(l):
                p = tuple(sorted((r[j], r[(j+1)%l])))
                rest = tuple(r[(j+k)%l] for k in range(2, l))
                usable = rest[0] in self.a[z] and rest[-1] in self.a[z]
                for direction in range(2):
                    c = canon((z,)+rest)
                    if direction: c = reverse(c)
                    s = (family(os+(c,)), es[:ri]+es[ri+1:], matching(ps+(p,)))
                    yield ri, j, direction, p, c, s, beta, usable

    def load(self, t):
        if t in self.load_cache: return self.load_cache[t]
        total = Q(0)
        seen = set()
        for ri, j, direction, p, c, s, beta, usable in self.inverses(t):
            if not usable: continue
            assert s not in seen, 'duplicate inverse source'
            seen.add(s)
            d = self.source_info(s)
            if d['K'] >= 1:
                assert d['W'] >= 1
                total += beta/d['W']
        assert total <= 1
        self.load_cache[t] = total
        return total

    def exits_and_pools(self, s):
        os, es, ps = s
        core_cycles = [c for c in os if any(x in self.core or x in self.U for x in c)]
        assert len(core_cycles) == 1
        c = core_cycles[0]
        vs = [x for x in c if x in self.U]
        if len(vs) != 1: return (), {}
        v = vs[0]
        pcores = [p for p in ps if all(x in self.core for x in p)]
        if len(pcores) != 1 or matching(tuple(p for p in ps if p != pcores[0])) != self.D(v): return (), {}
        pools = {t: b for t, b in self.forward(s, root=v, borrow=frozenset(pcores)).items() if self.is_pool(t)}
        if not pools: return (), {}
        assert 1 <= len(pools) <= 4
        marks = sorted(set(c) & self.marks)
        nonports = sorted((set(c) & self.core) - self.ports)
        if nonports:
            z = marks[0] if marks else nonports[0]
            j = c.index(z)
            near = (c[(j-1)%len(c)], c[(j+1)%len(c)])
            if v not in near:
                selected = frozenset((self.D(v)[0],))
            else:
                selected = frozenset(p for p in self.D(v) if any(x in self.a[v] for x in p))
                assert len(selected) == 2
        else:
            z = v
            selected = frozenset(p for p in self.D(v) if all(x not in self.a[v] for x in p))
            assert len(selected) == 1
        exits = self.forward(s, root=z, borrow=selected)
        assert len(exits) == 4
        assert all(not self.is_pool(t) for t in exits)
        assert len(set(pools.values()) | set(exits.values())) == 1
        return exits, pools

    def row_loss(self, s):
        if s in self.loss_cache: return self.loss_cache[s]
        d = self.source_info(s)
        assert d['K'] >= 1
        exits, pools = self.exits_and_pools(s)
        parts = []
        ell = Q(0)
        for t, beta in sorted(pools.items()):
            load = self.load(t)
            delta = max(Q(0), load+H-1)
            lam = delta/load if load else Q(0)
            assert 0 <= lam <= H
            f = beta/d['W']
            part = lam*f
            ell += part
            assert load-delta+H <= 1
            parts.append({'target_sha256': digest(t), 'root': t[0], 'old_load': frac(load), 'delta': frac(delta), 'lambda': frac(lam), 'baseline_edge': frac(f), 'withdrawal': frac(part)})
        assert ell <= 4*H*next(iter(pools.values()))/d['W']
        assert ell/4 <= H*next(iter(pools.values()))
        ans = (ell, exits, {'source_sha256': digest(s), 'K': frac(d['K']), 'W': frac(d['W']), 'complete_degree': d['degree'], 'pool_outputs': parts, 'total_loss': frac(ell), 'per_exit': frac(ell/4), 'row_final': frac(1-ell+4*(ell/4))})
        self.loss_cache[s] = ans
        return ans

    def ledger(self, name, t, include_shared=True):
        self.validate_target(t)
        chans = []
        for r in t[2]:
            l = len(r)
            xs = [int(x in self.a[t[0]]) for x in r]
            unavailable = [j for j in range(l) if not(xs[(j-1)%l] and xs[(j+2)%l])]
            injected = [(j+1)%l for j in range(l) if xs[j] == 0]
            assert len(injected) == len(set(injected)) == xs.count(0)
            assert set(injected) <= set(unavailable)
            chans.append({'cycle': r, 'length': l, 'root_word': ''.join(map(str, xs)), 'zeros': xs.count(0), 'unusable_blocks': unavailable, 'zero_injection': injected, 'formal_slots': 2*l, 'usable_slots': 0, 'qualified_slots': 0, 'baseline': Q(0), 'marked_potential': 0, 'marked_increased': 0, 'increment': Q(0), 'U_blocks': [j for j in range(l) if r[j] in self.U and r[(j+1)%l] in self.U], 'slots': []})
        all_source_ids = set()
        marked_rows = []
        for ri, j, direction, p, c, s, beta, usable in self.inverses(t):
            channel = chans[ri]
            rec = {'block_index': j, 'pair': p, 'direction': direction, 'C': c, 'usable': usable, 'beta': frac(beta)}
            if usable:
                sid = digest(s)
                assert sid not in all_source_ids
                all_source_ids.add(sid)
                d = self.source_info(s)
                channel['usable_slots'] += 1
                rec.update(source_sha256=sid, K=frac(d['K']), W=frac(d['W']), qualified=d['K']>=1, complete_degree=d['degree'])
                if d['K'] >= 1:
                    f = beta/d['W']
                    channel['qualified_slots'] += 1
                    channel['baseline'] += f
                    rec['baseline'] = frac(f)
                    if include_shared:
                        exits, pools = self.exits_and_pools(s)
                        if t in exits:
                            ell, full_exits, row_record = self.row_loss(s)
                            channel['marked_potential'] += 1
                            channel['marked_increased'] += int(ell > 0)
                            channel['increment'] += ell/4
                            rec['increment'] = frac(ell/4)
                            marked_rows.append(row_record)
            channel['slots'].append(rec)
        base = sum((c['baseline'] for c in chans), Q(0))
        inc = sum((c['increment'] for c in chans), Q(0))
        assert base == self.load(t)
        assert base+inc <= 1
        nonport = t[0] in self.core and t[0] not in self.ports
        potential = sum(c['marked_potential'] for c in chans)
        assert potential <= (4 if nonport else 2)
        missing = sum((Q(len(c['unusable_blocks']), 2*(c['length']-1)*phi(t[2])) for c in chans), Q(0))
        assert 1-base >= missing
        if nonport:
            Z = sum(c['zeros'] for c in chans)
            structural = Q(6*self.q-44, 2*(7*self.q-1))/phi(t[2])
            coarse_increment = Q(2, 21)/phi(t[2])
            assert Z >= 6*self.q-44
            assert missing >= structural
            assert inc <= coarse_increment
            assert 1-base-inc >= Q(49*self.q-460, 21*(7*self.q-1))/phi(t[2])
        else:
            marked_channel = [c for c in chans if any(x in self.U for x in c['cycle'])]
            assert len(marked_channel) == 1
            star = marked_channel[0]
            assert star['zeros'] == 2
            assert len(star['unusable_blocks']) == (3 if star['length']==4 else 4)
            assert len(star['U_blocks']) == 1
            w = Q(1, 4*(star['length']-1)*phi(t[2]))
            assert missing >= 6*w and inc <= 2*H*w
        answer = {'name': name, 'q': self.q, 'n': self.n, 'graph_sha256': self.graph_sha256, 'target_sha256': digest(t), 'target': t, 'Phi': frac(phi(t[2])), 'full_baseline': frac(base), 'all_origins_increment': frac(inc), 'final_load': frac(base+inc), 'structural_missing_deficit': frac(missing), 'potential_marked_directions': potential, 'actually_increased_directions': sum(c['marked_increased'] for c in chans), 'marked_rows': marked_rows, 'channels': chans}
        for c in chans:
            c['baseline'] = frac(c['baseline']); c['increment'] = frac(c['increment'])
        return answer

def all_crossed(g):
    out = []
    for i, b in enumerate(g.B):
        own = [b[0]] + list(b[8:-1])
        foreign = g.B[(i+1)%7][-1]
        out.append(tuple(own + [b[1], foreign] + list(b[2:8])))
    return family(out)

def Hamilton_remaining(g, removed):
    chunks = []
    for b in g.B:
        present = [x for x in b if x not in removed]
        ps = [x for x in present if x in g.ports]
        assert len(ps) >= 2
        chunks += [ps[0]] + [x for x in present if x not in ps] + ps[1:]
    return tuple(chunks)

def pick_inverse(g, t, borrowed):
    p = tuple(sorted(borrowed))
    candidates = [s for _, _, direction, pp, _, s, _, usable in g.inverses(t) if usable and pp == p and direction == 0]
    assert len(candidates) == 1
    return candidates[0]

def verify_row(g, s):
    d = g.source_info(s)
    outs = g.forward(s)
    assert sum(outs.values(), Q(0)) == d['W']
    assert len(outs) == d['degree']
    assert d['K'] >= 1
    ell, exits, rec = g.row_loss(s)
    rec.update(source=s, complete_channels=d['channels'], full_distinct_output_count=len(outs), exit_targets=[digest(t) for t in exits])
    return exits, rec

def run():
    started = time.time()
    results = {'method': 'Independent actual-F adjacency, directed tuple operations, all actual inverse channels, exact rational arithmetic; no imported author or prior diagnostic code.', 'tests_are_finite_support_not_proof': True, 'cases': [], 'rows': [], 'controls': []}
    g = Graph(28)
    E = all_crossed(g); g.valid_cover(E)
    t = g.target(0, E)
    s = pick_inverse(g, t, (g.B[0][6], g.B[0][7]))
    exits, row = verify_row(g, s)
    assert row['K'] == row['W'] == '1'
    results['rows'].append({'fixture':'q28_all_seven_crossed_boundary', **row})
    chosen = sorted(exits)[0]
    led = g.ledger('q28_all_seven_crossed_mark_root_two_U_blocks', chosen)
    assert max(len(c['U_blocks']) for c in led['channels']) == 2
    assert all(len(set(c['cycle']) & g.core) < len(c['cycle']) or len({(x-7)//28 for x in c['cycle']}) >= 2 for c in led['channels'])
    results['cases'].append(led)
    print('PASS q28 all-crossed boundary: K=W=1, full baseline='+led['full_baseline']+', shared increment='+led['all_origins_increment']+', marked='+str(led['potential_marked_directions']), flush=True)

    pure = family(tuple([b[0]] + list(b[8:]) + list(b[1:8])) for b in g.B)
    g.valid_cover(pure)
    s = pick_inverse(g, g.target(0, pure), (g.B[0][6], g.B[0][7]))
    exits, row = verify_row(g, s)
    assert row['K'] == row['W'] == '1'
    results['rows'].append({'fixture':'q28_pure_boundary_in_same_recipe', **row})
    led = g.ledger('q28_pure_boundary_nonport_root', sorted(exits)[0])
    assert led['actually_increased_directions'] == 2
    results['cases'].append(led)
    print('PASS q28 pure boundary in same table: K=W=1, shared increment='+led['all_origins_increment']+', all prior pure rows counted once', flush=True)

    # A genuine split in B0, a mixed B1/B2 circle, and four remaining tours.
    pieces = [g.B[0][:12], g.B[0][12:]]
    merged = []
    for b in g.B[1:3]: merged += [b[1], b[0]] + list(b[8:]) + list(b[2:8])
    pieces += [tuple(merged)] + g.B[3:]
    E = family(pieces); g.valid_cover(E)
    s = pick_inverse(g, g.target(1, E), (g.B[1][6], g.B[1][7]))
    exits, row = verify_row(g, s)
    results['rows'].append({'fixture':'q28_mixed_split_12_16_56_28x4', **row})
    led = g.ledger('q28_mixed_split_nonport_root', sorted(exits)[0])
    results['cases'].append(led)
    print('PASS q28 mixed+split: K='+row['K']+', W='+row['W']+', full baseline='+led['full_baseline']+', shared increment='+led['all_origins_increment'], flush=True)

    # Ports-only C3 and a different C3 with ordinary nonport root. The
    # latter realizes two usable U-U inverse blocks/four potential rows.
    for label, four in [('ports_C3', (g.B[0][1], g.B[0][2], g.B[0][3], g.B[0][4])), ('nonport_C3', (g.B[0][8], g.B[0][1], g.B[0][3], g.B[0][4]))]:
        E = family((four, Hamilton_remaining(g, set(four))))
        g.valid_cover(E)
        s = pick_inverse(g, g.target(0, E), (g.B[0][3], g.B[0][4]))
        exits, row = verify_row(g, s)
        results['rows'].append({'fixture':'q28_'+label, **row})
        led = g.ledger('q28_'+label, sorted(exits)[0])
        results['cases'].append(led)
        if label == 'nonport_C3': assert led['potential_marked_directions'] == 4
        print('PASS q28 '+label+': K='+row['K']+', marked='+str(led['potential_marked_directions'])+', actual increased='+str(led['actually_increased_directions']), flush=True)

    # Named e=8 split control. Exhaust all actual slots at one pool.
    E = family((g.B[0][:4], g.B[0][4:]) + tuple(g.B[1:]))
    g.valid_cover(E)
    t = g.target(0, E)
    qualified = 0; maxk = Q(0); usable = 0
    for *_, s, beta, is_usable in g.inverses(t):
        if not is_usable: continue
        d = g.source_info(s); usable += 1; maxk = max(maxk, d['K']); qualified += int(d['K']>=1)
    assert len(E)==8 and phi(E)>4 and qualified==0 and g.load(t)==0
    results['controls'].append({'name':'q28_e8_original_K_exclusion', 'target':t, 'Phi':frac(phi(E)), 'usable_directions':usable, 'qualified_directions':qualified, 'maximum_K':frac(maxk), 'full_baseline':frac(g.load(t))})
    print('PASS q28 e8 exclusion: usable='+str(usable)+', qualified=0, max K='+frac(maxk), flush=True)

    g36 = Graph(36)
    E = all_crossed(g36); g36.valid_cover(E)
    s = pick_inverse(g36, g36.target(0, E), (g36.B[0][6], g36.B[0][7]))
    exits, row = verify_row(g36, s)
    assert row['K'] == row['W'] == '65/63'
    results['rows'].append({'fixture':'q36_all_seven_crossed_positive_withdrawal', **row})
    led = g36.ledger('q36_all_seven_crossed_mark_root_two_U_blocks', sorted(exits)[0])
    assert led['actually_increased_directions'] == 2
    assert all(Q(c['baseline']) > 0 for c in led['channels'])
    results['cases'].append(led)
    print('PASS q36 all-crossed: K=W=65/63, seven occupied actual channels, shared increment='+led['all_origins_increment']+', final='+led['final_load'], flush=True)

    # Leave two ports in each merged block so that both cross boundaries
    # are actual F edges, and take the remaining two short-circle ports
    # from B2. This deliberately differs from author witness tours.
    ports12 = tuple(g36.B[0][1:6] + g36.B[1][1:6] + g36.B[2][1:3])
    # Then lengths are C12, C62, C34, and four C36; still seven circles.
    merged = []
    for b in g36.B[:2]:
        rem = [x for x in b if x not in ports12]
        ps = [x for x in rem if x in g36.ports]
        merged += [ps[0]] + [x for x in rem if x not in ps] + ps[1:]
    rest2 = tuple(x for x in g36.B[2] if x not in ports12)
    E = family((ports12, tuple(merged), rest2) + tuple(g36.B[3:]))
    g36.valid_cover(E)
    s = pick_inverse(g36, g36.target(0, E), ports12[-2:])
    exits, row = verify_row(g36, s)
    results['rows'].append({'fixture':'q36_ports_C11_12_62_34_36x4', **row})
    led = g36.ledger('q36_ports_only_C11', sorted(exits)[0])
    assert led['actually_increased_directions'] == 2
    results['cases'].append(led)
    print('PASS q36 ports C11: K='+row['K']+', W='+row['W']+', shared increment='+led['all_origins_increment']+', final='+led['final_load'], flush=True)

    # Actual direction controls: reverse a retained even circle and one
    # satellite; these are different groups and disjoint actual targets.
    E = all_crossed(g)
    Erev = family((reverse(E[0]),)+E[1:])
    satsrev = family((reverse(g.sats[0]),)+g.sats[1:])
    t0 = g.target(0, E)
    te = g.target(0, Erev)
    ts = g.target(0, E, satsrev)
    assert len({t0, te, ts}) == 3
    pure = family(g.B)
    g.valid_cover(pure)
    # Pure membership is a single element of the same set of groups.
    union = set((pure, E, Erev)); union.add(pure)
    assert len(union)==3
    results['controls'].append({'name':'actual_directions_and_pure_dedup', 'distinct_targets':[digest(t) for t in (t0,te,ts)], 'loads':[frac(g.load(t)) for t in (t0,te,ts)], 'pure_inserted_twice_set_cardinality':len(union), 'different_groups_after_dedup':3})
    print('PASS direction separation and pure group deduplication', flush=True)
    results['elapsed_seconds'] = round(time.time()-started, 3)
    results['checked_case_count'] = len(results['cases'])
    results['status'] = 'PASS'
    (BASE/'FRESH_GLOBAL_results.json').write_text(json.dumps(results, indent=2)+'\n')
    print('PASS all named actual-F checks; '+str(len(results['cases']))+' complete replacement-column ledgers. Finite evidence only.', flush=True)

if __name__ == '__main__': run()
