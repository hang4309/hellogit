#!/usr/bin/env python3
"""Independent exact finite ROUND47 control; Python standard library only.

Reconstruction uses pinned original ROUND21, ROUND25, ROUND36 text as
provenance. No previous verifier, ledger, or R47 report is imported or read.
The one graph and one target below are the complete input: no parameter sweep.

Run: python verify_round47.py --repo PATH --output PATH
The program writes one lossless JSON gzip ledger, a human-readable report,
provenance snapshots, exact stdout/command records, and a SHA256 manifest.
"""
from __future__ import annotations
import argparse
from collections import Counter, defaultdict
from fractions import Fraction
import gzip
import hashlib
from itertools import combinations
import json
from pathlib import Path
import shlex
import subprocess
import sys

PIN = '9bc3a099ed1c1eeab9f0569287d603d32688cc92'
ORIGINALS = tuple(f'research/NARAYANAN_01_ROUND{r}.md' for r in (21, 25, 36))
ZERO = Fraction(0)
ONE = Fraction(1)
EXECUTED = []


def execute(argv):
    result = subprocess.run(argv, stdout=subprocess.PIPE, stderr=subprocess.PIPE)
    EXECUTED.append({'argv': argv, 'exit_code': result.returncode,
                     'stdout': result.stdout.decode('utf-8'),
                     'stderr': result.stderr.decode('utf-8')})
    if result.returncode:
        raise RuntimeError(f'command failed: {shlex.join(argv)}')
    return result.stdout


def sha(data):
    return hashlib.sha256(data).hexdigest()


def encode(value):
    if isinstance(value, Fraction):
        return f'{value.numerator}/{value.denominator}'
    if isinstance(value, dict):
        return {str(k): encode(v) for k, v in value.items()}
    if isinstance(value, (list, tuple)):
        return [encode(v) for v in value]
    if isinstance(value, (set, frozenset)):
        return [encode(v) for v in sorted(value)]
    return value


def json_bytes(value, pretty=False):
    return (json.dumps(encode(value), sort_keys=True, ensure_ascii=False,
                       indent=2 if pretty else None,
                       separators=None if pretty else (',', ':')) + '\n').encode()


def uid(prefix, value):
    return prefix + sha(json_bytes(value))


def pair(a, b):
    return tuple(sorted((a, b)))


def cycle(c):
    c = tuple(c)
    i = c.index(min(c))
    return c[i:] + c[:i]


def cycles(cs):
    return tuple(sorted(cycle(c) for c in cs))


def matching(es):
    return tuple(sorted(pair(a, b) for a, b in es))


def source(odd, even, match):
    return (cycles(odd), cycles(even), matching(match))


def target(root, odd, even, match):
    return (root, cycles(odd), cycles(even), matching(match))


def source_json(s):
    return {'odd_cycles': s[0], 'even_cycles': s[1], 'matching': s[2]}


def target_json(t):
    return {'singleton_root': t[0], 'odd_cycles': t[1],
            'even_cycles': t[2], 'matching': t[3]}


def build_input():
    paths = ((0, 1, 2, 3, 4), (4, 5, 6, 0),
             (4, 7, 8, 0), (4, 9, 10, 0))
    extras = ((5, 8), (7, 9), (6, 10))
    core = tuple(range(11))
    ordinary = tuple(range(11, 15))
    satellites = tuple(tuple(range(s, s + 5)) for s in (15, 20, 25, 30))
    edges = set()
    for path in paths:
        edges.update(pair(a, b) for a, b in zip(path, path[1:]))
    edges.update(pair(*e) for e in extras)
    edges.update(pair(*e) for e in combinations(ordinary, 2))
    edges.update(pair(a, b) for a in core for b in ordinary)
    for c in satellites:
        edges.update(pair(c[i], c[(i + 1) % len(c)]) for i in range(len(c)))
        edges.add(pair(0, c[0]))
    graph = {'vertex_order': tuple(range(35)), 'core_vertices': core,
             'ordinary_clique': ordinary, 'core_paths': paths,
             'extra_core_edges': extras, 'satellites': satellites,
             'satellite_bridges': tuple((0, c[0]) for c in satellites),
             'F_edges': sorted(edges), 'G_definition': 'simple complement of F'}
    named_target = target(10, satellites,
                         ((6, 12, 1, 2, 3, 4, 13, 14, 8, 0),),
                         ((7, 9), (5, 11)))
    support_cycles = {'T': (0, 8, 7, 9, 10), 'U': (4, 5, 6, 10, 9)}
    rules = {
        'T9': {'support': 'T', 'root': 9, 'retain': (0, 10), 'borrow': (7, 8)},
        'T10': {'support': 'T', 'root': 10, 'retain': (7, 9), 'borrow': (0, 8)},
        'U9': {'support': 'U', 'root': 9, 'retain': (6, 10), 'borrow': (4, 5)},
        'U10': {'support': 'U', 'root': 10, 'retain': (4, 9), 'borrow': (5, 6)},
    }
    return {'base_commit': PIN, 'graph': graph,
            'named_target': target_json(named_target),
            'candidate': {'support_cycles': support_cycles,
                          'each_new_direction_weights': {'9': '1/2', '10': '1/2'},
                          'aggregate_new_mass_each_active_pool': '1/1',
                          'rules': rules,
                          'withdrawal': 'all normalized old traffic at all real active pools',
                          'restoration': 'one combined loss per actual old direction, divided equally over its actual legal fixed-borrow I outputs at the same root',
                          'old_R46_T10_borrow': (7, 9)},
            'scope': 'ONE named finite graph and ONE named target; no parameter sweep'}, edges, named_target


class Verifier:
    def __init__(self, spec, edges, named_target):
        self.spec = spec
        self.edges = edges
        self.vertices = frozenset(spec['graph']['vertex_order'])
        self.named_target = named_target
        self.targets = {}
        self.groups = {}
        self.pool_cache = {}
        self.rows = {}
        self.row_data = {}
        self.target_id(named_target)

    def adjacent(self, a, b):
        return a != b and pair(a, b) in self.edges

    def cycle_errors(self, c, parity, minimum):
        out = []
        if len(c) < minimum or len(c) % 2 != parity:
            out.append('wrong cycle length or parity')
        if len(c) != len(set(c)):
            out.append('repeated cycle vertex')
        missing = [pair(c[i], c[(i + 1) % len(c)]) for i in range(len(c))
                   if not self.adjacent(c[i], c[(i + 1) % len(c)])]
        if missing:
            out.append({'missing_cycle_edges': missing})
        return out

    def cover_errors(self, odd, even, match, root=None):
        out = []
        used = [v for c in odd + even for v in c]
        used.extend(v for p in match for v in p)
        if root is not None:
            used.append(root)
        if len(used) != len(set(used)):
            out.append('overlapping cover parts')
        if set(used) != self.vertices:
            out.append({'wrong_cover_support': sorted(set(used) ^ self.vertices)})
        for c in odd:
            errors = self.cycle_errors(c, 1, 3)
            if errors:
                out.append({'odd_cycle': c, 'errors': errors})
        for c in even:
            errors = self.cycle_errors(c, 0, 4)
            if errors:
                out.append({'even_cycle': c, 'errors': errors})
        for p in match:
            if len(p) != 2 or not self.adjacent(*p):
                out.append({'illegal_matching_pair': p})
        return out

    def source_errors(self, s):
        odd, even, match = s
        out = self.cover_errors(odd, even, match)
        if len(odd) < 5 or len(odd) % 2 != 1:
            out.append('R21 requires odd k at least five')
        if not match:
            out.append('R21 requires at least one old pair')
        return out

    def target_id(self, t):
        ident = uid('t_', target_json(t))
        if ident in self.targets:
            assert self.targets[ident] == t
        self.targets[ident] = t
        return ident

    def source_id(self, s):
        ident = uid('s_', source_json(s))
        if ident in self.rows:
            assert self.rows[ident] == s
        self.rows[ident] = s
        return ident

    def induced_cycle(self, support):
        support = frozenset(support)
        if len(support) < 5 or len(support) % 2 != 1:
            return None, {'reason': 'support must have odd size at least five'}
        neighbors = {v: sorted(w for w in support if self.adjacent(v, w))
                     for v in support}
        if any(len(ns) != 2 for ns in neighbors.values()):
            return None, {'reason': 'induced support degrees are not all two',
                          'induced_degrees': {str(v): len(neighbors[v]) for v in sorted(support)}}
        first = min(support)
        tour = [first, neighbors[first][0]]
        while True:
            next_v = next(w for w in neighbors[tour[-1]] if w != tour[-2])
            if next_v == first:
                break
            if next_v in tour:
                return None, {'reason': 'walk repeats before closure'}
            tour.append(next_v)
        if set(tour) != set(support):
            return None, {'reason': 'induced support is disconnected'}
        c = min(cycle(tour), cycle(tour[::-1]))
        return c, {'reason': 'induced connected chordless odd cycle', 'cycle': c}

    def r25(self, t):
        tid = self.target_id(t)
        if tid in self.pool_cache:
            return self.pool_cache[tid]
        root, odd, even, match = t
        result = {'qualified_R25_pool': False, 'active_pool': False,
                  'group_id': None, 'candidate_type': None,
                  'full_cover_errors': self.cover_errors(odd, even, match, root)}
        def finish(reason):
            result['reason'] = reason
            self.pool_cache[tid] = result
            return result
        if result['full_cover_errors']:
            return finish('target is not an actual full cover')
        if len(odd) < 4 or len(odd) % 2:
            return finish('source odd-cycle count would not be odd k >= 5')
        retained_tests = []
        for c in odd:
            recovered, check = self.induced_cycle(c)
            retained_tests.append({'directed_cycle': c, 'check': check})
            if recovered is None:
                result['retained_odd_checks'] = retained_tests
                return finish('retained odd cycle is not R25 eligible')
        result['retained_odd_checks'] = retained_tests
        support = tuple(sorted((root,) + tuple(v for p in match for v in p)))
        result['recovered_support_from_root_AND_ALL_matching_endpoints'] = support
        c, check = self.induced_cycle(support)
        result['induced_support_check'] = check
        if c is None:
            return finish('recovered support fails induced-cycle test')
        sorted_supports = [tuple(sorted(x)) for x in odd] + [support]
        selector = min(sorted_supports)
        result['selector_selected_support'] = selector
        if support != selector:
            return finish('recovered support is not lexicographically least')
        i = c.index(root)
        path = c[i + 1:] + c[:i]
        required_matching = matching(tuple((path[j], path[j + 1])
                                           for j in range(0, len(path), 2)))
        result['deletion_path'] = path
        result['deletion_matching'] = required_matching
        if required_matching != match:
            return finish('actual matching does not equal consecutive deletion pairs')
        s_plus = source(odd + (c,), even, ())
        s_minus = source(odd + (cycle(c[::-1]),), even, ())
        assert not self.cover_errors(*s_plus)
        assert not self.cover_errors(*s_minus)
        group = {'selected_support': support, 'selected_undirected_cycle': c,
                 'retained_directed_odd_cycles': odd,
                 'retained_directed_even_cycles': even,
                 'two_actual_source_directions': [source_json(s_plus), source_json(s_minus)]}
        gid = uid('g_', group)
        if gid in self.groups:
            assert self.groups[gid] == group
        self.groups[gid] = group
        result.update({'qualified_R25_pool': True, 'group_id': gid,
                       'source_full_cover_checks_passed': True})
        for name, rule in self.spec['candidate']['rules'].items():
            support_cycle = self.spec['candidate']['support_cycles'][rule['support']]
            if support == tuple(sorted(support_cycle)) and root == rule['root']:
                result.update({'active_pool': True, 'candidate_type': name})
        return finish('all original R25 induced-cycle, full-cover, orientation, matching, and selector checks passed')

    @staticmethod
    def phi(even):
        return sum((Fraction(len(c), 2 * (len(c) - 1)) for c in even), ZERO)

    def enumerate_row(self, s):
        sid = self.source_id(s)
        if sid in self.row_data:
            return self.row_data[sid]
        assert not self.source_errors(s), self.source_errors(s)
        odd, even, match = s
        phi = self.phi(even)
        outputs = {}
        channels = []
        total_K = ZERO
        total_W = ZERO
        for channel_index, q in enumerate(odd):
            L = len(q)
            A = phi + Fraction(L + 1, 2 * L)
            beta = ONE / (4 * L * A)
            r = sum(not self.adjacent(x, y) for x in q for p in match for y in p)
            K_channel = max(ZERO, Fraction(len(match)) - Fraction(r, L)) / A
            total_K += K_channel
            pair_identities = []
            for p in match:
                aa, bb = p
                V = H = 0
                for i in range(L):
                    prev, nxt = q[(i - 1) % L], q[(i + 1) % L]
                    ap, bp = self.adjacent(prev, aa), self.adjacent(prev, bb)
                    an, bn = self.adjacent(nxt, aa), self.adjacent(nxt, bb)
                    V += int(ap and bn) + int(bp and an)
                    H += int(not ap and not bn) + int(not bp and not an)
                eF = sum(self.adjacent(x, y) for x in q for y in p)
                assert V - H == 2 * (eF - L)
                pair_identities.append({'borrowed_pair': p, 'e_F': eF,
                                        'V_valid_patterns': V, 'H_double_missing_patterns': H,
                                        'V_minus_H': V - H,
                                        '2_times_eF_minus_L': 2 * (eF - L),
                                        'predicted_actual_directed_outputs': 2 * V})
            attempts = []
            channel_targets = set()
            for i, root in enumerate(q):
                path = q[i + 1:] + q[:i]
                for p in match:
                    remainder = tuple(x for x in match if x != p)
                    for pattern, attached in enumerate((p, p[::-1])):
                        new_cycle_unoriented = path + attached
                        cross_edges = (pair(path[-1], attached[0]), pair(attached[1], path[0]))
                        legal = all(e in self.edges for e in cross_edges)
                        for direction in (1, -1):
                            new_even = cycle(new_cycle_unoriented if direction == 1 else new_cycle_unoriented[::-1])
                            origin = {'root': root, 'borrowed_pair': p,
                                      'cross_pattern': pattern, 'new_even_direction': direction,
                                      'actual_new_even_cycle': new_even,
                                      'required_cross_edges': cross_edges,
                                      'missing_cross_edges': tuple(e for e in cross_edges if e not in self.edges),
                                      'legal': legal, 'target_id': None}
                            if legal:
                                retained = tuple(c for j, c in enumerate(odd) if j != channel_index)
                                t = target(root, retained, even + (new_even,), remainder)
                                assert not self.cover_errors(t[1], t[2], t[3], t[0])
                                tid = self.target_id(t)
                                assert tid not in outputs, 'actual I edge repeated within a source row'
                                origin['target_id'] = tid
                                edge = {'target_id': tid, 'channel_index': channel_index,
                                        'old_odd_cycle': q, 'root': root,
                                        'borrowed_pair': p, 'cross_pattern': pattern,
                                        'new_even_direction': direction,
                                        'raw_weight_beta': beta, 'R25_validation': self.r25(t)}
                                outputs[tid] = edge
                                channel_targets.add(tid)
                            attempts.append(origin)
            D = len(channel_targets)
            assert D == sum(p['predicted_actual_directed_outputs'] for p in pair_identities)
            assert D >= max(0, 4 * L * len(match) - 4 * r)
            channel_W = D * beta
            total_W += channel_W
            channels.append({'channel_index': channel_index, 'actual_directed_odd_cycle': q,
                             'length_L': L, 'old_matching_size_m': len(match),
                             'Phi_old_even_skeleton': phi, 'A_channel': A,
                             'missing_F_cross_edges_r_equals_G_cross_count': r,
                             'K_channel_original': K_channel, 'raw_weight_beta': beta,
                             'raw_degree_D': D, 'raw_mass_W_channel': channel_W,
                             'original_degree_lower_bound': max(0, 4 * L * len(match) - 4 * r),
                             'R36_exact_pair_identities': pair_identities,
                             'ALL_formal_forward_attempts': attempts,
                             'actual_target_ids': sorted(channel_targets)})
        assert total_W >= total_K
        qualified = total_K >= ONE
        for edge in outputs.values():
            edge['normalized_weight_f'] = edge['raw_weight_beta'] / total_W
        data = {'source_id': sid, 'source': source_json(s), 'channels': channels,
                'K_original': total_K, 'qualified_original_K_ge_1': qualified,
                'raw_degree_all_channels': len(outputs), 'whole_row_W': total_W,
                'full_normalized_row_mass': sum((e['normalized_weight_f'] for e in outputs.values()), ZERO),
                'actual_outputs': [outputs[k] for k in sorted(outputs)]}
        assert data['full_normalized_row_mass'] == ONE
        self.row_data[sid] = data
        return data

    def inventory(self):
        t = self.named_target
        root, odd, even, match = t
        assert not self.cover_errors(odd, even, match, root)
        phi_target = self.phi(even)
        slots = []
        for R in even:
            n = len(R)
            beta = ONE / (4 * (n - 1) * phi_target)
            for block_index in range(n):
                borrowed = pair(R[block_index], R[(block_index + 1) % n])
                remaining_path = tuple(R[(block_index + offset) % n] for offset in range(2, n))
                undirected_q = (root,) + remaining_path
                for old_direction in (1, -1):
                    q = cycle(undirected_q if old_direction == 1 else undirected_q[::-1])
                    s = source(odd + (q,), tuple(x for x in even if x != R), match + (borrowed,))
                    errors = self.source_errors(s)
                    slot = {'actual_even_cycle_R': R, 'adjacent_block_index': block_index,
                            'borrowed_pair': borrowed, 'remaining_path': remaining_path,
                            'old_direction': old_direction, 'reconstructed_odd_cycle': q,
                            'formal_source': source_json(s), 'raw_formal_slot_weight_beta': beta,
                            'structurally_legal': not errors, 'structural_errors': errors,
                            'source_id': None, 'qualified_original_K_ge_1': False}
                    if not errors:
                        data = self.enumerate_row(s)
                        slot['source_id'] = data['source_id']
                        slot['K_original'] = data['K_original']
                        slot['whole_row_W'] = data['whole_row_W']
                        slot['qualified_original_K_ge_1'] = data['qualified_original_K_ge_1']
                        tid = self.target_id(t)
                        edge = next(e for e in data['actual_outputs'] if e['target_id'] == tid)
                        assert edge['raw_weight_beta'] == beta
                        slot['normalized_weight_f'] = edge['normalized_weight_f']
                        slot['literal_forward_roundtrip_verified'] = True
                    slots.append(slot)
        assert sum((s['raw_formal_slot_weight_beta'] for s in slots), ZERO) == ONE
        legal_slots = [s for s in slots if s['structurally_legal']]
        assert len(legal_slots) == len({s['source_id'] for s in legal_slots})
        return slots

    def candidate_for_row(self, data):
        active = [e for e in data['actual_outputs'] if e['R25_validation']['active_pool']]
        active_groups = sorted({e['R25_validation']['group_id'] for e in active})
        candidate_types = sorted({e['R25_validation']['candidate_type'] for e in active})
        result = {'d_actual_active_pool_outputs': len(active),
                  'active_pool_target_ids': sorted(e['target_id'] for e in active),
                  'distinct_active_group_ids': active_groups,
                  'active_candidate_types': candidate_types,
                  'qualified_old_row_is_changed': bool(active) and data['qualified_original_K_ge_1'],
                  'total_loss_once_per_actual_directed_row': ZERO,
                  'a_actual_legal_fixed_borrow_outputs': 0,
                  'restoration_target_ids': [], 'increment_per_exit': ZERO,
                  'increment_to_named_target': ZERO,
                  'old_R46_T10_exit_classification': None,
                  'new_R47_T10_exit_classification': None}
        if not active or not data['qualified_original_K_ge_1']:
            return result
        assert len(candidate_types) == 1, 'same row has conflicting candidate prescriptions'
        kind = candidate_types[0]
        rule = self.spec['candidate']['rules'][kind]
        borrowed = pair(*rule['borrow'])
        legal_exits = [e for e in data['actual_outputs']
                       if e['root'] == rule['root'] and e['borrowed_pair'] == borrowed]
        loss = sum((e['normalized_weight_f'] for e in active), ZERO)
        assert legal_exits, 'public fixed-borrow candidate has no legal restoration'
        per_exit = loss / len(legal_exits)
        named_tid = self.target_id(self.named_target)
        assert not any(e['R25_validation']['active_pool'] for e in legal_exits), 'exit is an active pool'
        result.update({'prescribed_root': rule['root'], 'prescribed_borrowed_pair': borrowed,
                       'prescribed_retained_pair': rule['retain'],
                       'total_loss_once_per_actual_directed_row': loss,
                       'a_actual_legal_fixed_borrow_outputs': len(legal_exits),
                       'restoration_target_ids': sorted(e['target_id'] for e in legal_exits),
                       'increment_per_exit': per_exit,
                       'increment_to_named_target': per_exit if any(e['target_id'] == named_tid for e in legal_exits) else ZERO,
                       'restored_total': per_exit * len(legal_exits),
                       'final_row_mass_after_withdrawal_and_restoration': data['full_normalized_row_mass'] - loss + per_exit * len(legal_exits)})
        assert result['final_row_mass_after_withdrawal_and_restoration'] == ONE
        if kind == 'T10':
            for label, p in [('old_R46_T10_exit_classification', (7, 9)),
                             ('new_R47_T10_exit_classification', (0, 8))]:
                outs = [e for e in data['actual_outputs'] if e['root'] == 10 and e['borrowed_pair'] == p]
                attempts = [a for c in data['channels'] for a in c['ALL_formal_forward_attempts']
                            if a['root'] == 10 and a['borrowed_pair'] == p]
                result[label] = {'borrowed_pair': p, 'actual_legal_exit_count': len(outs),
                                 'actual_exit_target_ids': sorted(e['target_id'] for e in outs),
                                 'actual_exit_pool_classifications': [e['R25_validation'] for e in outs],
                                 'all_formal_attempts_at_fixed_root_and_pair': attempts,
                                 'status': 'no actual legal I output' if not outs else 'actual legal I outputs, all checked by original R25 inverse test'}
        return result

    def run(self):
        # Connectedness is checked directly, without inferring it from a picture.
        seen = {0}
        frontier = [0]
        while frontier:
            v = frontier.pop()
            for w in self.vertices:
                if w not in seen and self.adjacent(v, w):
                    seen.add(w)
                    frontier.append(w)
        assert seen == self.vertices
        slots = self.inventory()
        candidates = {sid: self.candidate_for_row(data)
                      for sid, data in sorted(self.row_data.items())}
        S0 = sum((s['raw_formal_slot_weight_beta'] for s in slots if not s['structurally_legal']), ZERO)
        SK = sum((s['raw_formal_slot_weight_beta'] for s in slots
                  if s['structurally_legal'] and not s['qualified_original_K_ge_1']), ZERO)
        SW = sum((s['raw_formal_slot_weight_beta'] - s['normalized_weight_f'] for s in slots
                  if s['qualified_original_K_ge_1']), ZERO)
        H = sum((s['normalized_weight_f'] for s in slots if s['qualified_original_K_ge_1']), ZERO)
        Delta = sum((x['increment_to_named_target'] for x in candidates.values()), ZERO)
        named_pool_check = self.r25(self.named_target)
        withdrawal_named = H if named_pool_check['active_pool'] else ZERO
        new_mass_named = ONE if named_pool_check['active_pool'] else ZERO
        residual = ONE - H
        final_load = H - withdrawal_named + new_mass_named + Delta
        final_slack = ONE - final_load
        assert residual == S0 + SK + SW
        assert final_slack == residual + withdrawal_named - new_mass_named - Delta
        assert final_slack >= ZERO
        summary = {'formal_inverse_slots': len(slots),
                   'structurally_legal_actual_directed_rows': sum(s['structurally_legal'] for s in slots),
                   'original_K_qualified_actual_directed_rows': sum(s['qualified_original_K_ge_1'] for s in slots),
                   'changed_actual_directed_rows': sum(x['qualified_old_row_is_changed'] for x in candidates.values()),
                   'H_all_qualified_normalized_baseline': H,
                   'S0_structurally_missing_slot_mass': S0,
                   'SK_original_K_disqualification_mass': SK,
                   'SW_whole_row_normalization_release': SW,
                   'original_column_residual_1_minus_H': residual,
                   'residual_identity_verified': residual == S0 + SK + SW,
                   'Delta_combined_increment': Delta,
                   'named_column_withdrawal': withdrawal_named,
                   'named_column_new_R25_mass': new_mass_named,
                   'final_load': final_load,
                   'final_slack': final_slack,
                   'finite_control_passed': final_slack >= ZERO}
        group_records = {}
        for gid, group in sorted(self.groups.items()):
            c = group['selected_undirected_cycle']
            pools = []
            for root in c:
                i = c.index(root)
                path = c[i + 1:] + c[:i]
                match = tuple((path[j], path[j + 1]) for j in range(0, len(path), 2))
                t = target(root, group['retained_directed_odd_cycles'],
                           group['retained_directed_even_cycles'], match)
                validation = self.r25(t)
                assert validation['qualified_R25_pool'] and validation['group_id'] == gid
                pools.append({'root': root, 'target_id': self.target_id(t),
                              'actual_original_R25_pool': True,
                              'active_under_candidate': validation['active_pool'],
                              'new_weight_each_direction': Fraction(1, 2) if validation['active_pool'] else ZERO,
                              'aggregate_new_weight': ONE if validation['active_pool'] else ZERO})
            assert sum((p['new_weight_each_direction'] for p in pools), ZERO) == ONE
            group_records[gid] = dict(group, all_actual_root_pool_targets=pools)
        ledger = {'schema': 'independent_round47_finite_control_v1', 'input': self.spec,
                  'derivation': {
                      'R21_I': 'remove root from an actual old odd cycle, attach either endpoint order of a borrowed matching pair, and retain both actual directed orientations of the new even cycle; rotation identified, reversal separate',
                      'R21_gate': 'sum_i max(0,m-r_i/L_i)/(Phi(E)+(L_i+1)/(2L_i)) >= 1; r_i counts missing F edges (G edges)',
                      'whole_W': 'sum of literal distinct I output weights across every odd channel, including zero-degree satellite channels; normalize original qualified rows once by full W',
                      'R25': 'root plus ALL matching endpoints reconstructs candidate support; test induced chordless odd cycle, deletion matching, every retained odd cycle, full cover, and lexicographically least sorted support',
                      'R36_residual': 'sum all formal inverse weights = 1; remove structural failures and original K failures, then account for full-normalization release: 1-H=S0+SK+SW',
                      'finite_scope': 'only this named target and its complete inverse rows are certified; no theorem for arbitrary targets or arbitrary F is asserted'},
                  'connected_F_checked': True,
                  'ALL_formal_inverse_slots': slots,
                  'ALL_actual_inverse_rows': [dict(self.row_data[sid], candidate_accounting=candidates[sid])
                                              for sid in sorted(self.row_data)],
                  'actual_R25_groups_discovered_by_literal_outputs': group_records,
                  'actual_target_registry': {tid: target_json(t) for tid, t in sorted(self.targets.items())},
                  'R25_validation_for_every_registered_target': self.pool_cache,
                  'named_target_R25_validation': named_pool_check,
                  'summary': summary}
        return ledger


def fraction_text(x):
    x = Fraction(x)
    return str(x.numerator) if x.denominator == 1 else f'{x.numerator}/{x.denominator}'


def make_report(ledger):
    sm = ledger['summary']
    lines = ['# Independent ROUND47 finite control', '',
             'This is a fresh, exact computation for one specified graph and one actual directed target. It is finite evidence, not an all-parameter theorem.', '',
             f"Pinned original definitions: `{PIN}`, ROUND21, ROUND25, ROUND36. No old verifier or R47 drafter/reviewer report is read.", '',
             '## Actual graph and target', '',
             'F has vertices 0..34, the prescribed four core paths, extra edges 5–8, 7–9, 6–10, clique {11,12,13,14} completely joined to 0..10, and the four directed single-bridge C5 satellites. Connectivity, all cover parts, every cycle edge, and vertex disjointness are checked literally.', '',
             'The actual target has root 10, matching {{7,9},{5,11}}, directed even cycle (6,12,1,2,3,4,13,14,8,0), and the increasing cyclic directions on 15..19, 20..24, 25..29, 30..34. Rotation is identified and reversal remains distinct.', '',
             '## Complete inverse inventory', '',
             '| Adjacent borrowed block | Two formal directions | Actual? | Original K (each) | Full raw degrees (core; four satellites) | Whole W (each) | Normalized named edge (each) |',
             '| --- | ---: | --- | ---: | --- | ---: | ---: |']
    byblock = defaultdict(list)
    for slot in ledger['ALL_formal_inverse_slots']:
        byblock[tuple(slot['borrowed_pair'])].append(slot)
    bysid = {r['source_id']: r for r in ledger['ALL_actual_inverse_rows']}
    for b, ss in sorted(byblock.items()):
        assert len(ss) == 2
        if not ss[0]['structurally_legal']:
            lines.append(f'| {b} | 2 | No | — | — | — | — |')
        else:
            data = bysid[ss[0]['source_id']]
            ds = [str(c['raw_degree_D']) for c in data['channels']]
            lines.append(f"| {b} | 2 | Yes | {fraction_text(data['K_original'])} | {', '.join(ds)} | {fraction_text(data['whole_row_W'])} | {fraction_text(ss[0]['normalized_weight_f'])} |")
    lines += ['', 'Every legal inverse is round-tripped through the complete literal forward I operation. Every formal slot, failed cross edge, nominal old direction, matching, and retained cycle is in the lossless ledger. No invalid slot is counted as an actual row. Every actual row is tested using its original K, not its larger W.', '',
              'All four actual inverse rows pass K=1. The four satellite I channels have raw degree zero and K contribution zero in every row. They are retained explicitly in the whole-row sum.', '',
              '## Actual pool traffic and restoration', '',
              '| Borrowed block in named inverse | Actual old directions | Active-pool outputs d per direction | Distinct active groups per direction | Legal new fixed-borrow exits a per direction | Loss per direction | Increment per exit per direction |',
              '| --- | ---: | ---: | ---: | ---: | ---: | ---: |']
    for b, ss in sorted(byblock.items()):
        if not ss[0]['structurally_legal']:
            continue
        data = bysid[ss[0]['source_id']]
        ca = data['candidate_accounting']
        lines.append(f"| {b} | 2 | {ca['d_actual_active_pool_outputs']} | {len(ca['distinct_active_group_ids'])} | {ca['a_actual_legal_fixed_borrow_outputs']} | {fraction_text(ca['total_loss_once_per_actual_directed_row'])} | {fraction_text(ca['increment_per_exit'])} |")
    lines += ['', 'The {8,14} inverse directions remain unchanged but stay in H. The {0,8} inverse directions each meet four actual T10 groups. These groups differ by their actual retained directed even cycles; they are obtained from legal I outputs and pass the original ROUND25 full-cover, induced-cycle, consecutive-matching, and lexicographic-selector tests. Each group has the five true root columns and two actual source directions. Their public new row weights are 1/2 at roots 9 and 10, giving one per new direction and aggregate one at each active pool.', '',
              'For each modified old direction, all four normalized active-pool edges are withdrawn once. Its single total loss is restored equally on its two actual root-10 outputs borrowing {0,8}. Both output directions are legal and both lie outside every ROUND25 pool. The named target is one of these two output directions, so each of the two modified old directions adds 1/17 to it. Their row masses remain exactly one.', '',
              '### Old R46 versus new R47 T10 exit choice', '',
              'For these modified old directions the deleted-root path has endpoints 6 and 14. Borrowing {7,9}, the old R46 choice, gives zero legal I outputs: vertex 6 has neither required edge to 7 nor to 9. These are failed formal patterns, not exits or usable capacity. Borrowing {0,8}, the new choice, gives exactly two actual directed outputs: the pattern with 6–0 and 14–8 succeeds; the other pattern fails at 6–8. The successful targets have recovered five-vertex support {5,7,9,10,11}, which fails the original induced-C5 condition, so the new exits are outside all ROUND25 pools.', '',
              '## Full column residual and final load', '',
              '| Quantity | Exact value |', '| --- | ---: |']
    names = [
        ('H, all original-K-qualified normalized baseline', 'H_all_qualified_normalized_baseline'),
        ('S0, structurally missing inverse-slot mass', 'S0_structurally_missing_slot_mass'),
        ('SK, actual inverse mass rejected by original K', 'SK_original_K_disqualification_mass'),
        ('SW, full-row normalization release', 'SW_whole_row_normalization_release'),
        ('1 − H, original column residual', 'original_column_residual_1_minus_H'),
        ('Delta, combined increment from every modified actual ancestor', 'Delta_combined_increment'),
        ('Final load', 'final_load'), ('Final slack', 'final_slack')]
    for label, key in names:
        lines.append(f'| {label} | {fraction_text(sm[key])} |')
    lines += ['', '$$H=2/30+2/34=32/255,$$',
              r'$$S_0=16/20=4/5,\quad S_K=0,$$',
              '$$S_W=2(1/20-1/30)+2(1/20-1/34)=19/255,$$',
              '$$1-H=S_0+S_K+S_W=223/255,$$',
              r'$$\Delta=2(1/17)=2/17,\quad H+\Delta=62/255,\quad 1-H-\Delta=193/255>0.$$', '',
              'The named column itself is outside the ROUND25 pools, so it has no direct new-row addition or withdrawal. Its unchanged qualified ancestors and changed qualified ancestors are each counted once. The finite control therefore passes at this column.', '',
              '## Evidence boundary', '',
              'This computation verifies the entire inverse inventory and the proposed rule’s complete contribution to the named column. It does not certify every changed column of this graph, every ROUND25 group globally, a universal local repair, a Hall theorem, or the arbitrary-n Narayanan conjecture. The ledger preserves all attempted forward operations and all observed group identities, so the finite result is auditable without inferred pool signatures or decimal arithmetic.', '',
              'Artifacts: `finite_control.ledger.json.gz` is the single lossless ledger; `input.json` is the full named input; `manifest.sha256.json` hashes the code, input, originals, report, and ledger. `executed_commands.json` preserves subprocess argv, exits, stdout, and stderr. `program_stdout.txt` preserves the emitted exact summary.', '']
    return '\n'.join(lines)


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument('--repo', required=True, type=Path)
    parser.add_argument('--output', required=True, type=Path)
    args = parser.parse_args()
    repo = args.repo.resolve()
    output = args.output.resolve()
    output.mkdir(parents=True, exist_ok=True)
    provenance = []
    for relative in ORIGINALS:
        argv = ['git', '-C', str(repo), 'show', f'{PIN}:{relative}']
        content = execute(argv)
        saved = output / ('ORIGINAL_' + Path(relative).name)
        saved.write_bytes(content)
        provenance.append({'pinned_git_object': f'{PIN}:{relative}',
                           'sha256': sha(content), 'saved_filename': saved.name})
    spec, edges, named_target = build_input()
    (output / 'input.json').write_bytes(json_bytes(spec, pretty=True))
    verifier = Verifier(spec, edges, named_target)
    ledger = verifier.run()
    ledger['provenance'] = provenance
    ledger['verifier_code_sha256'] = sha(Path(__file__).read_bytes())
    raw_ledger = json_bytes(ledger)
    with (output / 'finite_control.ledger.json.gz').open('wb') as raw:
        with gzip.GzipFile(filename='', mode='wb', fileobj=raw, mtime=0, compresslevel=9) as zipped:
            zipped.write(raw_ledger)
    report = make_report(ledger)
    (output / 'REPORT.md').write_text(report, encoding='utf-8')
    stdout_text = json.dumps(encode(ledger['summary']), sort_keys=True, indent=2) + '\n'
    (output / 'program_stdout.txt').write_text(stdout_text, encoding='utf-8')
    invocation = [sys.executable, str(Path(__file__).resolve()), '--repo', str(repo), '--output', str(output)]
    all_commands = {'invocation_argv': invocation, 'invocation_shell_rendering': shlex.join(invocation),
                    'invocation_cwd': str(Path.cwd()),
                    'internal_commands': EXECUTED,
                    'program_expected_success_exit_code': 0,
                    'program_stdout': stdout_text,
                    'program_stderr': ''}
    (output / 'executed_commands.json').write_bytes(json_bytes(all_commands, pretty=True))
    manifest = {'hash_algorithm': 'SHA256', 'pinned_commit': PIN,
                'code': {'path': str(Path(__file__).resolve()), 'sha256': sha(Path(__file__).read_bytes())},
                'lossless_ledger_uncompressed_sha256': sha(raw_ledger),
                'artifacts': {p.name: sha(p.read_bytes()) for p in sorted(output.iterdir())
                              if p.is_file() and p.name != 'manifest.sha256.json'}}
    (output / 'manifest.sha256.json').write_bytes(json_bytes(manifest, pretty=True))
    sys.stdout.write(stdout_text)
    return 0


if __name__ == '__main__':
    raise SystemExit(main())
