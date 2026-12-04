#!/usr/bin/env python3
"""Independent literal-I audit of exactly the named ROUND46 q=4 target.

Written from the mathematical definitions in ROUND21, ROUND25, ROUND36,
and initial ROUND46.  No earlier scripts, audit results, or drafter scratch
are imported or read.  This is one fixed graph / directed target, not a
parameter sweep and not a proof of an infinite graph family.
"""

from __future__ import annotations

import argparse
import hashlib
import itertools
import json
from fractions import Fraction as Q
from pathlib import Path

def default_repo():
    here = Path(__file__).resolve().parent
    for base in (here, *here.parents):
        for candidate in (base, base / 'open-math-research', base / 'repo'):
            if (candidate / 'research' / 'NARAYANAN_01_ROUND21.md').is_file():
                return candidate
    return here / 'repo'


PARSER = argparse.ArgumentParser(description=__doc__)
PARSER.add_argument('--repo', type=Path, default=default_repo(),
                    help='Directory holding the original research/ source documents.')
PARSER.add_argument('--output-dir', type=Path,
                    default=Path(__file__).resolve().parent / 'r46_fresh_outputs',
                    help='New or existing directory for this run only; no previous outputs are read.')
ARGS = PARSER.parse_args()
REPO = ARGS.repo.resolve()
ARGS.output_dir.mkdir(parents=True, exist_ok=True)
PREFIX = ARGS.output_dir.resolve() / 'r46_fresh'
ORIGINAL_HASHES = {
    'research/NARAYANAN_01_ROUND21.md': '32d36e812c8459f394f013cad0dae6d17d09833884f46c6b4e6d1185b226d25c',
    'research/NARAYANAN_01_ROUND25.md': 'fe4d83b02653843b5836b34bbf829b78f066acd35deefc0bab1f28e274cf703d',
    'research/NARAYANAN_01_ROUND36.md': 'fee706fcdc15583e79548846d4e54c6d4222935cace7e763a93a5e86b698196a',
    'research/NARAYANAN_01_ROUND46.md': '0121d1f2f59176589f91cd7a0098ad3a816f35b52956aab8bfd44c826486b7eb',
}


def canon_cycle(word):
    word = tuple(word)
    return min(word[i:] + word[:i] for i in range(len(word)))


def undirected_cycle(word):
    return min(canon_cycle(word), canon_cycle(tuple(reversed(word))))


def canon_pairs(pairs):
    return tuple(sorted(tuple(sorted(p)) for p in pairs))


def source(odd, even, matching):
    return (tuple(sorted(canon_cycle(c) for c in odd)),
            tuple(sorted(canon_cycle(c) for c in even)),
            canon_pairs(matching))


def target(root, odd, even, matching):
    return (root, *source(odd, even, matching))


def digest(obj):
    return hashlib.sha256(json.dumps(obj, separators=(',', ':')).encode()).hexdigest()


def sid(s):
    return 's_' + digest(s)[:16]


def tid(t):
    return 't_' + digest(t)[:16]


def src_json(s):
    return {'id': sid(s), 'odd_cycles': s[0], 'even_cycles': s[1], 'matching': s[2]}


def tgt_json(t):
    return {'id': tid(t), 'root': t[0], 'odd_cycles': t[1], 'even_cycles': t[2], 'matching': t[3]}


F = set()


def add_edge(a, b):
    assert a != b
    F.add(tuple(sorted((a, b))))


def add_path(word):
    for a, b in zip(word, word[1:]):
        add_edge(a, b)


def add_cycle(word):
    add_path(tuple(word) + (word[0],))


add_path((0, 1, 2, 3, 4))
for branch in ((4, 5, 6, 0), (4, 7, 8, 0), (4, 9, 10, 0)):
    add_path(branch)
add_edge(5, 8)
add_edge(7, 9)
for a, b in itertools.combinations(range(11, 15), 2):
    add_edge(a, b)
for a in range(11):
    for b in range(11, 15):
        add_edge(a, b)
SATELLITES = tuple(tuple(range(v, v + 5)) for v in (15, 20, 25, 30))
for c in SATELLITES:
    add_cycle(c)
    add_edge(0, c[0])
VERTICES = tuple(range(35))
T_CYCLE = (0, 8, 7, 9, 10)
NAMED = target(9, SATELLITES, [(4, 5, 6, 12, 1, 2, 13, 14, 8, 7)], [(0, 10), (3, 11)])


def adjacent(a, b):
    return tuple(sorted((a, b))) in F


def cycle_missing(c):
    return [tuple(sorted((a, b))) for a, b in zip(c, c[1:] + c[:1]) if not adjacent(a, b)]


def phi(even):
    return sum((Q(len(c), 2 * (len(c) - 1)) for c in even), Q(0))


def valid_cover(obj, is_target):
    if is_target:
        root, odd, even, matching = obj
        covered = [root]
    else:
        odd, even, matching = obj
        covered = []
    for c in odd:
        assert len(c) >= 3 and len(c) % 2 == 1 and len(set(c)) == len(c)
        assert not cycle_missing(c)
        covered.extend(c)
    for c in even:
        assert len(c) >= 4 and len(c) % 2 == 0 and len(set(c)) == len(c)
        assert not cycle_missing(c)
        covered.extend(c)
    for a, b in matching:
        assert adjacent(a, b)
        covered.extend((a, b))
    assert sorted(covered) == list(VERTICES)


def induced_cycle(word):
    U = set(word)
    return not cycle_missing(word) and all(sum(adjacent(a, b) for b in U if a != b) == 2 for a in U)


def recover_induced_cycle(U):
    U = set(U)
    if len(U) < 5 or len(U) % 2 == 0:
        return None
    neighbors = {a: sorted(b for b in U if a != b and adjacent(a, b)) for a in U}
    if any(len(ns) != 2 for ns in neighbors.values()):
        return None
    start = min(U)
    word = [start, neighbors[start][0]]
    while True:
        nxt = next(b for b in neighbors[word[-1]] if b != word[-2])
        if nxt == start:
            return undirected_cycle(word) if set(word) == U else None
        if nxt in word:
            return None
        word.append(nxt)


def deletion_matching(cycle, root):
    i = cycle.index(root)
    path = cycle[i + 1:] + cycle[:i]
    return canon_pairs(zip(path[::2], path[1::2]))


def pool_group(t):
    """Full original R25 inverse test, using all matching endpoints."""
    root, odd, even, matching = t
    U = {root} | {v for p in matching for v in p}
    c = recover_induced_cycle(U)
    if c is None or deletion_matching(c, root) != matching:
        return None
    if len(odd) + 1 < 5 or (len(odd) + 1) % 2 != 1:
        return None
    if any(len(q) < 5 or not induced_cycle(q) for q in odd):
        return None
    support = tuple(sorted(U))
    if support != min([support] + [tuple(sorted(q)) for q in odd]):
        return None
    key = (support, odd, even)
    return {'id': 'g_' + digest(key)[:16], 'support': support,
            'selected_cycle_up_to_reversal': c,
            'retained_odd_cycles': odd, 'retained_even_cycles': even,
            'all_root_targets': [tgt_json(target(v, odd, even, deletion_matching(c, v))) for v in sorted(U)]}


ROW_CACHE = {}


def enumerate_row(s):
    """Literal forward construction; no closed degree formula is used."""
    if s in ROW_CACHE:
        return ROW_CACHE[s]
    valid_cover(s, False)
    odd, even, matching = s
    assert len(odd) >= 5 and len(odd) % 2 == 1 and len(matching) >= 1
    channels = []
    raw_edges = {}
    pattern_attempts = []
    K = Q(0)
    W = Q(0)
    for ci, c in enumerate(odd):
        L = len(c)
        A = phi(even) + Q(L + 1, 2 * L)
        beta = Q(1, 4 * L) / A
        endpoints = tuple(v for p in matching for v in p)
        missing_cross = [(x, y) for x in c for y in endpoints if not adjacent(x, y)]
        r = len(missing_cross)
        channel_k = max(Q(0), Q(len(matching)) - Q(r, L)) / A
        channel_edges = set()
        for ri, root in enumerate(c):
            path = c[ri + 1:] + c[:ri]
            for pair in matching:
                for ordered_pair in (pair, tuple(reversed(pair))):
                    word = path + ordered_pair
                    missing = cycle_missing(word)
                    attempt = {'channel_cycle': c, 'root': root, 'borrowed_pair': pair,
                               'ordered_borrowed_pair': ordered_pair, 'proposed_cycle_word': word,
                               'missing_cycle_edges': missing, 'legal': not missing,
                               'actual_targets': []}
                    if not missing:
                        for direction_word in (word, tuple(reversed(word))):
                            new_cycle = canon_cycle(direction_word)
                            out = target(root, odd[:ci] + odd[ci + 1:], even + (new_cycle,),
                                         [p for p in matching if p != pair])
                            valid_cover(out, True)
                            channel_edges.add(out)
                            event = {'channel_cycle': c, 'root': root, 'borrowed_pair': pair,
                                     'ordered_borrowed_pair': ordered_pair, 'new_even_cycle': new_cycle}
                            if out in raw_edges:
                                assert raw_edges[out]['beta'] == beta
                                raw_edges[out]['witnesses'].append(event)
                            else:
                                raw_edges[out] = {'beta': beta, 'channel_index': ci, 'witnesses': [event]}
                            attempt['actual_targets'].append(tid(out))
                    pattern_attempts.append(attempt)
        D = len(channel_edges)
        mass = D * beta
        bound = max(0, 4 * L * len(matching) - 4 * r)
        assert D >= bound
        channels.append({'cycle': c, 'length': L, 'A': A, 'beta': beta,
                         'r_missing_F_cross_edges': r, 'missing_F_cross_edges': missing_cross,
                         'K_channel': channel_k, 'literal_I_degree': D,
                         'original_degree_lower_bound': bound, 'raw_channel_mass': mass,
                         'actual_output_ids': sorted(tid(t) for t in channel_edges)})
        K += channel_k
        W += mass
    assert W == sum((edge['beta'] for edge in raw_edges.values()), Q(0))
    assert W >= K
    qualified = K >= 1
    assert not qualified or W >= 1
    pool_outputs = []
    groups = {}
    for t, edge in raw_edges.items():
        g = pool_group(t)
        if g is not None:
            groups[g['id']] = g
            pool_outputs.append({'target': tgt_json(t), 'group_id': g['id'],
                                 'beta': edge['beta'], 'f': edge['beta'] / W if W else None})
    active_pool_targets = [t for t in raw_edges if (g := pool_group(t)) is not None
                           and g['support'] == tuple(sorted(T_CYCLE)) and t[0] in (9, 10)]
    live_roots = sorted({t[0] for t in active_pool_targets})
    assert len(live_roots) <= 1
    selected = qualified and bool(active_pool_targets)
    exits = []
    loss = Q(0)
    increment = Q(0)
    if selected:
        root = live_roots[0]
        exit_pair = (7, 8) if root == 9 else (7, 9)
        for t, edge in raw_edges.items():
            if t[0] == root and any(w['borrowed_pair'] == exit_pair for w in edge['witnesses']):
                exits.append(t)
        assert exits and not (set(exits) & set(active_pool_targets))
        loss = sum((raw_edges[t]['beta'] / W for t in active_pool_targets), Q(0))
        increment = loss / len(exits)
        final_mass = sum((edge['beta'] / W
                          - (edge['beta'] / W if t in active_pool_targets else Q(0))
                          + (increment if t in exits else Q(0))
                          for t, edge in raw_edges.items()), Q(0))
        assert final_mass == 1
        assert len(exits) * increment == loss
    ledger = {'source': src_json(s), 'matching_size': len(matching), 'Phi_old_even': phi(even),
              'channels': channels, 'K_original': K, 'W_complete': W,
              'original_K_qualified': qualified, 'deduplicated_actual_degree': len(raw_edges),
              'literal_pattern_attempts': pattern_attempts,
              'actual_outputs': [{'target': tgt_json(t), 'beta': edge['beta'],
                                  'f': edge['beta'] / W if qualified else Q(0),
                                  'witnesses': edge['witnesses']}
                                 for t, edge in sorted(raw_edges.items())],
              'all_R25_pool_groups': sorted(groups.values(), key=lambda g: g['id']),
              'all_R25_pool_outputs': pool_outputs,
              'selected_by_C5_rule': selected,
              'active_C5_roots': live_roots,
              'all_withdrawn_live_pool_targets': [tgt_json(t) for t in sorted(active_pool_targets)] if selected else [],
              'all_actual_exit_targets': [tgt_json(t) for t in sorted(exits)],
              'total_loss_once': loss, 'equal_increment_per_exit': increment,
              'final_complete_row_mass': Q(1) if selected else (Q(1) if qualified else None)}
    ROW_CACHE[s] = {'ledger': ledger, 'edges': raw_edges, 'K': K, 'W': W,
                    'qualified': qualified, 'selected': selected, 'loss': loss,
                    'increment': increment, 'withdrawn': set(active_pool_targets) if selected else set(),
                    'exits': set(exits)}
    return ROW_CACHE[s]


def inverse_ledger(t):
    """Every adjacent block, every old direction, every actual even circle."""
    valid_cover(t, True)
    root, retained_odd, evens, retained_matching = t
    assert evens
    total_phi = phi(evens)
    slots = []
    actual_rows = {}
    H = S0 = SK = SW = Q(0)
    for ei, R in enumerate(evens):
        n = len(R)
        beta = Q(1, 4 * (n - 1)) / total_phi
        for bi in range(n):
            rotated = R[bi:] + R[:bi]
            block = canon_pairs([rotated[:2]])[0]
            residual_path = rotated[2:]
            c0 = (root,) + residual_path
            for direction, c in enumerate((canon_cycle(c0), canon_cycle(tuple(reversed(c0))))):
                missing = cycle_missing(c)
                slot = {'even_cycle': R, 'block_index': bi, 'borrowed_block': block,
                        'remaining_directed_path': residual_path, 'old_direction': direction,
                        'reconstructed_odd_cycle': c, 'beta': beta,
                        'missing_old_cycle_edges': missing, 'legal': not missing}
                if missing:
                    S0 += beta
                    slot.update({'status': 'unavailable', 'H_contribution': Q(0), 'S0_contribution': beta,
                                 'SK_contribution': Q(0), 'SW_contribution': Q(0)})
                else:
                    s = source(retained_odd + (c,), evens[:ei] + evens[ei + 1:], retained_matching + (block,))
                    row = enumerate_row(s)
                    assert t in row['edges']
                    assert row['edges'][t]['beta'] == beta
                    assert s not in actual_rows, 'A duplicate actual inverse needs separate surplus accounting.'
                    actual_rows[s] = row
                    kval, wval = row['K'], row['W']
                    f = beta / wval if row['qualified'] else Q(0)
                    slot.update({'source_id': sid(s), 'K_original': kval, 'W_complete': wval,
                                 'qualified': row['qualified'], 'f': f})
                    if not row['qualified']:
                        SK += beta
                        slot.update({'status': 'legal_rejected_K', 'H_contribution': Q(0), 'S0_contribution': Q(0),
                                     'SK_contribution': beta, 'SW_contribution': Q(0)})
                    else:
                        H += f
                        SW += beta - f
                        slot.update({'status': 'qualified', 'H_contribution': f, 'S0_contribution': Q(0),
                                     'SK_contribution': Q(0), 'SW_contribution': beta - f})
                slots.append(slot)
    assert sum((slot['beta'] for slot in slots), Q(0)) == 1
    assert H + S0 + SK + SW == 1
    changes = []
    total_delta = Q(0)
    unchanged_qualified = []
    for s, row in sorted(actual_rows.items()):
        if not row['qualified']:
            continue
        f = row['edges'][t]['beta'] / row['W']
        withdrawn = f if t in row['withdrawn'] else Q(0)
        added = row['increment'] if t in row['exits'] else Q(0)
        delta = added - withdrawn
        total_delta += delta
        entry = {'source_id': sid(s), 'baseline_f': f, 'selected_by_C5_rule': row['selected'],
                 'withdrawn_here': withdrawn, 'added_here': added, 'delta_here': delta,
                 'final_here': f + delta, 'all_row_loss_once': row['loss'],
                 'all_row_exit_count': len(row['exits'])}
        changes.append(entry)
        if not row['selected']:
            unchanged_qualified.append(entry)
    g = pool_group(t)
    new_mass = Q(1) if g is not None and g['support'] == tuple(sorted(T_CYCLE)) and root in (9, 10) else Q(0)
    final_load = H + total_delta + new_mass
    return {'target': tgt_json(t), 'Phi_target_even': total_phi, 'formal_slot_count': len(slots),
            'actual_deduplicated_inverse_rows': len(actual_rows), 'inverse_slots': slots,
            'H_original_normalized_load': H, 'S0_unavailable_slot_mass': S0,
            'SK_legal_original_K_rejected_mass': SK, 'SW_qualified_normalization_release': SW,
            'positive_slack_identity_total': H + S0 + SK + SW,
            'qualified_inverse_changes': changes,
            'unchanged_qualified_inverse_contributions': unchanged_qualified,
            'old_total_Delta': total_delta, 'new_R25_mass_at_this_target': new_mass,
            'total_Delta_including_new_rows': total_delta + new_mass,
            'final_load': final_load, 'final_slack': 1 - final_load,
            'pool_group_if_any': g}


def json_default(x):
    if isinstance(x, Q):
        return str(x)
    raise TypeError(type(x).__name__)


def main():
    for name, expected in ORIGINAL_HASHES.items():
        actual = hashlib.sha256((REPO / name).read_bytes()).hexdigest()
        assert actual == expected, (name, actual, expected)
    valid_cover(NAMED, True)
    assert induced_cycle(T_CYCLE)
    ledger = inverse_ledger(NAMED)
    selected = [x['ledger'] for x in ROW_CACHE.values() if x['selected']]
    payload = {'scope': 'Exactly one named q=4 graph and directed target; no parameter sweep.',
               'source_document_hashes_verified_before_computation': ORIGINAL_HASHES,
               'graph': {'vertices': VERTICES, 'F_edges': sorted(F), 'q': 4,
                         'ordinary_vertices': (11, 12, 13, 14), 'satellite_directions': SATELLITES},
               'recipe': {'new_weight_per_direction_at_each_of_roots_9_and_10': Q(1, 2),
                          'withdrawal': 'All actual live T pool edges at roots 9 or 10 of each qualified row; once per row.',
                          'root_9_exit_pair': (7, 8), 'root_10_exit_pair': (7, 9),
                          'restoration': 'Equal increments on all actual I edges at that root borrowing its designated pair.'},
               'named_target_ledger': ledger,
               'complete_actual_inverse_row_ledgers': [x['ledger'] for _, x in sorted(ROW_CACHE.items())],
               'selected_row_ids': [x['source']['id'] for x in selected],
               'method': ['Canonicalize directed cycles only by rotation; reversal stays distinct.',
                          'Enumerate two matching-endpoint orders and both new cycle directions at every root of every odd cycle.',
                          'Reject missing-F cycle edges literally; deduplicate actual target objects.',
                          'Compute original r and K separately from actual degrees.',
                          'W includes every deduplicated actual odd-channel edge, including zero-degree channels.',
                          'Enumerate every actual even-cycle adjacent block and both reconstructed old directions.',
                          'Keep every unchanged original-K-qualified inverse in H and final load.']}
    Path(str(PREFIX) + '_ledger.json').write_text(json.dumps(payload, indent=2, default=json_default) + '\n')
    lines = [
        '# Independent ROUND46 named q=4 literal-I audit', '',
        'Scope: exactly the supplied graph and actual directed target. No earlier audit, verifier, result, or drafter scratch was read. No infinite-family claim is made.', '',
        '## Target and exact column ledger', '',
        f"Target ID: `{tid(NAMED)}`. Root 9; matching (0,10),(3,11); even circle (4,5,6,12,1,2,13,14,8,7); four ascending satellite C5 directions.", '',
        '| Quantity | Exact value |', '| --- | ---: |',
    ]
    for name in ('formal_slot_count', 'actual_deduplicated_inverse_rows', 'H_original_normalized_load',
                 'S0_unavailable_slot_mass', 'SK_legal_original_K_rejected_mass',
                 'SW_qualified_normalization_release', 'positive_slack_identity_total',
                 'old_total_Delta', 'new_R25_mass_at_this_target', 'final_load', 'final_slack'):
        lines.append(f'| {name} | {ledger[name]} |')
    lines += ['', '## Every adjacent block and old direction', '',
              '| Block | Old direction | Legal | K | Complete W | Status | Original f |',
              '| --- | ---: | --- | ---: | ---: | --- | ---: |']
    for x in ledger['inverse_slots']:
        lines.append(f"| {x['borrowed_block']} | {x['old_direction']} | {x['legal']} | {x.get('K_original', '—')} | {x.get('W_complete', '—')} | {x['status']} | {x.get('f', 0)} |")
    lines += ['', '## Selected old rows: all groups and exits', '']
    for x in selected:
        lines += [f"### {x['source']['id']}", '',
                  f"Odd cycles: {x['source']['odd_cycles']}. Matching: {x['source']['matching']}.", '',
                  f"K={x['K_original']}; complete W={x['W_complete']}; literal odd-channel degrees={[c['literal_I_degree'] for c in x['channels']]}; total actual degree={x['deduplicated_actual_degree']}.", '',
                  f"All R25 pool groups: {len(x['all_R25_pool_groups'])}; all pool outputs: {len(x['all_R25_pool_outputs'])}; withdrawn live outputs: {len(x['all_withdrawn_live_pool_targets'])}; actual exits: {len(x['all_actual_exit_targets'])}.", '',
                  f"Total loss counted once={x['total_loss_once']}; equal increment on each exit={x['equal_increment_per_exit']}; complete final row mass={x['final_complete_row_mass']}.", '',
                  '| Group | Actual retained even circles |', '| --- | --- |']
        for g in x['all_R25_pool_groups']:
            lines.append(f"| {g['id']} | {g['retained_even_cycles']} |")
        lines += ['', '| Exit target | Root | Actual even circles | Matching |', '| --- | ---: | --- | --- |']
        for t in x['all_actual_exit_targets']:
            lines.append(f"| {t['id']} | {t['root']} | {t['even_cycles']} | {t['matching']} |")
        lines.append('')
    lines += ['## Complete qualified inverse contributions at the named target', '',
              '| Actual old row | Baseline f | Selected | Added | Withdrawn | Final contribution |',
              '| --- | ---: | --- | ---: | ---: | ---: |']
    for x in ledger['qualified_inverse_changes']:
        lines.append(f"| {x['source_id']} | {x['baseline_f']} | {x['selected_by_C5_rule']} | {x['added_here']} | {x['withdrawn_here']} | {x['final_here']} |")
    lines += ['', '## Definitions and coverage', '',
              'The original gate is K>=1, with r equal to missing-F cross edges from each odd cycle to all old matching endpoints. The literal row enumeration independently computes degrees and complete W; W never replaces the K gate. Each original cap is beta=1/(4 L A), A=Phi(old even)+(L+1)/(2L). The normalized current edge is beta/W for qualified rows.', '',
              'S0 sums beta over unavailable directed inverse slots; SK sums beta over legal but original-K-rejected inverse rows; SW sums beta−beta/W over qualified inverses. The report checks H+S0+SK+SW=1 with exact rational arithmetic. No nonqualified inverse is silently counted as an admitted row, and no unchanged qualified inverse is removed from the receiving column.', '',
              'The JSON contains every formal inverse slot and its legality failure, every actual inverse row and every odd channel, all literal cross-pattern attempts, every deduplicated actual output, full R25 tests, every selected row’s full pool groups (including their five actual root targets), exits, and exact weights.', '',
              'This named control verifies only the displayed local outcome. It does not prove a common flow for every actual residual cover, any unbounded parameter range, or the Narayanan conjecture.', '']
    Path(str(PREFIX) + '_report.md').write_text('\n'.join(lines))
    summary = {'target_id': tid(NAMED), 'formal_slots': ledger['formal_slot_count'],
               'actual_inverse_rows': ledger['actual_deduplicated_inverse_rows'],
               'qualified_rows': len(ledger['qualified_inverse_changes']),
               'selected_rows': len(selected),
               'H': ledger['H_original_normalized_load'],
               'S0': ledger['S0_unavailable_slot_mass'],
               'SK': ledger['SK_legal_original_K_rejected_mass'],
               'SW': ledger['SW_qualified_normalization_release'],
               'Delta': ledger['old_total_Delta'],
               'final_load': ledger['final_load'], 'final_slack': ledger['final_slack'],
               'selected_row_summaries': [{'id': x['source']['id'], 'K': x['K_original'], 'W': x['W_complete'],
                                          'degrees': [c['literal_I_degree'] for c in x['channels']],
                                          'pool_groups': len(x['all_R25_pool_groups']),
                                          'pool_outputs': len(x['all_R25_pool_outputs']),
                                          'exits': len(x['all_actual_exit_targets']),
                                          'loss': x['total_loss_once'], 'increment': x['equal_increment_per_exit']}
                                         for x in selected]}
    print(json.dumps(summary, indent=2, default=json_default))


if __name__ == '__main__':
    main()
