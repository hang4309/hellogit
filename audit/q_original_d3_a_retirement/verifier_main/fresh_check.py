#!/usr/bin/env python3
"""Independent, nonrecursive symbolic verification of five named CRIM tables.

The only historical Python data read are the literal TRANSITIONS and ACCEPTING
assignments. No game-tree recursion, SG evaluator, or parameter sweep is present.
"""
import argparse
import ast
import datetime as dt
import hashlib
import itertools
import json
import pathlib
import re
import subprocess
import sys
from fractions import Fraction

PIN = 'afde3ffa4f9a7a2ece4b8443ca409950665c5148'
PROOFS = {
    'CRIM4_Q_ORIGINAL_D3_A_M89_OBSTRUCTION.md': '5aad37e2ef36bcbd9b7bdb6ba6a0f5bdec3b7208c6a7fd4afd1a84745176203e',
    'CRIM4_Q_ORIGINAL_D3_TERMINAL_M12_SUPPORT.md': '57547ae68363096547abf7863a68acbce818ecedbcdbc942b1e43e045a13bd7e',
}
SOURCES = {
    'CRIM4_COMPOSITION_GAME.md': '4c2eca80442b11a3bc44334c7830ba93dbdb5440015d6912247baeb42dc7cb67',
    'crim4_family_automaton_check.py': '74c0a8d24c7156c167249ec96c67c6e64993e58092fefcc12da68ff5c77c3a66',
    'CRIM4_Q_FOUR_LEFT_ONES_REDUCTION.md': '2dd99ae0beafe8a20137d4c6b13b06c5d4682727b98e8d108a8541b7c18b8a9e',
    'CRIM4_Q_TWO_LEFT_ONES_LEMMAS.md': '8b8edb6232abf95dd0000267d123f4fda0032efaf223530adc88b1369ea16fb1',
    'CRIM4_Q_D4_ODD_GAP_REPLIES.md': 'b81aeccb9f767acdef5331b9fafb0f8c40769166770dade2556af50975469e44',
    'CRIM4_Q_D4_CGAP_OBSTRUCTION.md': 'b3edd323d86948e6348c0514bfbca93602bf8f3079595b08ceb1e8dbd8af1fb1',
    'CRIM4_Q_D4_SHORT_K_OBSTRUCTION.md': '75333c4d70e74372b119adac680fef6c2a1173ad9a48351a5b22f847e082275a',
    'CRIM4_Q_SIX_LEFT_D4_ODD_B.md': '98a3c8575939f8069d7ac4598a66d7e975a36c25e658864164ff520173f0e57f',
    'CRIM4_Q_D4_O_D3_REPLY.md': 'cf205ab8428ce7408a48771235175858750c9a32f306db5f232b0445df622806',
    'CRIM4_Q_LEFT_ZERO_BOUNDARY.md': '417344d8f75247e482a913956c3d56c17e33676c11dea08e7f4e96267041130c',
    'CRIM4_Q_ORIGINAL_D3_A_REDUCTION.md': '033187404c5da243c7f966877d5ed0c2080d2bc12e65c69a8a60c2a47f3d3876',
}


def utc():
    return dt.datetime.now(dt.timezone.utc).isoformat()


def sha(data):
    return hashlib.sha256(data).hexdigest()


def require(condition, message):
    if not condition:
        raise AssertionError(message)


def canon_json(value):
    return json.dumps(value, sort_keys=True, ensure_ascii=False, separators=(',', ':')).encode()


def affine(token):
    token = token.strip().replace(' ', '')
    if re.fullmatch(r'-?\d+', token):
        return (0, int(token))
    match = re.fullmatch(r'd([+-]\d+)?', token)
    require(match is not None, 'Unsupported affine token: ' + token)
    return (1, int(match.group(1) or 0))


def position(text):
    match = re.search(r'\(([^()]*)\)', text)
    require(match is not None, 'Missing complete tuple: ' + text)
    return tuple(affine(s) for s in match.group(1).split(','))


def pretty(p):
    def cell(x):
        a, b = x
        if a == 0:
            return str(b)
        require(a == 1, 'Unexpected nonunit symbolic coefficient')
        return 'd' + (('+' + str(b)) if b > 0 else (str(b) if b < 0 else ''))
    return '(' + ','.join(cell(x) for x in p) + ')'


def minimum(x, lower):
    require(x[0] >= 0, 'Unbounded negative affine slope')
    return x[0] * lower + x[1]


def canonical(p, lower):
    require(all(minimum(x, lower) >= 0 for x in p), 'Negative coordinate')
    require(not p or minimum(p[0], lower) > 0, 'Noncanonical initial zero')


def apply(p, op, lower):
    """Apply one explicitly named local operation, never explore descendants."""
    canonical(p, lower)
    out = list(p)
    if op == 'drop':
        require(bool(out), 'Drop on empty tuple')
        out.pop()
    elif op.startswith('D'):
        i = int(op[1:]) - 1
        require(0 <= i < len(out), 'Decrement index out of bounds')
        require(minimum(out[i], lower) > 0, 'Decrement not legal on whole domain')
        a, b = out[i]
        out[i] = (a, b - 1)
        while out and out[0] == (0, 0):
            out.pop(0)
    else:
        match = re.fullmatch(r'M([1-9])([1-9])', op)
        require(match is not None, 'Unknown move ' + op)
        i, j = int(match.group(1)) - 1, int(match.group(2)) - 1
        require(j == i + 1 and 0 <= i < j < len(out), 'Nonadjacent merge')
        out[i:j + 1] = [(out[i][0] + out[j][0], out[i][1] + out[j][1])]
    out = tuple(out)
    canonical(out, lower)
    return out


def operations(parent, lower):
    result = {}
    for i, x in enumerate(parent, 1):
        if minimum(x, lower) > 0:
            result['D' + str(i)] = apply(parent, 'D' + str(i), lower)
        else:
            require(x == (0, 0), 'Operation domain changes within the parameter range')
    for i in range(1, len(parent)):
        op = 'M' + str(i) + str(i + 1)
        result[op] = apply(parent, op, lower)
    result['drop'] = apply(parent, 'drop', lower)
    return result


def md_table(text, start):
    lines = text.splitlines()
    indexes = [i for i, line in enumerate(lines) if line.startswith(start)]
    require(len(indexes) == 1, 'Ambiguous or missing table ' + start)
    rows = []
    for line in lines[indexes[0] + 1:]:
        if not line.startswith('|'):
            break
        cells = [c.strip().replace('`', '') for c in line.strip('|').split('|')]
        if all(re.fullmatch(r'[:\- ]+', c) for c in cells):
            continue
        rows.append(cells)
    require(rows, 'Empty table ' + start)
    return rows


def move_group(text):
    return tuple(re.findall(r'\b(?:D\d+|M\d\d|drop)\b', text))


def equal_on_domain(left, right, lower):
    """Solve all coordinate equations over Q, then intersect odd d>=lower."""
    if len(left) != len(right):
        return {'solution': 'none', 'reason': 'different_lengths', 'lengths': [len(left), len(right)], 'equations': []}
    equations = [[a - c, b - e] for (a, b), (c, e) in zip(left, right)]
    candidates = set()
    contradictions = []
    for i, (a, b) in enumerate(equations, 1):
        if a == 0:
            if b != 0:
                contradictions.append(i)
        else:
            candidates.add(Fraction(-b, a))
    base = {'equations': equations}
    if contradictions:
        return dict(base, solution='none', reason='nonzero_constant_equation', contradictory_coordinates=contradictions)
    if len(candidates) > 1:
        return dict(base, solution='none', reason='inconsistent_coordinate_roots', roots=sorted(str(c) for c in candidates))
    if not candidates:
        return dict(base, solution='whole_domain', reason='identical_affine_tuples')
    root = next(iter(candidates))
    inside = root.denominator == 1 and root >= lower and root.numerator % 2 == 1
    return dict(base, solution='one_in_domain' if inside else 'none', reason='unique_root_in_domain' if inside else 'unique_root_outside_domain', root=str(root))


def literal_dfa(data):
    found = {}
    # Parsing is not execution. Function bodies, calls, and checker results are unused.
    for node in ast.parse(data).body:
        if not isinstance(node, ast.Assign):
            continue
        names = [t.id for t in node.targets if isinstance(t, ast.Name)]
        for name in ('TRANSITIONS', 'ACCEPTING'):
            if name not in names:
                continue
            value = node.value
            if name == 'ACCEPTING' and isinstance(value, ast.Call):
                require(isinstance(value.func, ast.Name) and value.func.id == 'frozenset' and len(value.args) == 1 and not value.keywords, 'Nonliteral ACCEPTING wrapper')
                value = value.args[0]
            found[name] = ast.literal_eval(value)
    require(set(found) == {'TRANSITIONS', 'ACCEPTING'}, 'Missing literal DFA assignments')
    trans, accept = found['TRANSITIONS'], set(found['ACCEPTING'])
    require(len(trans) == 17 and all(len(row) == 2 and all(isinstance(q, int) and 0 <= q < 17 for q in row) for row in trans), 'Invalid DFA shape')
    require(accept == {0, 1, 2, 4, 10, 14, 16}, 'Accepting set mismatch')
    return trans, accept


def advance(trans, q, word):
    for letter in word:
        require(letter in 'EN', 'Non-boundary word letter')
        q = trans[q][0 if letter == 'E' else 1]
    return q


def fixed_word(p):
    require(all(a == 0 and b >= 0 for a, b in p), 'Not a fixed tuple')
    return ''.join('E' * b + 'N' for _, b in p)


def profile(p, lower, trans):
    variable = [i for i, (a, _) in enumerate(p) if a]
    if not variable:
        word = fixed_word(p)
        return {'kind': 'fixed', 'word': word, 'final': advance(trans, 0, word)}
    require(len(variable) == 1, 'Not a single-run family')
    i = variable[0]
    require(p[i][0] == 1, 'Nonunit parameter run')
    u = fixed_word(p[:i])
    v = 'N' + fixed_word(p[i + 1:])
    e = lower + p[i][1]
    require(e >= 0, 'Invalid least exponent')
    q = advance(trans, 0, u)
    r = advance(trans, q, 'E' * e)
    ee = advance(trans, r, 'EE')
    require(ee == r, 'EE stability fails for ' + pretty(p))
    return {'kind': 'variable', 'u': u, 'offset': p[i][1], 'lower_d': lower, 'q': q, 'seed_exponent': e, 'r': r, 'EE_r': ee, 'v': v, 'final': advance(trans, r, v)}


PARENTS = {
    'R': ('(2,0,0,1,0,d)', 5, 3, 1),
    'S': ('(1,1,0,0,1,1,d)', 3, 1, 1),
    'V': ('(1,1,0,0,1,1,d,2)', 3, 3, 2),
    'B': ('(2,0,1,1,1,d,0)', 3, 3, 1),
    'T': ('(2,0,1,1,1,d,1,0)', 3, 3, 1),
}

# Independent imports transcribed from the permitted fixed mathematical sources.
CONTRACTS = {
    'old_W': ('(1,0,0,2,d,0)', 1, 3, 1, 'CRIM4_Q_D4_ODD_GAP_REPLIES.md', ['W_d=(1,0,0,2,d,0)', 'G(J_d)=G(W_d)=1', r'd\ge3\text{ odd}']),
    'old_H': ('(1,0,0,1,d)', 1, 1, 1, 'CRIM4_Q_FOUR_LEFT_ONES_REDUCTION.md', ['H_c=(1,0,0,1,c)', r'G(H_c)=1\ (c\text{ odd})', 'The actual zero-parameter positions above supply the c=1 starts.']),
    'old_J': ('(2,0,0,0,d)', 1, 1, 1, 'CRIM4_Q_D4_CGAP_OBSTRUCTION.md', ['J_d=(2,0,0,0,d)', r'G(J_d)=1\quad(d\ge1\text{ odd})']),
    'old_S1': ('(1,1,0,0,1,1,1)', 1, None, None, 'CRIM4_Q_D4_CGAP_OBSTRUCTION.md', [r'C_1=(1,1,0,0,1,1,1)\cong(1,1,1,3,1)', 'G(C_1)=1']),
    'old_S2row': ('(1,1,d)', 1, 1, 1, 'CRIM4_Q_TWO_LEFT_ONES_LEMMAS.md', [r'R^*_c=\widehat{(c)}=(1,1,c)', r'G(R^*_c)=1\ (c\text{ odd})', r'c\ge1']),
    'old_evenL': ('(1,1,0,0,0,d)', 1, 2, 0, 'CRIM4_Q_D4_SHORT_K_OBSTRUCTION.md', ['L_c=(1,1,0,0,0,c)', r'G(L_c)=1\qquad(c\ge2\text{ even})']),
    'old_Crow': ('(1,1,0,0,d)', 1, 1, 1, 'CRIM4_Q_FOUR_LEFT_ONES_REDUCTION.md', ['A_c=C meld (c)=(1,1,0,0,c)', 'G(C meld (c))=1 for odd c, and 2 for positive even c.']),
    'old_Btwo': ('(1,1,0,1,1,d)', 2, 3, 1, 'CRIM4_Q_SIX_LEFT_D4_ODD_B.md', ['B_d=(1,1,0,1,1,d)', r'G(B_d)=2\qquad(d\ge3\text{ odd})']),
    'old_S2two': ('(1,1,d,2)', 2, 3, 1, 'CRIM4_Q_TWO_LEFT_ONES_LEMMAS.md', [r'G(1,1,c,2)=2\quad(c\ge3\text{ odd})']),
    'old_Ktwo': ('(1,1,0,0,0,1,d,1)', 2, 3, 1, 'CRIM4_Q_D4_O_D3_REPLY.md', [r'K^{O3}_d=(1,1,0,0,0,1,d,1)', r'G(K^{O3}_d)=2', r'd\ge3\text{ odd}']),
    'old_Ctwo': ('(1,1,0,0,d,2)', 2, 3, 1, 'CRIM4_Q_LEFT_ZERO_BOUNDARY.md', [r'G(1,1,0,0,d,2)=2\qquad(d\ge3\text{ odd})', 'establishing (6) independently']),
}


def substitute(p, parameter):
    pa, pb = parameter
    return tuple((a * pa, a * pb + b) for a, b in p)


def compact(s):
    return re.sub(r'\s+', '', s)


def imported_contracts(sources):
    records = {}
    for name, (p, value, lower, parity, source, anchors) in CONTRACTS.items():
        text = compact(sources[source])
        for anchor in anchors:
            require(compact(anchor) in text, name + ': missing mathematical source anchor ' + anchor)
        records[name] = {'tuple': p, 'value': value, 'lower_parameter': lower, 'parity': parity, 'source': 'research/' + source, 'source_sha256': SOURCES[source], 'anchors': anchors}
    old_a = compact(sources['CRIM4_Q_ORIGINAL_D3_A_REDUCTION.md'])
    for anchor in [r'A_d=(1,1,0,0,1,1,d,1,1)', r'G(A_d)\ge2\quad(d\ge3\text{ odd})', '(1,1,0,0,1,1,d,1,0)', 'Exactly one by the precise old OAE-prefix theorem']:
        require(compact(anchor) in old_a, 'Old A lower-bound contract missing ' + anchor)
    return records


def contract_call(name, parameter, domain_lower, proved, self_family=None):
    if name in CONTRACTS:
        tup, value, lower, parity, source, _ = CONTRACTS[name]
        origin = 'accepted_fixed_input'
    else:
        require(name in PARENTS, 'Unknown theorem ' + name)
        tup, _, lower, value = PARENTS[name]
        parity, source, origin = 1, None, 'new_theorem'
        require(name in proved or name == self_family, 'Backward or circular theorem use: ' + name)
    target = substitute(position(tup), parameter)
    pa, pb = parameter
    domain = {'input_d_lower': domain_lower, 'input_d_parity': 1, 'parameter_affine': [pa, pb]}
    if lower is not None:
        require(pa >= 0, 'Decreasing unbounded theorem parameter')
        actual_minimum = pa * domain_lower + pb
        require(actual_minimum >= lower, name + ' below accepted lower bound')
        require((pa * domain_lower + pb) % 2 == parity, name + ' wrong parameter parity')
        domain.update({'target_minimum': actual_minimum, 'required_minimum': lower, 'required_parity': parity})
    if name == self_family:
        require(pa == 1 and pb == -2, 'Self reference is not strict d-2 descent')
        require(domain_lower == lower + 2, 'Induction table leaves a gap after its base')
        domain.update({'rank_drop': 1, 'rank': '(d-' + str(lower) + ')/2', 'base_parameter': lower})
    return target, value, {'theorem': name, 'origin': origin, 'target': pretty(target), 'value': value, 'domain': domain, 'source': source}


ZERO = ('zero',)
PLANS = {
    'R': {
        'D1': ('reply', 'M45', 'old_H', (1, 0)),
        'D4': ('reply', 'M12', 'old_J', (1, 0)),
        'D6': ('reply', 'D6', 'R', (1, -2)),
        'M12': ('reply', 'D3', 'old_J', (1, 0)),
        'M45': ('reply', 'D4', 'old_J', (1, 0)),
        'drop': ZERO,
    },
    'S': {
        'D1': ZERO,
        'D2': ('reply', 'D1', 'old_S2row', (1, 0)),
        'D5': ('reply', 'M67', 'old_evenL', (1, 1)),
        'D6': ('reply', 'M12', 'R', (1, 0)),
        'D7': ('reply', 'D7', 'S', (1, -2)),
        'M12': ('reply', 'D5', 'R', (1, 0)),
        'M23': ('direct', 'old_Btwo', (1, 0)),
        'M56': ('reply', 'M56', 'old_Crow', (1, 2)),
        'M67': ('reply', 'M56', 'old_Crow', (1, 2)),
        'drop': ZERO,
    },
    'V': {
        'D1': ('reply', 'D1', 'old_S2two', (1, 0)),
        'D2': ZERO,
        'D5': ('reply', 'D8', 'old_Ktwo', (1, 0)),
        'D6': ZERO, 'D7': ZERO, 'D8': ZERO, 'M12': ZERO,
        'M23': ('reply', 'drop', 'old_Btwo', (1, 0)),
        'M56': ZERO,
        'M67': ('reply', 'M56', 'old_Ctwo', (1, 2)),
        'M78': ('direct', 'S', (1, 2)),
        'drop': ('direct', 'S', (1, 0)),
    },
    'B': {op: ZERO for op in ('D1', 'D3', 'D4', 'D5', 'D6', 'M12', 'M34', 'M45', 'M56', 'M67')},
    'T': dict({op: ZERO for op in ('D1', 'D3', 'D4', 'D5', 'D6', 'D7', 'M12', 'M34', 'M45', 'M56', 'M67')}, M78=('reply', 'D7', 'B', (1, 0))),
}


def check_table(family, text, trans, accept, proved):
    parent_text, lower, theorem_lower, mex_value = PARENTS[family]
    parent = position(parent_text)
    require(compact(family + '_d=' + parent_text) in compact(text), family + ' theorem tuple missing')
    raw = operations(parent, lower)
    data = md_table(text, '| ' + family + ' operation(s)')
    parsed = []
    used = []
    for cells in data:
        group = move_group(cells[0])
        require(bool(group), 'Empty operation group')
        child = position(cells[1])
        for op in group:
            require(op in raw and raw[op] == child, family + ' wrong or illegal child at ' + op)
            used.append(op)
        parsed.append((group, child, cells))
    require(len(used) == len(set(used)) and set(used) == set(raw), family + ' incomplete or repeated operation coverage')
    groups = {}
    for op, child in raw.items():
        groups.setdefault(child, []).append(op)
    require(len(parsed) == len(groups), family + ' incorrect distinct-row count')
    require({tuple(g) for g in groups.values()} == {g for g, _, _ in parsed}, family + ' duplicate grouping mismatch')
    collisions = []
    for (g1, c1, _), (g2, c2, _) in itertools.combinations(parsed, 2):
        solved = equal_on_domain(c1, c2, lower)
        require(solved['solution'] == 'none', family + ' hidden in-domain collision: ' + ','.join(g1) + ' / ' + ','.join(g2))
        collisions.append(dict(solved, left=list(g1), right=list(g2)))
    section_match = re.search(r'^### ' + family + r' profiles[^\n]*\n(.*?)(?=^##|\Z)', text, re.M | re.S)
    require(section_match is not None, family + ' missing profiles section')
    profile_rows = md_table(section_match.group(1), '| ' + (family + ' row' if family in 'RSV' else 'Operation(s)'))
    printed_profiles = {move_group(cells[0]): cells for cells in profile_rows}
    require(len(printed_profiles) == len(profile_rows), 'Repeated profile rows')
    output_rows, edges, calls = [], [], []
    exact_witnesses = {}
    var_count = fixed_count = 0
    for group, child, cells in parsed:
        observed = profile(child, lower, trans)
        if observed['kind'] == 'fixed':
            fixed_count += 1
            fixed_claim = 'The fixed ' + family + ' drop word is `' + observed['word'] + '`, whose final state is ' + str(observed['final']) + '.'
            require(fixed_claim in text, 'Fixed-word claim mismatch')
            require(group not in printed_profiles, 'Fixed word incorrectly counted as EE profile')
        else:
            var_count += 1
            require(group in printed_profiles, family + ' missing profile ' + ','.join(group))
            p = printed_profiles.pop(group)
            expected = [observed['u'], str(observed['q']), str(observed['seed_exponent']), str(observed['r'])]
            if family in 'RSV':
                expected += [str(observed['EE_r'])]
            expected += [observed['v'], str(observed['final'])]
            require(p[1:] == expected, family + ' printed profile mismatch at ' + ','.join(group))
        if family in 'RSV':
            require(int(cells[2]) == observed['final'], family + ' main-table DFA state mismatch')
        plan = PLANS[family][group[0]]
        certification = {'basis': plan[0], 'excludes': mex_value}
        if plan[0] == 'zero':
            require(observed['final'] in accept, family + ' claimed zero is rejecting')
            certification['exact_value'] = 0
            exact_witnesses.setdefault(0, []).append(list(group))
            if family == 'B':
                require(cells[2] == '0', 'B exact-value transcription mismatch')
            if family == 'T':
                require(cells[2] == 'Value 0', 'T zero transcription mismatch')
        else:
            if plan[0] == 'direct':
                _, name, parameter = plan
            else:
                _, op, name, parameter = plan
            target, value, call = contract_call(name, parameter, lower, proved, family if name == family else None)
            calls.append(call)
            certification['contract'] = call
            if plan[0] == 'direct':
                require(child == target, 'Direct exact-value target mismatch')
                require(value != mex_value, 'Exact value fails exclusion')
                require(observed['final'] not in accept, 'Exact positive contract contradicts DFA zero')
                certification['exact_value'] = value
                exact_witnesses.setdefault(value, []).append(list(group))
            else:
                actual_target = apply(child, op, lower)
                require(actual_target == target, family + ' reply target mismatch at ' + ','.join(group))
                require(value == mex_value, family + ' reply has wrong exclusion value')
                require(op in move_group(cells[-1]), family + ' manuscript does not name the checked reply')
                edge = {'source_family': family, 'row': list(group), 'source': pretty(child), 'operation': op, 'target': pretty(target), 'domain_lower': lower, 'target_contract': call}
                edges.append(edge)
                certification['edge'] = edge
        output_rows.append({'operations': list(group), 'child': pretty(child), 'affine_coordinates': [list(x) for x in child], 'dfa': observed, 'certificate': certification})
    require(not printed_profiles, 'Profiles not tied to a complete-table row')
    require(set(PLANS[family]) == {g[0] for g, _, _ in parsed}, 'Certificate plan omitted or added rows')
    require(all(i in exact_witnesses for i in range(mex_value)), 'Missing exact mex witness below the claimed value')
    result = {
        'family': family, 'parent': parent_text,
        'table_domain': {'odd_d_at_least': lower},
        'theorem_domain': {'odd_d_at_least': theorem_lower},
        'counts': {'raw_operations': len(raw), 'distinct_rows': len(parsed), 'affine_pairs': len(collisions), 'variable_EE_profiles': var_count, 'fixed_words': fixed_count, 'reply_edges': len(edges)},
        'raw_operations': [{'operation': op, 'child': pretty(c)} for op, c in raw.items()],
        'rows': output_rows, 'collision_equations': collisions,
        'mex': {'proved_value': mex_value, 'exact_witnesses': exact_witnesses, 'every_row_excludes_claimed_value': True},
    }
    return result, edges, calls


def conjugacy(left, right, left_word, right_word):
    lp, rp = position(left), position(right)
    lw, rw = fixed_word(lp), fixed_word(rp)
    require(lw == left_word and rw == right_word, 'Claimed fixed word differs from complete tuple')
    require(lw[::-1].translate(str.maketrans('EN', 'NE')) == rw, 'Fixed reverse/exchange conjugacy fails')
    rows = []
    current = 0
    for _, b in lp:
        current += b
        rows.append(current)
    conjugate_rows = list(reversed([sum(r >= j for r in rows) for j in range(1, rows[-1] + 1)]))
    increments = [conjugate_rows[0]] + [b - a for a, b in zip(conjugate_rows, conjugate_rows[1:])]
    require(tuple((0, x) for x in increments) == rp, 'Row-length conjugate disagrees')
    return {'left': left, 'right': right, 'left_word': lw, 'right_word': rw, 'left_rows_bottom_to_top': rows, 'right_rows_bottom_to_top': conjugate_rows, 'right_increments': increments, 'preserves_G_reason': 'row and column deletion are exchanged by transpose'}


def named_edge(source, op, target, lower, label):
    actual = apply(position(source), op, lower)
    require(actual == position(target), 'Incorrect application edge ' + label)
    return {'label': label, 'source': source, 'operation': op, 'target': target, 'odd_d_at_least': lower}


def count_claims(proof1, proof2, tables):
    stated = md_table(proof1, '| Table | Domain | Raw operations')
    require(len(stated) == 4, 'Obstruction count table size mismatch')
    total = [0] * 5
    for row, name in zip(stated[:3], ('R', 'S', 'V')):
        c = tables[name]['counts']
        actual = [c[k] for k in ('raw_operations', 'distinct_rows', 'affine_pairs', 'variable_EE_profiles', 'fixed_words')]
        require(row[0] == name and row[1] == 'odd d>=' + str(PARENTS[name][1]), 'Count domain mismatch')
        require([int(x) for x in row[2:]] == actual, 'Public count mismatch for ' + name)
        total = [a + b for a, b in zip(total, actual)]
    require([int(x) for x in stated[-1][2:]] == total == [35, 28, 126, 26, 2], 'Obstruction total count mismatch')
    second = dict((row[0], row[1]) for row in md_table(proof2, '| Object | Count |'))
    terminal_total = {key: sum(tables[name]['counts'][key] for name in ('B', 'T')) for key in ('raw_operations', 'distinct_rows', 'affine_pairs', 'variable_EE_profiles', 'reply_edges')}
    expected = {'Complete new tables / complete mex arguments': '2 / 2', 'Raw operations': str(terminal_total['raw_operations']), 'Rows summed within their tables': str(terminal_total['distinct_rows']), 'Full-domain affine row-pair comparisons': str(terminal_total['affine_pairs']), 'EE profiles': str(terminal_total['variable_EE_profiles']), 'Support reply edges': str(terminal_total['reply_edges']), 'Application/orientation edges': '2'}
    require(second == expected, 'Terminal public proof-object count mismatch')
    require([terminal_total[k] for k in ('raw_operations', 'distinct_rows', 'affine_pairs', 'variable_EE_profiles')] == [26, 22, 111, 22], 'Terminal total denominator mismatch')
    return {'obstruction': {'tables': 3, 'raw_operations': total[0], 'rows': total[1], 'affine_pairs': total[2], 'variable_EE_profiles': total[3], 'fixed_words': total[4], 'public_edges': 17, 'fixed_conjugacies': 2}, 'terminal': {'tables': 2, **terminal_total, 'public_edges': 3}}


def verify(args):
    started = utc()
    proof_dir = pathlib.Path(args.proof_dir).resolve()
    texts = {}
    for name, expected in PROOFS.items():
        data = (proof_dir / name).read_bytes()
        require(sha(data) == expected, 'Frozen proof hash mismatch before reading: ' + name)
        texts[name] = data.decode('utf-8')
    source_texts, retrieval = {}, []
    for name, expected in SOURCES.items():
        argv = ['git', '-C', str(pathlib.Path(args.repo).resolve()), 'show', PIN + ':research/' + name]
        before = utc()
        proc = subprocess.run(argv, stdout=subprocess.PIPE, stderr=subprocess.PIPE, check=False)
        after = utc()
        require(proc.returncode == 0, 'Cannot read fixed source ' + name)
        require(sha(proc.stdout) == expected, 'Fixed source hash mismatch before parsing: ' + name)
        source_texts[name] = proc.stdout.decode('utf-8')
        retrieval.append({'argv': argv, 'utc_start': before, 'utc_end': after, 'exit_code': proc.returncode, 'stdout_sha256': sha(proc.stdout), 'stderr_sha256': sha(proc.stderr)})
    proof1, proof2 = [texts[name] for name in PROOFS]
    bindings1 = dict(re.findall(r'^\| `([^`]+)` \| `([0-9a-f]{64})` \|$', proof1, re.M))
    bindings2 = dict(re.findall(r'^\| research/([^ |]+) \| ([0-9a-f]{64}) \|$', proof2, re.M))
    require(bindings1 == SOURCES, 'Obstruction source-binding appendix mismatch')
    require(bindings2 == {k: SOURCES[k] for k in ('CRIM4_COMPOSITION_GAME.md', 'crim4_family_automaton_check.py')}, 'Terminal source-binding appendix mismatch')
    trans, accept = literal_dfa(source_texts['crim4_family_automaton_check.py'])
    terminal_literal = re.search(r'```text\n(.*?)\n```', proof2, re.S)
    require(terminal_literal and ast.literal_eval(terminal_literal.group(1)) == trans, 'Terminal printed transition table mismatch')
    contracts = imported_contracts(source_texts)
    # These are actual fixed bases. Neither is inferred by extending a table.
    conjugacies = [
        conjugacy('(2,0,0,1,0,3)', '(1,0,0,2,3,0)', 'EENNNENNEEEN', 'ENNNEENEEENN'),
        conjugacy('(1,1,0,0,1,1,1)', '(1,1,1,3,1)', 'ENENNNENENEN', 'ENENENEEENEN'),
    ]
    rtarget, rval, rbase_call = contract_call('old_W', (0, 3), 3, set())
    require(pretty(rtarget) == conjugacies[0]['right'] and rval == 1, 'R3 does not reach the accepted t=3 target')
    starget, sval, sbase_call = contract_call('old_S1', (0, 1), 1, set())
    require(pretty(starget) == conjugacies[1]['left'] and sval == 1, 'S1 differs from the old fixed base')
    require('(2,2,2,3,3,6)' in compact(proof1) and '(1,1,1,3,6,6)' in compact(proof1), 'R3 printed row lengths mismatch')
    tables, public_edges, calls, proved = {}, [], [rbase_call, sbase_call], set()
    for family in ('R', 'S', 'V', 'B', 'T'):
        result, edges, uses = check_table(family, proof1 if family in 'RSV' else proof2, trans, accept, proved)
        tables[family] = result
        public_edges.extend(edges)
        calls.extend(uses)
        proved.add(family)
    A = '(1,1,0,0,1,1,d,1,1)'
    Y = '(1,1,0,1,1,1,d,1,1)'
    RBIG = '(1,1,0,1,1,1,d,1,0)'
    av = named_edge(A, 'M89', PARENTS['V'][0], 3, 'A_to_V')
    yr = named_edge(Y, 'D9', RBIG, 3, 'Y_to_terminal_candidate')
    rt = named_edge(RBIG, 'M12', PARENTS['T'][0], 3, 'terminal_candidate_to_T')
    public_edges += [av, yr, rt]
    counts = count_claims(proof1, proof2, tables)
    require(sum(tables[f]['counts']['reply_edges'] for f in 'RSV') + 1 == 17, 'Obstruction edge denominator mismatch')
    require(tables['T']['counts']['reply_edges'] + 2 == 3, 'Terminal edge denominator mismatch')
    require(len(public_edges) == 20, 'Combined public edge count mismatch')
    # Additional checks are explicitly separate from the advertised 17+3 edges.
    azero = '(1,0,0,1,1,d,1,1)'
    aone = '(1,1,0,0,1,1,d,1,0)'
    supplemental = [named_edge(Y, 'D4', A, 3, 'Y_to_retired_A'), named_edge(A, 'D1', azero, 3, 'old_A_zero_witness'), named_edge(A, 'D9', aone, 3, 'old_A_one_witness')]
    a_zero_profile = profile(position(azero), 3, trans)
    require(a_zero_profile['final'] == 14 and 14 in accept, 'Old A zero witness not zero')
    old_a_rows = md_table(source_texts['CRIM4_Q_ORIGINAL_D3_A_REDUCTION.md'], '| A operation(s) |')
    old_a_map = {move_group(row[0])[0]: row for row in old_a_rows}
    require(position(old_a_map['D1'][1]) == position(azero), 'Old A zero target differs')
    require(position(old_a_map['D9'][1]) == position(aone) and 'Exactly one' in old_a_map['D9'][3], 'Old A exact one premise differs')
    require(position(old_a_map['M89'][1]) == position(PARENTS['V'][0]), 'Old residual M89 row is not the proved V')
    mathematics = {
        'fixed_pin': PIN,
        'proof_sha256': PROOFS,
        'source_sha256': SOURCES,
        'dfa': {'transitions': trans, 'accepting': sorted(accept), 'initial': 0, 'columns': ['E', 'N'], 'interpretation': 'accepting implies G=0; rejecting never assigns an exact positive value'},
        'accepted_contracts': contracts,
        'base_uses': [rbase_call, sbase_call],
        'fixed_conjugacies': conjugacies,
        'tables': tables,
        'theorem_calls': calls,
        'public_edge_ledger': public_edges,
        'supplemental_edges_not_in_public_denominators': supplemental,
        'supplemental_A_zero_profile': a_zero_profile,
        'counts': counts,
        'dependency_order': ['fixed accepted sources', 'actual R3 -> R by strict (d-3)/2 induction for d>=5', 'actual S1 and R -> S by strict (d-1)/2 induction for d>=3', 'S and old exact value-two contracts -> V', 'old A zero/one witnesses and V -> A>=3', 'DFA complete all-P table -> B', 'B and DFA -> T', 'Y D9 -> Rbig M12 -> T=1'],
        'conclusions': {
            'R': {'G': 1, 'odd_d_at_least': 3},
            'S': {'G': 1, 'odd_d_at_least': 1},
            'V': {'G': 2, 'odd_d_at_least': 3},
            'A': {'G_at_least': 3, 'odd_d_at_least': 3, 'exact_G_asserted': False, 'retired_route': 'A=2 as a value-two response from original D3'},
            'B': {'G': 1, 'odd_d_at_least': 3},
            'T': {'G': 1, 'odd_d_at_least': 3},
            'terminal_candidate': {'has_G1_option_via': 'M12', 'exact_G_asserted': False},
            'original_D3': {'exact_G_asserted': False, 'closed_by_these_manuscripts': False},
        },
        'scope': {'new_complete_tables': 5, 'new_complete_mex_arguments': 5, 'parameter_sweeps': 0, 'SG_evaluations': 0, 'recursive_game_trees': 0, 'old_Python_execution': 0, 'historical_checker_results_used_as_premises': 0, 'source_proofs_reproved': False, 'proof_assistant_formalization': False},
    }
    return {'status': 'PASS', 'metadata': {'utc_start': started, 'utc_end': utc(), 'argv': sys.argv, 'repo': str(pathlib.Path(args.repo).resolve()), 'proof_dir': str(proof_dir), 'output': str(pathlib.Path(args.output).resolve()), 'checker_sha256': sha(pathlib.Path(__file__).read_bytes()), 'source_retrieval': retrieval}, 'mathematics_sha256': sha(canon_json(mathematics)), 'mathematics': mathematics}


def main():
    parser = argparse.ArgumentParser()
    parser.add_argument('--repo', required=True)
    parser.add_argument('--proof-dir', required=True)
    parser.add_argument('--output', required=True)
    args = parser.parse_args()
    output = pathlib.Path(args.output)
    require(not output.exists(), 'Refusing to overwrite an earlier execution output')
    result = verify(args)
    output.write_text(json.dumps(result, ensure_ascii=False, indent=2, sort_keys=True) + '\n')
    print(json.dumps({'status': result['status'], 'counts': result['mathematics']['counts'], 'mathematics_sha256': result['mathematics_sha256'], 'output_sha256': sha(output.read_bytes())}, ensure_ascii=False, sort_keys=True))


if __name__ == '__main__':
    main()
