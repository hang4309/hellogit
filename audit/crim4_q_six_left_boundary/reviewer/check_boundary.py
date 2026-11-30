#!/usr/bin/env python3
"""Independent finite one-step/provenance audit; no SG recurrence is present.

Positive SG facts are imports from explicitly named frozen theorem domains.
The only complete option generation is the selected parent's ONE move set.
Replies below are individually specified edges, not a descendant search.
No repository checker is imported or executed. Its TRANSITIONS literal is
read only as the already-adopted public DFA's data transcription.
"""
from __future__ import annotations

import ast
import hashlib
import json
import re
import subprocess
from pathlib import Path

ROOT = Path('/workspace/scratch/261f044369bd/open-math-research')
OUT = Path(__file__).resolve().parent
OLD = '51e8d15167099ac50de40762d6ab717c0592960a'
HEAD = '223f5a5a4ff4dbba708f4b3ad8f09a4ca261e899'
INPUT = Path('/workspace/scratch/261f044369bd/v6_a_merge_author/X5_6_0_boundary_author_only.md')
INPUT_SHA = 'a538876ffad4c198883c27aee0e43377f08de8aed859817d99ec65e9f2c89f9c'
Q = 'research/CRIM4_Q_FAMILY_SYMBOLIC_REDUCTION.md'
OLD_NOTE = 'research/CRIM4_Q_POSITIVE_AUXILIARY_LEMMAS.md'
FOUR = 'research/CRIM4_Q_FOUR_LEFT_ONES_REDUCTION.md'
INTERFACE = 'research/CRIM4_Q_THREE_LEFT_ONES_INTERFACE.md'
CLOSURE = 'research/CRIM4_Q_FOUR_LEFT_ONES_BASE_CLOSURE.md'
ENCODING = 'research/CRIM4_COMPOSITION_GAME.md'
DFA_SOURCE = 'research/crim4_family_automaton_check.py'
STRIP = 'research/CRIM4_Q_FOUR_LEFT_GENERAL_STRIP.md'
CHECKS: list[dict] = []


def require(condition: bool, label: str, detail=None):
    CHECKS.append({'label': label, 'ok': bool(condition), 'detail': detail})
    if not condition:
        raise AssertionError(label + ': ' + repr(detail))


def sha(data: bytes) -> str:
    return hashlib.sha256(data).hexdigest()


def git(*args: str) -> bytes:
    return subprocess.check_output(['git', *args], cwd=ROOT)


def blob(commit: str, path: str) -> bytes:
    return git('show', f'{commit}:{path}')


def section(text: str, heading: str) -> str:
    start = text.index(heading + '\n')
    depth = len(heading) - len(heading.lstrip('#'))
    following = re.search(r'^#{1,' + str(depth) + r'} ', text[start + len(heading):], re.M)
    end = start + len(heading) + following.start() if following else len(text)
    return text[start:end]


def canonical(word: str) -> str:
    return word.lstrip('N').rstrip('E')


def encode(c: tuple[int, ...]) -> str:
    assert not c or (c[0] > 0 and all(x >= 0 for x in c))
    return ''.join('E' * x + 'N' for x in c)


def decode(word: str) -> tuple[int, ...]:
    assert canonical(word) == word
    if not word:
        return ()
    return tuple(len(run) for run in word[:-1].split('N'))


def one(c: tuple[int, ...], move: str) -> tuple[int, ...]:
    """Apply exactly one specified legal operation, using 1-based indices."""
    if move == 'DEL':
        assert c
        child, letter = c[:-1], len(encode(c)) - 1
    elif move.startswith('D'):
        i = int(move[1:]) - 1
        assert 0 <= i < len(c) and c[i] > 0
        child = c[:i] + (c[i] - 1,) + c[i + 1:]
        while child and child[0] == 0:
            child = child[1:]
        letter = sum(c[:i]) + i
        assert encode(c)[letter] == 'E'
    else:
        assert move.startswith('M')
        i = int(move[1:]) - 1
        assert 0 <= i < len(c) - 1
        child = c[:i] + (c[i] + c[i + 1],) + c[i + 2:]
        letter = sum(c[:i + 1]) + i
        assert encode(c)[letter] == 'N'
    w = encode(c)
    require(encode(child) == canonical(w[:letter] + w[letter + 1:]),
            f'composition/letter deletion agrees for {c} {move}', child)
    return child


def conjugate_word(c: tuple[int, ...]) -> tuple[int, ...]:
    w = encode(c)
    return decode(w[::-1].translate(str.maketrans('EN', 'NE')))


def conjugate_rows(c: tuple[int, ...]) -> tuple[int, ...]:
    """Independent Young-diagram transpose, without boundary-word reversal."""
    rows, total = [], 0
    for x in c:
        total += x
        rows.append(total)
    heights = [sum(r >= j for r in rows) for j in range(1, total + 1)]
    bottom_up = list(reversed(heights))
    return tuple(x - y for x, y in zip(bottom_up, [0] + bottom_up[:-1]))


def transition_literal(data: bytes):
    parsed = ast.parse(data.decode())
    nodes = [n for n in parsed.body if isinstance(n, ast.Assign)
             and any(isinstance(t, ast.Name) and t.id == 'TRANSITIONS' for t in n.targets)]
    require(len(nodes) == 1, 'unique TRANSITIONS data literal')
    return ast.literal_eval(nodes[0].value)


def theorem_value(target: tuple[int, ...], theorem: str) -> int:
    """Domain-checked invocation of named old facts, not an SG evaluator."""
    if theorem == 'Q4 odd-spike P':
        require(target == (1, 1, 1, 1, 1, 5), 'odd spike d=5,total=5 P domain', target)
        return 0
    if theorem == 'Four II row':
        require(len(target) == 5 and target[:4] == (1,) * 4 and target[4] > 0,
                'Four II requires four left ones and positive last increment', target)
        return 1 if target[4] % 2 else 2
    if theorem == 'Interface E':
        require(len(target) == 5 and target[:3] == (1,) * 3
                and target[-1] == 1 and target[3] >= 1,
                'Interface E requires (1,1,1,c,1), c>=1', target)
        return 1 if target[3] % 2 else 2
    if theorem == 'Closure 3.1':
        require(target == (1, 1, 2, 0, 1), 'Closure 3.1 is its exact fixed S base', target)
        return 2
    raise AssertionError('Unimported positive fact: ' + theorem)


def main():
    raw = INPUT.read_bytes()
    require(sha(raw) == INPUT_SHA, 'input digest verified BEFORE content decode', sha(raw))
    text = raw.decode()
    require(f'`{OLD}`' in text, 'author checkpoint matches frozen base')
    (OUT / 'frozen_boundary_note.md').write_bytes(raw)
    actual_head = git('rev-parse', 'HEAD').decode().strip()
    require(actual_head == HEAD, 'repository HEAD matches assigned fixed checkpoint', actual_head)
    status_before = git('status', '--porcelain').decode()
    require(not status_before, 'repository starts clean', status_before)

    manifest = {}
    docs = {}
    for path in (Q, OLD_NOTE, FOUR, INTERFACE, CLOSURE, ENCODING, DFA_SOURCE):
        old, new = blob(OLD, path), blob(HEAD, path)
        docs[path] = new.decode()
        manifest[path] = {
            'old_git_blob': git('rev-parse', f'{OLD}:{path}').decode().strip(),
            'new_git_blob': git('rev-parse', f'{HEAD}:{path}').decode().strip(),
            'old_sha256': sha(old), 'new_sha256': sha(new), 'whole_blob_unchanged': old == new,
        }
        if path != Q:
            require(old == new, 'used immutable source blob: ' + path, manifest[path])

    q_old, q_new = blob(OLD, Q).decode(), docs[Q]
    used_sections = {}
    for heading in (
        '## 2. Exact symbolic move taxonomy for X_d(a,b)',
        '## 4. The SG-zero witness is an infinite theorem',
        '### 7.2 All first-level children and the exact zero-option set',
        '### 7.3 The first unclosed mex condition and its smallest chosen input',
        '## 17. The four-left-one v=4 theorem is closed (30 November 2026)',
    ):
        a, b = section(q_old, heading), section(q_new, heading)
        added = '**Historical checkpoint:** this section records the completed v=4 stage; the current full-strip result and next boundary are in Section 18.\n\n'
        normalized = b.replace(added, '') if heading.startswith('## 17.') else b
        require(a == normalized, 'unchanged used Q section after recorded status insertion: ' + heading)
        used_sections[heading] = {'old_sha256': sha(a.encode()), 'new_sha256': sha(b.encode()),
                                  'exact_unchanged': a == b,
                                  'unchanged_after_one_documented_status_insertion': a == normalized}
    manifest[Q]['used_sections'] = used_sections

    domain_anchors = {
        OLD_NOTE: [r'G(1^u,5,1^{v-1},0)=1', r'u\ge0\text{ even},\ v\ge2\text{ even}',
                   'It does not apply when $v=0$.'],
        FOUR: ['For every positive c, put A_c=(1,1,1,1,c).', r'G(A_c)=2\quad(c\text{ even})'],
        INTERFACE: [r'E_c=(1,1,1,c,1)\qquad(c\ge1)', r'2,&c\text{ even}.'],
        CLOSURE: [r'### 3.1 The S base: $(1,1,2,0,1)$',
                  r'$(1,1,2,1,1)$ | Decrement its penultimate 1 to $(1,1,2,0,1)$'],
    }
    for path, anchors in domain_anchors.items():
        for anchor in anchors:
            require(anchor in docs[path], 'theorem-domain/source anchor: ' + path, anchor)
    strip_bytes = blob(HEAD, STRIP)
    manifest[STRIP] = {'new_git_blob': git('rev-parse', f'{HEAD}:{STRIP}').decode().strip(),
                       'new_sha256': sha(strip_bytes), 'use': 'domain/scope only; no proof rerun'}
    require(r'G(X_d(4,n))=2\quad(d\ge5\text{ odd},\ n\ge2\text{ even})' in strip_bytes.decode(),
            'new strip has fixed u=4 and positive even right side')

    transitions = transition_literal(blob(HEAD, DFA_SOURCE))
    accepting = {0, 1, 2, 4, 10, 14, 16}
    require(len(transitions) == 17 and all(len(t) == 2 for t in transitions), 'DFA data dimensions')
    require(r'\{0,1,2,4,10,14,16\}' in docs[OLD_NOTE], 'acceptance set sourced from theorem note')

    def state(c):
        s = 0
        for ch in encode(c):
            s = transitions[s][int(ch == 'N')]
        return s

    parent = (1, 1, 1, 1, 1, 1, 5)
    expected = {
        'D1': (1, 1, 1, 1, 1, 5),
        'D2': (1, 0, 1, 1, 1, 1, 5),
        'D3': (1, 1, 0, 1, 1, 1, 5),
        'D4': (1, 1, 1, 0, 1, 1, 5),
        'D5': (1, 1, 1, 1, 0, 1, 5),
        'D6': (1, 1, 1, 1, 1, 0, 5),
        'D7': (1, 1, 1, 1, 1, 1, 4),
        'M12': (2, 1, 1, 1, 1, 5),
        'M23': (1, 2, 1, 1, 1, 5),
        'M34': (1, 1, 2, 1, 1, 5),
        'M45': (1, 1, 1, 2, 1, 5),
        'M56': (1, 1, 1, 1, 2, 5),
        'M67': (1, 1, 1, 1, 1, 6),
        'DEL': (1, 1, 1, 1, 1, 1),
    }
    operations = [f'D{i}' for i in range(1, 8)] + [f'M{i}' for i in range(1, 7)] + ['DEL']
    labels = list(expected)
    generated = {label: one(parent, op) for label, op in zip(labels, operations)}
    require(generated == expected, 'all 14 increment operations match independently transcribed ledger')
    w = encode(parent)
    raw_children = [decode(canonical(w[:i] + w[i + 1:])) for i in range(len(w))]
    require(len(w) == 18 and len(set(raw_children)) == 14, '18 literal row/column moves give 14 distinct children')
    require(set(raw_children) == set(expected.values()), 'taxonomy equals exhaustive ONE-letter deletion set')
    require(set(raw_children) != set(v for k, v in expected.items() if k != 'D7'),
            'adversarial omission of the central decrement is detected')
    ledger = [{'label': label, 'child': c, 'canonical_word': encode(c),
               'dfa_state': state(c), 'P': state(c) in accepting,
               'literal_move_multiplicity': raw_children.count(c)} for label, c in expected.items()]
    zero_names = [row['label'] for row in ledger if row['P']]
    require(zero_names == ['D1', 'DEL'], 'exact zero-child set is D1 plus final deletion', zero_names)

    conjugations = []
    for a, b in [((1, 0, 1, 1, 1, 1), (1, 1, 1, 1, 2)),
                 ((1, 1, 0, 1, 1, 1), (1, 1, 1, 2, 1)),
                 ((1, 1, 1, 0, 1, 1), (1, 1, 2, 1, 1))]:
        require(conjugate_word(a) == b == conjugate_rows(a), 'two independent conjugation encodings agree', [a, b])
        require(conjugate_word(b) == a, 'conjugation inverse on cited pair', [a, b])
        require((state(a) in accepting) == (state(b) in accepting), 'cited conjugate P/N agreement', [state(a), state(b)])
        conjugations.append({'from': a, 'to': b, 'dfa_states': [state(a), state(b)]})

    # Nine individually specified witness edges: no child-option expansion.
    witness_specs = [
        ('D2', 'M1', (1, 1, 1, 1, 1, 5), 'Q4 odd-spike P', 0, False),
        ('D2', 'D1', (1, 1, 1, 1, 5), 'Four II row', 1, False),
        ('D2', 'DEL', (1, 1, 1, 1, 2), 'Four II row', 2, True),
        ('M56', 'D5', (1, 1, 1, 1, 1, 5), 'Q4 odd-spike P', 0, False),
        ('M56', 'M5', (1, 1, 1, 1, 7), 'Four II row', 1, False),
        ('M56', 'DEL', (1, 1, 1, 1, 2), 'Four II row', 2, False),
        ('M67', 'D6', (1, 1, 1, 1, 1, 5), 'Q4 odd-spike P', 0, False),
        ('M67', 'M5', (1, 1, 1, 1, 7), 'Four II row', 1, False),
        ('M67', 'D1', (1, 1, 1, 1, 6), 'Four II row', 2, False),
    ]
    witnesses = []
    for label, move, target, theorem, value, use_conjugate in witness_specs:
        raw_target = one(expected[label], move)
        reached = conjugate_word(raw_target) if use_conjugate else raw_target
        require(reached == target, 'specified 0/1/2 witness target: ' + label, [raw_target, target])
        imported = theorem_value(target, theorem)
        require(imported == value, 'named theorem supplies claimed witness value', [theorem, target, imported])
        require((state(raw_target) in accepting) == (value == 0), 'witness P/N is consistent with imported exact value')
        witnesses.append({'source_label': label, 'move': move, 'raw_target': raw_target,
                          'target': target, 'conjugation': use_conjugate, 'value': value, 'source_theorem': theorem})
    lower_bounds = []
    for label in ('D2', 'M56', 'M67'):
        values = sorted({x['value'] for x in witnesses if x['source_label'] == label})
        require(values == [0, 1, 2], 'three imported witness values give lower bound >=3: ' + label, values)
        lower_bounds.append(label)

    exclusions = set(zero_names) | set(lower_bounds)
    extra_two = []
    for label, conjugate in [('D3', True), ('M45', False)]:
        raw_target = one(expected[label], 'DEL')
        target = conjugate_word(raw_target) if conjugate else raw_target
        require(theorem_value(target, 'Interface E') == 2, 'Interface c=2 supplies no-two reply: ' + label)
        exclusions.add(label)
        extra_two.append({'source': label, 'move': 'DEL', 'raw_target': raw_target, 'target': target,
                          'conjugation': conjugate, 'theorem': 'Interface E, c=2', 'value': 2})
    exclusions = [x for x in labels if x in exclusions]
    remaining_two = [x for x in labels if x not in exclusions]
    possible_one = [x for x in labels if x not in zero_names and x not in lower_bounds]
    require(exclusions == ['D1', 'D2', 'D3', 'M45', 'M56', 'M67', 'DEL'], 'seven no-two exclusions', exclusions)
    require(remaining_two == ['D4', 'D5', 'D6', 'D7', 'M12', 'M23', 'M34'], 'seven remaining no-two obligations', remaining_two)
    require(possible_one == ['D3', 'D4', 'D5', 'D6', 'D7', 'M12', 'M23', 'M34', 'M45'],
            'nine remaining potential SG-1 children; no existence assertion', possible_one)

    t4 = one(expected['D4'], 'DEL')
    t34 = one(expected['M34'], 'DEL')
    require(conjugate_word(t4) == t34, 'D4 and M34 final-deletion targets are conjugate', [t4, t34])
    final_reply = one(t34, 'D4')
    require(theorem_value(final_reply, 'Closure 3.1') == 2, 'middle terminal target has old SG-2 child')
    failed_route = {'D4_terminal': t4, 'M34_terminal': t34, 'terminal_reply': final_reply,
                    'reply_move': 'D4', 'reply_value': 2, 'conclusion': 'both terminal targets are !=2; exact values unassigned'}

    x3 = one(expected['D7'], 'D7')
    require(x3 == (1, 1, 1, 1, 1, 1, 3) and state(x3) == 8,
            'central X4 candidate has the separately unresolved X3 no-one obligation', [x3, state(x3)])
    old_terminal_domain = lambda u, v: u >= 0 and u % 2 == 0 and v >= 2 and v % 2 == 0
    new_strip_domain = lambda d, u, v: d >= 5 and d % 2 == 1 and u == 4 and v >= 2 and v % 2 == 0
    require(not old_terminal_domain(6, 0), 'terminal-zero SG-1 theorem rejects v=0')
    require(not new_strip_domain(5, 6, 0), 'new u=4 positive-right theorem does not cover the selected parent')
    require(conjugate_word(parent) == conjugate_rows(parent) and conjugate_word(parent) != (5,) + (1,) * 6,
            'conjugation is not interchange of the two single-spike axes', conjugate_word(parent))
    require(git('status', '--porcelain').decode() == status_before, 'repository unchanged by review')

    output = {
        'reviewed_input_sha256': INPUT_SHA, 'source_base': OLD, 'source_head': HEAD,
        'method': 'one-step operations, literal parent deletion set, two conjugation encodings, DFA, named theorem domains only',
        'scope_limits': ['no SG recurrence or evaluator', 'no game-tree search', 'no parameter grid',
                         'no old/author checker run or import', 'no old certificate/CI run',
                         'positive values are frozen theorem inputs; checker pass is not a proof'],
        'source_manifest': manifest, 'parent': parent, 'parent_dfa_state': state(parent),
        'parent_conjugate': conjugate_word(parent), 'children': ledger, 'conjugations': conjugations,
        'witnesses_012': witnesses, 'extra_two_replies': extra_two,
        'lower_bound_ge3': lower_bounds, 'excluded_two': exclusions,
        'remaining_no_two': remaining_two, 'possible_sg1_children': possible_one,
        'failed_middle_route': failed_route, 'central_x3_dfa_state': state(x3),
        'exact_parent_sg': None, 'sg1_witness_proved': False, 'checks': CHECKS,
        'result': 'structural/domain checks passed; parent equality remains unproved',
    }
    (OUT / 'source_manifest.json').write_text(json.dumps(manifest, indent=2) + '\n')
    (OUT / 'observations.json').write_text(json.dumps(output, indent=2) + '\n')
    print(json.dumps({k: output[k] for k in ['result', 'excluded_two', 'remaining_no_two',
                    'possible_sg1_children', 'lower_bound_ge3', 'exact_parent_sg', 'sg1_witness_proved']}, indent=2))
    print(f'Executed {len(CHECKS)} explicit structural/domain checks; all passed.')
    print('Q whole blob changed; cited mathematical sections unchanged after one recorded historical-status insertion in Section 17.')


if __name__ == '__main__':
    main()
