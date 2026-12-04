#!/usr/bin/env python3
"""Fresh targeted checks of current issues 20--27 at the frozen R50 commit.

This script does not import a prior round's numeric checker.  It reads all
source files through git show at BASE, so concurrent R51 edits do not change
the audited evidence.  Finite examples corroborate the symbolic calculations
in ISSUE_AUDIT.md; they do not prove the main conjecture.
"""
from fractions import Fraction as F
from pathlib import Path
import hashlib
import json
import re
import subprocess

BASE = 'fdd33b81fcf151e9174118bbe93706e3501a25a8'
HERE = Path(__file__).resolve().parent
ROOT = HERE.parents[3]
bindings = {}

def get(path):
    data = subprocess.check_output(['git', 'show', f'{BASE}:{path}'], cwd=ROOT)
    bindings[path] = hashlib.sha256(data).hexdigest()
    return data

def txt(path):
    return get(path).decode()

def edge(a, b):
    return tuple(sorted((a, b)))

def cycle_edges(q):
    return {edge(q[i], q[(i + 1) % len(q)]) for i in range(len(q))}

def induced_cycle(vertices, edges):
    vertices = set(vertices)
    adj = {v: {u for u in vertices if u != v and edge(u, v) in edges} for v in vertices}
    if any(len(adj[v]) != 2 for v in vertices):
        return False
    visited = set()
    pending = [min(vertices)]
    while pending:
        v = pending.pop()
        if v not in visited:
            visited.add(v)
            pending.extend(adj[v] - visited)
    return visited == vertices

result = {'base_commit': BASE, 'checks': {}}
c = result['checks']

# #20: target, branch gate, exact source binding, and actual remote log evidence.
source_hash = hashlib.sha256(get('Narayanan01.lean')).hexdigest()
assert source_hash == '7f94301256a63220bdb1a581c5526f2e8bd76602a8e0899ff48fc2fc6fc230a9'
lake = txt('lakefile.lean')
workflow = txt('.github/workflows/narayanan-research.yml')
audit = txt('audit/narayanan01/lean_axioms.lean')
assert re.search(r'^lean_lib Narayanan01\s*$', lake, re.M)
assert 'branches: [narayanan-01-20261201]' in workflow
assert 'build-args: Narayanan01 Narayanan44RootWord' in workflow
assert 'lake env lean audit/narayanan01/lean_axioms.lean' in workflow
names = re.findall(r'^#print axioms (\S+)$', audit, re.M)
assert len(names) == 11
log_envelope = json.loads((HERE / 'retrieved/issue20_logs.envelope.json').read_text())
log = log_envelope['structuredContent']['content']
allowed = {'propext', 'Classical.choice', 'Quot.sound'}
assert BASE in log and source_hash in log
seen = {}
for name in names:
    printed = re.findall("'" + re.escape(name) + r"' depends on axioms:\s*\[([^\]]*)\]", log)
    if printed:
        assert len(printed) == 1
        axioms = set(x.strip() for x in printed[0].split(',') if x.strip())
        assert axioms <= allowed
        seen[name] = sorted(axioms)
    else:
        assert log.count("'" + name + "' does not depend on any axioms") == 1
        seen[name] = []
assert 'Replayed Narayanan01' in log
c['issue20'] = {'original_sha256': source_hash, 'run_id': 47313344339,
    'job_id': 144974024243, 'exact_revision_in_log': True,
    'all_11_axiom_outputs': seen,
    'build_status': 'successful cached Lake replay, not a fresh source compilation in this run',
    'compile_line': next(x for x in log.splitlines() if 'Replayed Narayanan01' in x)}

# #21/#22/#24: scan current author text independently, retaining frozen evidence.
tree = subprocess.check_output(['git', 'ls-tree', '-r', '--name-only', BASE], cwd=ROOT, text=True).splitlines()
mutable = [p for p in tree if p == 'HANDOFF.md' or p.startswith('research/') and p.endswith('.md')]
control = []
escapes = []
literal_bullets = []
for path in mutable:
    data = get(path)
    # Split only on LF; bytes.splitlines() would itself consume CR and conceal it.
    for n, line in enumerate(data.split(b'\n'), 1):
        if any(x in line for x in [b'\x08', b'\x0c', b'\x0d']):
            control.append([path, n, repr(line)])
        if b'\\`' in line:
            escapes.append([path, n, repr(line)])
        if b'\\n- ' in line:
            literal_bullets.append([path, n, repr(line)])
assert not control and not escapes and not literal_bullets
frozen_paths = [
    'audit/narayanan01/round10/bridge/j/frozen-v1/ETA_ZERO_J_BOUND.author.md',
    'audit/narayanan01/round10/bridge/ETA_ZERO_D_COVERAGE.author.md',
    'audit/narayanan01/round10/bridge/frozen-v1/ETA_ZERO_D_COVERAGE.author.md',
    'audit/narayanan01/round10/bridge/frozen-v1/j/frozen-v1/ETA_ZERO_J_BOUND.author.md',
]
frozen_controls = {}
for path in frozen_paths:
    data = get(path)
    frozen_controls[path] = {hex(k): data.count(bytes([k])) for k in (8, 12, 13) if bytes([k]) in data}
    assert sum(frozen_controls[path].values()) == 1
note = txt('audit/narayanan01/round25/ISSUE22_AUDIT.md')
assert all(p in note for p in frozen_paths)
handoff = txt('HANDOFF.md')
assert '**WITHDRAWN' in handoff[handoff.index('### 15.1'):handoff.index('### 15.2')]
assert '**WITHDRAWN' in handoff[handoff.index('### 15.2'):handoff.index('### 15.2') + 600]
r17 = txt('research/NARAYANAN_01_ROUND17.md')
assert 'all three formal C inverses fail original' in r17
r19 = txt('research/NARAYANAN_01_ROUND19.md')
assert '**full actual current external load**' in r19
assert 'distinct P outputs within that row' in r19
r22 = txt('research/NARAYANAN_01_ROUND22.md')
assert '**triangle-splitting relation by itself**' in r22
assert 'additionally requires F connected' in r22
c['issues21_22_24_text'] = {'mutable_files_scanned': len(mutable),
    'control_character_hits': control, 'escaped_backticks': escapes,
    'literal_newline_bullets': literal_bullets, 'frozen_controls_preserved_and_annotated': frozen_controls,
    'both_R15_withdrawals_local': True, 'three_C_inverses_formal': True,
    'R19_full_external_load_direct_hypothesis': True, 'R22_union_condition_explicit': True}

# #22/#24: complete normalizations and strict original-Gamma exclusions.
e = 18
A = F(2, 3) + F(e, 2 * (e - 1))
wi = 1 / (4 * (e - 1) * A)
assert wi == F(3, 2 * (7 * e - 4)) == F(3, 244)
assert wi <= F(1, 2 * e)
vr_bound = F(3, 7 * e - 4) + F(4, 7 * e - 1)
vc4_bound = F(6 * (e - 1), 7 * e - 4) + F(e, 7 * e - 1)
assert 1 - vr_bound == F(49 * e * e - 84 * e + 23, (7 * e - 4) * (7 * e - 1)) > 0
assert 1 - vc4_bound == F(17 * e - 2, (7 * e - 4) * (7 * e - 1)) > 0
r18 = txt('research/NARAYANAN_01_ROUND18.md')
assert 'Type V-R' in r18 and 'Type V-C4' in r18
c['issues22_24_V'] = {'e_control': e, 'A': str(A), 'edge_weight': str(wi),
    'V_R_upper': str(vr_bound), 'V_C4_upper': str(vc4_bound),
    'V_R_margin': str(1 - vr_bound), 'V_C4_margin': str(1 - vc4_bound),
    'unbounded_V_R_margin_numerator_at_e_18_plus_t': '49*t^2 + 1680*t + 14387',
    'unbounded_V_C4_margin_numerator': '17*e - 2'}

# #23: one triangle + one matching pair creates a C4, with reversal distinct.
triangle = (0, 1, 2)
borrow = (3, 4)
q_minus_root = (1, 2)
formed = q_minus_root + borrow
assert len(formed) == len(triangle) + 1 == 4
assert cycle_edges(formed) == cycle_edges(tuple(reversed(formed)))
assert formed != tuple(reversed(formed))
r23 = txt('research/NARAYANAN_01_ROUND23.md')
assert 'L_i+1\\ge4' in r23
c['issue23'] = {'smallest_created_even_length': len(formed), 'cycle': list(formed), 'reversal_separate': True}

# #24: the C4 distinction is about a literal three-edge arc, not distance.
q = ('x', 'y', 'a', 'b')
root_neighbors = {'x', 'y'}
legal = []
for j in range(4):
    block = (q[j], q[(j + 1) % 4])
    ends = (q[(j - 1) % 4], q[(j + 2) % 4])
    if set(ends) <= root_neighbors:
        legal.append({'block': block, 'three_edge_arc_endpoints': ends, 'directions': 2})
assert len(legal) == 1 and set(legal[0]['block']) == {'a', 'b'}
assert sum(x['directions'] for x in legal) == 2
phi = F(4, 6)
weight = 1 / (4 * 3 * phi)
assert weight == F(1, 8) and 1 + 2 * weight == F(5, 4)
r24 = txt('research/NARAYANAN_01_ROUND24.md')
assert 'not shortest cyclic distance' in r24 and 'C4' in r24
assert 'not shortest cyclic distance' in handoff
c['issue24_C4'] = {'legal_blocks': legal, 'inverse_weight': str(weight),
    'old_I_load': str(2 * weight), 'with_two_R25_half_rows': str(1 + 2 * weight),
    'corrected_actual_arc_definition_present': True}

# #25: scalar comparison and its precisely limited nonempty region.
k, m = 5, 31
new_K = 1 + F(12 * k, 2 * m - 1)
old_K = 1 + F(2, 2 * m - 3)
assert new_K == F(121, 61) and old_K == F(61, 59) and new_K > old_K
phi = 13 * F(4, 6)
A = phi + F(6, 10)
sum_reciprocal = 5 / A
threshold = F(6, 5) * sum_reciprocal
assert A == F(139, 15) and sum_reciprocal == F(75, 139) < F(5, 9)
assert threshold == F(90, 139) < F(2, 3)
r28 = txt('research/NARAYANAN_01_ROUND28.md')
assert 'not claimed as new coverage' in r28 and 'no actual source row in the gap' in r28
r25 = txt('research/NARAYANAN_01_ROUND25.md')
assert '\\(\\ell_{\\rm exact}(s)\\le W_I(s)-1\\)' in r25
c['issue25'] = {'K_example': {'k': k, 'm': m, 'R28': str(new_K), 'R25': str(old_K)},
    'general_difference_for_m_3_plus_a_k_5_plus_b': '85 + 58*a + 18*b + 12*a*b',
    'thirteen_C4_A': str(A), 'sum_reciprocal': str(sum_reciprocal),
    'R28_surplus': str(threshold), 'uniform_surplus': '2/3',
    'scope': 'nonempty scalar parameter region, not a proved new graph-source domain'}

# #26: rebuild the stated graph and literally count original cross patterns.
odd = [tuple(range(5))] + [tuple(range(11 + 5*j, 16 + 5*j)) for j in range(4)]
matching = ((5, 6), (7, 8), (9, 10))
ends = {v for p in matching for v in p}
edges = set().union(*(cycle_edges(q) for q in odd))
edges |= {edge(*p) for p in matching}
for q in odd:
    for v in q:
        for w in ends:
            edges.add(edge(v, w))
edges -= {edge(0, 8), edge(0, 9)}
edges.add(edge(8, 9))
channels = []
collision_patterns = []
for channel, q in enumerate(odd):
    r = sum(edge(v, w) not in edges for v in q for w in ends)
    z = u = legal_count = 0
    for i, root in enumerate(q):
        x, y = q[(i - 1) % len(q)], q[(i + 1) % len(q)]
        for p in matching:
            for a, b in [p, tuple(reversed(p))]:
                misses = int(edge(x, a) not in edges) + int(edge(y, b) not in edges)
                z += misses > 0
                u += misses == 2
                if misses == 0:
                    legal_count += 1
                    rem = ends - set(p)
                    support = rem | {root}
                    if induced_cycle(support, edges):
                        # Four remaining matching endpoints recover the entire R25 support.
                        retained_odd = [other for other in odd if other != q]
                        assert min([tuple(sorted(support))] + [tuple(sorted(x)) for x in retained_odd]) == tuple(sorted(support))
                        collision_patterns.append({'channel': channel, 'root': root, 'borrow': list(p), 'cross': [[x, a], [y, b]]})
    D = 2 * legal_count
    lower = max(0, 4 * len(q) * len(matching) - 4 * r)
    assert 2 * r == z + u and D == 4 * len(q) * len(matching) - 2 * z
    channels.append({'r': r, 'z': z, 'u': u, 'D': D, 'lower': lower})
assert channels[0] == {'r': 2, 'z': 4, 'u': 0, 'D': 52, 'lower': 52}
assert all(t['D'] == t['lower'] == 60 for t in channels[1:])
beta = F(1, 12)
W = beta * sum(t['D'] for t in channels)
K = beta * sum(t['lower'] for t in channels)
B = 2 * len(collision_patterns) * beta
assert K == W == F(73, 3) and B == F(1, 3) and W - K == 0 < B
h = F(2, 5)
assert h * B == F(2, 15) < W - 1
r33 = txt('research/NARAYANAN_01_ROUND33.md')
assert 'not a ROUND25 zero-domino source' in r33
assert 'no triangle' in r33 and 'K_k=0' in r33
c['issue26'] = {'channels': channels, 'collision_patterns': collision_patterns,
    'collision_directions': 2 * len(collision_patterns), 'W': str(W), 'K': str(K),
    'B': str(B), 'W_minus_K': str(W-K), 'h0_B': str(h*B), 'W_minus_one': str(W-1),
    'actual_source_kind': 'R21 old row with m=3; its R25 inverse sources have m=0',
    'counterexample_only_to_33_1': True}

# #27: A includes the inserted circle; literal Phi gives the wrong gate.
q = 28
L, m = q - 1, 4
Phi = 6 * F(q, 2 * (q - 1))
A = Phi + F(q, 2 * (q - 1))
gate = m * L - L * A
wrong = m * L - L * Phi
assert gate == 10 and wrong == 24
assert F(m * L - 4, L * A) == F(8*q - 16, 7*q) == F(52, 49)
assert q - 10 > gate
r40 = txt('research/NARAYANAN_01_ROUND40.md')
assert 'r_J\\le4(q-1)-(q-1)A=' in r40
c['issue27_math'] = {'q': q, 'Phi': str(Phi), 'A': str(A),
    'correct_gate': str(gate), 'literal_Phi_gate': str(wrong), 'K_at_r4': '52/49',
    'nonport_lower': q - 10, 'all_q_ge_28_exclusion_gap': 'q/2 - 6 >= 8'}

# Independently reproduce the public notation contract on BASE (not working tree).
scope = [p for p in tree if p == 'HANDOFF.md' or p.startswith('research/') and p.endswith('.md')
         or p.startswith('audit/') and p.endswith('/README.md')]
lint_src = txt('audit/narayanan01/round44/notation_lint.py')
# Reading the regex definition is public contract reuse, not trusting its PASS.
ns = {'__file__': str(ROOT / 'audit/narayanan01/round44/notation_lint.py'), '__name__': 'not_main'}
exec(compile(lint_src, 'frozen_public_notation_contract', 'exec'), ns)
pattern = ns['PATTERN']
exceptions = json.loads(txt('audit/narayanan01/round44/notation_exceptions.json'))['exceptions']
allow = {(a['path'], a['line_sha256']): a for a in exceptions}
used = set()
hits = []
unresolved = []
for path in scope:
    data = get(path)
    for number, line in enumerate(data.decode().splitlines(), 1):
        tokens = [m.group() for m in pattern.finditer(line)]
        if not tokens:
            continue
        key = (path, hashlib.sha256(line.encode()).hexdigest())
        hits.append({'path': path, 'line': number, 'tokens': tokens})
        if key not in allow:
            unresolved.append({'path': path, 'line': number, 'text': line, 'tokens': tokens})
            continue
        a = allow[key]
        assert a['reason'] and a['tokens'] == tokens
        if a['kind'] == 'frozen-evidence':
            assert hashlib.sha256(data).hexdigest() == a['file_sha256']
            assert a['read_as'] != line
        used.add(key)
stale = sorted(set(allow) - used)
assert not unresolved and not stale
c['issue27_lint'] = {'scanned_files': len(scope), 'candidate_lines': len(hits),
    'reviewed_exceptions': len(used), 'unresolved': unresolved, 'stale_exceptions': stale,
    'precise_generator_root_cause': 'not recoverable from retained evidence; not claimed'}

result['source_sha256'] = bindings
print(json.dumps(result, ensure_ascii=False, indent=2))
