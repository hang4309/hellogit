#!/usr/bin/env python3
"""Review the exact frozen odd-D8 manuscript using independent algebra.

Inputs are its stated one-step tables, not the author's checker or output.
No SG evaluator, recursion, descendant expansion or parameter samples.
"""
import ast
from collections import Counter
import hashlib
import json
from pathlib import Path
import re
import subprocess

from review_k_ledger import (TRANSITIONS, ACCEPTING, affine_collision,
                             one_step, canonical, run_e, display)

ROOT = Path(__file__).parent
REPO = ROOT.parent / 'open-math-research'
COMMIT = 'b0d32b10887aee19d98c3dde1443591f208e63d5'
FROZEN = ROOT/'frozen/CRIM4_Q_SIX_LEFT_D8_ODD_SUPPORT.md'
FROZEN_HASH = '222c8d15b0ed5e384326cbeaab5f3dbd5561242b6830fd778c5e561f5864b2a1'


def parse_tuple(text, minimum):
    assert text.startswith('(') and text.endswith(')'), text
    answer = []
    for token in text[1:-1].split(','):
        token = token.strip()
        if re.fullmatch(r'\d+', token):
            answer.append((0, int(token)))
        else:
            match = re.fullmatch(r'd([+-]\d+)?', token)
            assert match, token
            answer.append((2, minimum + int(match[1] or 0)))
    return canonical(tuple(answer))


def apply_move(xs, operation):
    # Apply only the prescribed reply; do not generate children of children.
    if operation == 'drop':
        assert xs
        return canonical(xs[:-1])
    if operation.startswith('D'):
        i = int(operation[1:]) - 1
        assert 0 <= i < len(xs) and xs[i][1] > 0
        y = (xs[i][0], xs[i][1]-1)
        return canonical(xs[:i]+(y,)+xs[i+1:])
    match = re.fullmatch(r'M(\d)(\d)', operation)
    assert match, operation
    i, j = int(match[1])-1, int(match[2])-1
    assert j == i+1 and 0 <= i < j < len(xs)
    y = (xs[i][0]+xs[j][0], xs[i][1]+xs[j][1])
    return canonical(xs[:i]+(y,)+xs[j+1:])


def run_word(word, initial=0):
    state = initial
    for letter in word:
        state = TRANSITIONS[state][letter == 'N']
    return state


def fixed_word(xs):
    assert all(a == 0 and b >= 0 for a,b in xs)
    return ''.join('E'*b+'N' for a,b in xs)


def profile_of(xs, minimum):
    indices = [i for i,(a,b) in enumerate(xs) if a]
    assert len(indices) == 1, xs
    i = indices[0]
    a,b = xs[i]
    assert a == 2 and b >= 0
    before = run_word(fixed_word(xs[:i]))
    seed = run_e(before,b)
    assert run_e(seed,2) == seed, (xs, seed)
    tail = 'N'+fixed_word(xs[i+1:])
    last = run_word(tail,seed)
    return (minimum,before,b,seed,run_e(seed,2),tail,last)


def protected_one(xs):
    # Old Cor.1.1: the whole symbolic word, not an OAE lift.
    assert xs[0][1] >= 3
    assert xs[-2:] == ((0,0),(0,0))
    total_coefficient = sum(a for a,b in xs)
    total_constant = sum(b for a,b in xs) + len(xs)
    assert total_coefficient % 2 == 0 and total_constant % 2 == 1


def main():
    data = FROZEN.read_bytes()
    assert hashlib.sha256(data).hexdigest() == FROZEN_HASH
    manuscript = data.decode()
    # Check claimed source identities against git objects, never execute them.
    sources = {}
    for path, expected in re.findall(r'\| `(research/[^`]+)` \| `([0-9a-f]{64})` \|', manuscript):
        source = subprocess.check_output(['git','show',COMMIT+':'+path],cwd=REPO)
        actual = hashlib.sha256(source).hexdigest()
        assert actual == expected, (path, actual, expected)
        sources[path] = actual
        if path.endswith('crim4_family_automaton_check.py'):
            module = ast.parse(source.decode())
            literal = next(ast.literal_eval(node.value) for node in module.body
                           if isinstance(node,ast.Assign)
                           and any(isinstance(t,ast.Name) and t.id=='TRANSITIONS' for t in node.targets))
            assert literal == TRANSITIONS
    assert len(sources) == 6

    profiles = {}
    pattern = re.compile(r'^\| (p\d+) \| (\d+) \| (\d+) \| (\d+) \| (\d+) \| (\d+) \| `([EN]+)` \| (\d+) \|$', re.M)
    for match in pattern.finditer(manuscript):
        name = match[1]
        value = tuple(int(match[i]) for i in range(2,7)) + (match[7],int(match[8]))
        assert name not in profiles
        profiles[name] = value
    assert len(profiles) == 27

    headings = list(re.finditer(r'^### (\w+): `(\([^`]+\))`\n',manuscript,re.M))
    assert [m[1] for m in headings] == ['J1','J0','J2','R0','R1','R2','R3','H1','H2','H3','H4','A','B','C','U','V','K']
    formulas = {m[1]:m[2] for m in headings}
    established = {}
    accepted = {
        'J3': ('(2,1,1,1,d,0,0)',3,'FirstMerge §3.1 eq(5)'),
        'J4': ('(2,1,1,1,1,d,0,0)',3,'FirstMerge §3.1 eq(5)'),
        'Z': ('(1,1,1,1,1,d,0)',3,'FiveLeftZero eq(1)'),
        'E': ('(1,1,1,1,1,1,d-1,0,0)',5,'CentralR2 §2.1 eq(3): c=d-1>=4'),
    }
    summary = []
    all_rows = []
    profile_uses = Counter()
    dependency_edges = []
    reply_count = 0

    for index, heading in enumerate(headings):
        name, formula = heading[1],heading[2]
        end = headings[index+1].start() if index+1<len(headings) else manuscript.index('## 7.')
        block = manuscript[heading.end():end]
        domain = re.search(r'Domain: odd d >= (\d+)\. (\d+) raw operations, (\d+) distinct children: (\d+) P and (\d+) non-P\.',block)
        assert domain,name
        minimum, expected_raw, expected_distinct, expected_p, expected_n = map(int,domain.groups())
        assert minimum == (5 if name=='K' else 3)
        parent = parse_tuple(formula, minimum)
        actual_moves = one_step(parent)
        written_moves = {}
        groups = []
        p_count = n_count = 0
        for line in block.splitlines():
            if not re.match(r'^\| (D\d|M\d|drop)',line):
                continue
            cells = [x.strip() for x in line.strip('|').split('|')]
            assert len(cells)==4,(name,line)
            operations = cells[0].split(', ')
            child_match = re.fullmatch(r'`(\([^`]+\))`',cells[1])
            assert child_match,(name,line)
            child = parse_tuple(child_match[1],minimum)
            state_match = re.fullmatch(r'(\d+) / (p\d+)',cells[2])
            assert state_match,(name,line)
            stated_state, profile = int(state_match[1]),state_match[2]
            actual_profile = profile_of(child,minimum)
            assert actual_profile == profiles[profile],(name,operations,actual_profile,profiles[profile])
            assert stated_state == actual_profile[-1]
            profile_uses[profile] += 1
            for operation in operations:
                assert operation not in written_moves,(name,operation)
                written_moves[operation] = child
                assert actual_moves[operation] == child,(name,operation,actual_moves[operation],child)
            groups.append((operations,child))
            record = {'family':name,'operations':operations,'child':display(child),'profile':profile,'state':stated_state}
            if stated_state in ACCEPTING:
                assert cells[3] == 'P, hence SG 0',(name,operations,cells[3])
                p_count += 1
                record['value'] = 'P'
            else:
                n_count += 1
                match = re.fullmatch(r'(drop|D\d+|M\d\d) to `(\([^`]+\))` = 1 \(([^)]+)\)',cells[3])
                assert match,(name,operations,cells[3])
                move,target_formula,source = match.groups()
                target = parse_tuple(target_formula,minimum)
                assert apply_move(child,move)==target,(name,operations,move,target_formula)
                if source == 'Old Corollary 1.1':
                    protected_one(target)
                elif source in accepted:
                    known_formula,known_minimum,citation = accepted[source]
                    assert minimum>=known_minimum
                    assert target==parse_tuple(known_formula,minimum)
                    if source=='E':
                        assert minimum-1>=4 and (minimum-1)%2==0
                        assert fixed_word(((0,1),)*6)=='ENEN'*3
                else:
                    assert source in established,(name,source,'not earlier')
                    assert minimum>=established[source]
                    assert target==parse_tuple(formulas[source],minimum)
                    dependency_edges.append([name,source])
                reply_count += 1
                record.update({'value':'excluded1','reply_operation':move,
                               'reply':display(target),'support':source})
            all_rows.append(record)
        assert written_moves == actual_moves,(name,set(actual_moves)-set(written_moves))
        assert len(actual_moves)==expected_raw
        assert len(groups)==expected_distinct
        assert len(set(actual_moves.values()))==expected_distinct
        assert (p_count,n_count)==(expected_p,expected_n)
        assert p_count>0
        # Every pair of distinct displayed rows is noncoincident for all h>=0.
        collision_pairs = 0
        for i,(_,left) in enumerate(groups):
            for _,right in groups[i+1:]:
                collision_pairs += 1
                assert affine_collision(left,right) is None,(name,left,right)
        established[name] = minimum
        summary.append({'family':name,'minimum_odd_d':minimum,'raw_operations':expected_raw,
                        'distinct_children':expected_distinct,'P_rows':p_count,'nonP_replies':n_count,
                        'distinct_row_affine_pairs':collision_pairs})

    assert set(profile_uses)==set(profiles)
    assert len(established)==17 and reply_count==36
    assert sum(x['raw_operations'] for x in summary)==197
    assert sum(x['distinct_children'] for x in summary)==154
    observations = {'frozen_sha256':FROZEN_HASH,'sources':sources,'families':summary,
                    'profiles':profiles,'profile_uses':dict(profile_uses),
                    'new_support_dependency_edges':dependency_edges,'rows':all_rows,
                    'scope':'Only the named one-step parents and prescribed replies; no SG computation.'}
    (ROOT/'odd_frozen_observations.json').write_text(json.dumps(observations,indent=2)+'\n')
    print('PASS: exact frozen manuscript hash and six git-source hashes matched.')
    print('PASS: 17 named parents; all 197 raw operations / 154 distinct rows checked symbolically.')
    print('PASS: all 27 DFA profiles, full-domain affine collision exclusions and 36 prescribed replies checked.')
    print('PASS: source-domain gates and strict earlier-support dependencies matched; K remains d>=5 only.')
    print('No SG evaluator, recursion, game-tree expansion, parameter samples, author checker or old checker execution.')


if __name__ == '__main__':
    main()
