#!/usr/bin/env python3
"""Fresh symbolic verifier. No SG evaluation, game-tree recursion, or parameter sweep.

Read-only mathematical inputs are frozen manuscripts and git-show bytes at PIN.
The output directory is the sole write destination. Library imports from the
research repository and execution of its programs are deliberately absent.
"""
from __future__ import annotations
import argparse
import ast
from dataclasses import dataclass
from datetime import datetime, timezone
from fractions import Fraction
import hashlib
import json
from pathlib import Path
import re
import subprocess
import sys

PIN = '40ef6b9aef3663d4e1efbb1dd70541d7291ef0de'
PROOF_HASHES = {
    'CRIM4_Q_O_M67_TERMINAL_TWO_SUPPORT.md': 'e5a45d2d15167d7a0f9f2c43b22585b1f406eca9427b7a6f0f4a8c87ab70789e',
    'CRIM4_Q_O_M67_EVEN_REPLY.md': '11c0e70a7e360f92a2c1b205c3940a149fb2dd3d3deb2c0a37fcf9dc248b3c64',
    'CRIM4_Q_O_M67_TERMINAL_CANDIDATE_OBSTRUCTIONS.md': 'ddb094e50841ac84e5438e7b5b6831f7afdec4f5c57c2919f15314f6ccb873f3',
    'CRIM4_Q_O_M23_M67_SHARED_REPLY.md': 'aa1a7a34c60b18a2374353782ce93969ca635db159008fb215ca12152978e155',
}
SOURCE_HASHES = {
    'CRIM4_COMPOSITION_GAME.md': '4c2eca80442b11a3bc44334c7830ba93dbdb5440015d6912247baeb42dc7cb67',
    'crim4_family_automaton_check.py': '74c0a8d24c7156c167249ec96c67c6e64993e58092fefcc12da68ff5c77c3a66',
    'CRIM4_Q_TERMINAL_TWO_SUPPORT.md': '63231e2d79b2bf7d7cdca530aeb1258da2cb1a70dbe9171a16013dc53af98b2f',
    'CRIM4_Q_D4_U1_OBSTRUCTION.md': '144f203e7cbe4a6477e0eabd78acabc869618bf439cc8ccfc8d6879a3da714d0',
    'CRIM4_Q_FOUR_LEFT_ONES_REDUCTION.md': '2dd99ae0beafe8a20137d4c6b13b06c5d4682727b98e8d108a8541b7c18b8a9e',
    'CRIM4_Q_O_D6_FIRST_DECREMENT_OBSTRUCTION.md': 'c7e6df9c3f4b0cd2e80b2ffaea771cc7c443b62d37c3ff83205c4b7b66237055',
    'CRIM4_Q_POSITIVE_AUXILIARY_LEMMAS.md': '9e0a8aa504a3b20c3f900f8f4f246e5d5aec85c7ed8afc242ec65d561c19a415',
    'CRIM4_Q_D4_O_TWO_REDUCTION.md': '04b742e5e4b7a846a7f11d65b3360bbf2b3077b12db3c5eeaf9d937d328405a8',
    'CRIM4_Q_FAMILY_SYMBOLIC_REDUCTION.md': 'd74d3c34e46f2e85a2b13797eba62714806a74f36fc497dc422c57bb450266f9',
    'CRIM4_Q_TWO_LEFT_ONES_LEMMAS.md': '8b8edb6232abf95dd0000267d123f4fda0032efaf223530adc88b1369ea16fb1',
    'CRIM4_Q_O_D6_FOUR_ZERO_REPLY_OBSTRUCTION.md': 'dbdfed564be02cba2d3a76dbc65a400fb249ea1b4c5c0666a880e9924f87143d',
    'CRIM4_Q_ORIGINAL_D4_REDUCTION.md': '4d6772fd03b26fefc29dfd0e04d8a343071adc7e9c65780b1f1e4c74e1a6c7f8',
    'CRIM4_Q_SECOND_ZERO_LAST_REPLY.md': 'ddf2afbdeaa7e46d7b9857f3cd4090049257addda81679b63dd938c957a3b2bd',
    'CRIM4_Q_THREE_TWO_ZERO_ROW.md': '220a1035590dbbceccd2982e535a727a2b5aeed763586dece1ed5cddc0e27d73',
    'CRIM4_Q_LEFT_ZERO_BOUNDARY.md': '417344d8f75247e482a913956c3d56c17e33676c11dea08e7f4e96267041130c',
}

def utc():
    return datetime.now(timezone.utc).isoformat()

def sha(data):
    return hashlib.sha256(data).hexdigest()

def require(cond, explanation):
    if not cond:
        raise AssertionError(explanation)

@dataclass(frozen=True)
class Lin:
    a: int = 0
    b: int = 0
    def __add__(self, other):
        other = lin(other)
        return Lin(self.a + other.a, self.b + other.b)
    __radd__ = __add__
    def __sub__(self, other):
        other = lin(other)
        return Lin(self.a - other.a, self.b - other.b)
    def at(self, p):
        return self.a * p + self.b
    def __str__(self):
        if self.a == 0:
            return str(self.b)
        return ('x' if self.a == 1 else f'{self.a}x') + (f'{self.b:+d}' if self.b else '')

def lin(v):
    return v if isinstance(v, Lin) else Lin(0, int(v))

X = Lin(1, 0)

def pos(*xs):
    return tuple(lin(x) for x in xs)

def display(p):
    return '(' + ','.join(map(str, p)) + ')'

def apply(p, label, lower):
    """One explicitly named legal move, with whole-domain legality checks."""
    q = list(p)
    if label.startswith('D'):
        k = int(label[1:]) - 1
        require(0 <= k < len(q), 'Bad decrement index')
        require(q[k].a >= 0 and q[k].at(lower) > 0, f'Illegal {label} at {display(p)}')
        q[k] = q[k] - 1
        if k == 0:
            while q and q[0] == Lin():
                q.pop(0)
            require(not q or (q[0].a >= 0 and q[0].at(lower) > 0), 'Unsplit boundary trim')
    elif label.startswith('M'):
        require(len(label) == 3, 'Only two one-digit adjacent indices occur here')
        k, j = int(label[1]) - 1, int(label[2]) - 1
        require(j == k + 1 and 0 <= k < j < len(q), 'Bad merge indices')
        q[k:j + 1] = [q[k] + q[j]]
    else:
        require(label == 'drop' and q, 'Bad drop')
        q.pop()
    return tuple(q)

def all_moves(p, lower):
    require(p and p[0].at(lower) > 0, 'Noncanonical position')
    require(all(a.a >= 0 and a.at(lower) >= 0 for a in p), 'Invalid domain')
    labels = []
    for k, a in enumerate(p, 1):
        if a == Lin():
            continue
        require(a.at(lower) > 0, 'Parameter endpoint needs its own table')
        labels.append(f'D{k}')
    labels += [f'M{k}{k+1}' for k in range(1, len(p))]
    labels += ['drop']
    return {label: apply(p, label, lower) for label in labels}

def solve_equality(p, q, lower):
    if len(p) != len(q):
        return {'result': 'none', 'reason': 'different tuple lengths', 'lengths': [len(p), len(q)]}
    equations = []
    root = None
    impossible = False
    for u, v in zip(p, q):
        d = u - v
        equations.append([d.a, d.b])
        if d.a == 0:
            impossible |= d.b != 0
        else:
            r = Fraction(-d.b, d.a)
            if root is not None and root != r:
                impossible = True
            root = r
    if impossible:
        return {'result': 'none', 'reason': 'inconsistent affine equations', 'equations': equations}
    if root is None:
        return {'result': 'all', 'equations': equations}
    in_domain = root.denominator == 1 and root >= lower and (int(root) - lower) % 2 == 0
    return {'result': 'point', 'root': str(root), 'in_domain': in_domain, 'equations': equations}

def ast_lin(node):
    if isinstance(node, ast.Constant) and isinstance(node.value, int):
        return lin(node.value)
    if isinstance(node, ast.Name) and node.id in ('c', 't', 'd', 'x'):
        return X
    if isinstance(node, ast.BinOp) and isinstance(node.op, (ast.Add, ast.Sub)):
        u, v = ast_lin(node.left), ast_lin(node.right)
        return u + v if isinstance(node.op, ast.Add) else u - v
    raise AssertionError('Unexpected affine expression in manuscript')

def manuscript_tuple(cell):
    candidates = re.findall(r'\(([0-9ctdx][0-9ctdx,+\- ]*,[0-9ctdx,+\- ]*)\)', cell)
    require(len(candidates) == 1, f'Ambiguous explicit child: {cell}')
    tree = ast.parse('(' + candidates[0] + ')', mode='eval').body
    require(isinstance(tree, ast.Tuple), 'Expected tuple')
    return tuple(ast_lin(n) for n in tree.elts)

def get_section(text, section):
    match=re.search(r'(?m)^#{2,4} '+re.escape(str(section))+r'(?:\. | )',text)
    require(match is not None,f'Missing section {section}')
    return re.split(r'\n#{2,4} ',text[match.end():],maxsplit=1)[0]

def move_rows(text, section):
    index=0
    if isinstance(section,tuple):
        section,index=section
    groups=[]; current=[]
    for line in get_section(text, section).splitlines()+['']:
        if line.startswith('|'):
            cells = [x.strip() for x in line.strip('|').split('|')]
            labels = re.findall(r'D\d+|M\d\d|drop', cells[0])
            if labels:
                current.append((tuple(labels), manuscript_tuple(cells[1]), cells[2:]))
        elif current:
            groups.append(current); current=[]
    require(len(groups)>index, 'No manuscript move rows')
    return groups[index]

class Machine:
    def __init__(self, source):
        literals = {}
        for node in ast.parse(source).body:
            if isinstance(node, ast.Assign) and len(node.targets) == 1 and isinstance(node.targets[0], ast.Name):
                name = node.targets[0].id
                if name == 'TRANSITIONS':
                    literals[name] = ast.literal_eval(node.value)
                elif name == 'ACCEPTING':
                    require(isinstance(node.value, ast.Call) and isinstance(node.value.func, ast.Name) and node.value.func.id == 'frozenset' and len(node.value.args) == 1, 'Unexpected accepting literal')
                    literals[name] = frozenset(ast.literal_eval(node.value.args[0]))
        self.transitions = literals['TRANSITIONS']
        self.accepting = literals['ACCEPTING']
        require(len(self.transitions) == 17 and all(len(r) == 2 and all(isinstance(n, int) and 0 <= n < 17 for n in r) for r in self.transitions), 'Malformed literal DFA')
        require(self.accepting == frozenset((0, 1, 2, 4, 10, 14, 16)), 'Wrong accepting states')
    def run(self, q, word):
        for letter in word:
            require(letter in 'EN', 'Non-boundary letter')
            q = self.transitions[q][0 if letter == 'E' else 1]
        return q
    def profile(self, p, lower):
        if all(a.a==0 for a in p):
            word=fixed_word(p); state=self.run(0,word)
            return {'fixed_word':word,'final_state':state,'all_accepting':state in self.accepting}
        require(sum(a.a != 0 for a in p) == 1, 'Profile needs exactly one affine E run')
        k = next(i for i, a in enumerate(p) if a.a)
        require(p[k].a == 1, 'Unexpected affine run coefficient')
        u = ''.join('E' * a.b + 'N' for a in p[:k])
        v = 'N' + ''.join('E' * a.b + 'N' for a in p[k+1:])
        e = p[k].at(lower)
        require(e >= 0, 'Negative seed run')
        q = self.run(0, u)
        r = self.run(q, 'E' * e)
        orbit = []
        while r not in orbit:
            orbit.append(r)
            r = self.run(r, 'EE')
            require(len(orbit) <= 17, 'Impossible orbit length')
        repeat = orbit.index(r)
        finals = [self.run(s, v) for s in orbit]
        return {'u': u, 'q': q, 'exponent_offset': p[k].b, 'minimum_exponent': e, 'run_states': orbit, 'repeat_index': repeat, 'period': len(orbit) - repeat, 'EE_images': [self.run(s, 'EE') for s in orbit], 'v': v, 'final_states': finals, 'all_accepting': all(s in self.accepting for s in finals)}

TABLES = {
    'T2': (0, 2, pos(1,0,0,X,2), 2, (8,6)),
    'T3': (0, 3, pos(1,0,0,0,X,2), 2, (9,6)),
    'S': (1, 2, pos(2,0,0,0,X,0,0), 4, (9,4)),
    'R': (1, 3, pos(2,0,0,0,X,1,1), 4, (11,8)),
    'Y': (1, 4, pos(1,1,0,0,0,X,1,1), 4, (13,10)),
    'V': (1, 5, pos(1,1,1,0,0,X,1,1), 4, (14,12)),
    'A': (2, 3, pos(1,0,1,0,0,X,1), 3, (11,8)),
    'B': (2, 4, pos(1,0,1,0,0,X,2), 2, (11,8)),
    'SH_L2': (3, 2, pos(2,0,0,2,1), 2, (8,6)),
    'SH_S': (3, '3.1', pos(3,0,0,X,1,0), 1, (9,6)),
    'SH_T': (3, '3.2', pos(3,0,0,X,0,0), 2, (8,4)),
    'SH_B_even': (3, 4, pos(3,0,0,X,1,1), 2, (10,8)),
    'SH_R_odd': (3, (5,0), pos(3,0,0,X,2), 3, (8,6)),
    'SH_B_odd': (3, (5,1), pos(3,0,0,X,1,1), 3, (10,8)),
    'SH_I': (3, '6.1', pos(2,0,0,X,1,0), 4, (9,6)),
    'SH_Q': (3, '6.2', pos(2,0,0,X,2), 4, (8,6)),
    'SH_A': (3, 7, pos(1,2,0,0,X,1,1), 4, (12,10)),
}

def check_profiles(texts, table_results, machine):
    seen = set()
    comparisons = []
    for doc_index, text in enumerate(texts):
        family = None
        for line in text.splitlines():
            heading = re.fullmatch(r'### ([SRYV]) profiles', line)
            if heading:
                family = heading.group(1)
            heading=re.fullmatch(r'#### (L2|S|T|B_even|R_odd|B_odd|I|Q|A)',line)
            if doc_index==3 and heading:
                family='SH_'+heading.group(1)
            if not line.startswith('|'):
                continue
            cells = [s.strip().strip('`') for s in line.strip('|').split('|')]
            if doc_index==3 and family=='SH_L2' and len(cells)==3 and re.fullmatch('[EN]+',cells[1]):
                labels=tuple(cells[0].split(','))
                row=next((r for r in table_results['SH_L2']['rows'] if tuple(r['operations'])==labels),None)
                require(row is not None,'Fixed L2 profile operation mismatch')
                require(row['dfa']['fixed_word']==cells[1] and row['dfa']['final_state']==int(cells[2]),'Fixed L2 word/state mismatch')
                require(('SH_L2',labels) not in seen,'Duplicate fixed profile')
                seen.add(('SH_L2',labels))
                comparisons.append({'family':'SH_L2','operations':labels,'claimed_final':cells[2],'observed':row['dfa']})
                continue
            if len(cells) not in (7, 8) or not re.fullmatch('[EN]*', cells[1]):
                continue
            first = cells[0]
            if doc_index == 0 or doc_index == 2:
                fam, first = first.split(' ', 1)
            else:
                fam = family
            require(fam in table_results, 'Unknown profile family')
            labels = tuple(first.split(','))
            entry = next((r for r in table_results[fam]['rows'] if tuple(r['operations']) == labels), None)
            require(entry is not None, f'Profile operation mismatch {fam} {first}')
            key = (fam, labels)
            require(key not in seen, f'Duplicate profile {key}')
            seen.add(key)
            actual = entry['dfa']
            require(cells[1] == actual['u'] and int(cells[2]) == actual['q'] and int(cells[3]) == actual['minimum_exponent'] and int(cells[4]) == actual['run_states'][0], f'Seed/prefix mismatch {key}')
            if len(cells) == 8:
                require(int(cells[5]) == actual['EE_images'][0] and cells[6] == actual['v'], f'EE/suffix mismatch {key}')
                final_claim = cells[7]
            else:
                require(actual['EE_images'][0] == actual['run_states'][0] and cells[5] == actual['v'], f'Fixed point/suffix mismatch {key}')
                final_claim = cells[6]
            if final_claim.isdigit():
                require(actual['final_states'] == [int(final_claim)], f'Final state mismatch {key}')
            else:
                require(key == ('T2', ('D4',)), 'Unexpected transient')
                require(final_claim == '5 at c=2; 12 at c>=4', 'Unexpected transient claim')
                require(actual['run_states'] == [6,11] and actual['repeat_index'] == 1 and actual['period'] == 1 and actual['final_states'] == [5,12], 'Transient identity fails')
            comparisons.append({'family': fam, 'operations': labels, 'claimed_final': final_claim, 'observed': actual})
    require(len(seen) == sum(len(t['rows']) for t in table_results.values()), 'Profiles do not cover all rows')
    return comparisons

def fixed_word(p):
    require(all(v.a == 0 and v.b >= 0 for v in p), 'Expected fixed tuple')
    return ''.join('E' * v.b + 'N' for v in p)

def conjugate(p):
    total, rows = 0, []
    for a in p:
        require(a.a == 0, 'Conjugation base must be fixed')
        total += a.b
        rows.append(total)
    columns = [sum(s >= j for s in rows) for j in range(1, total+1)]
    bottom = list(reversed(columns))
    increments = [bottom[0]] + [v-u for u,v in zip(bottom,bottom[1:])]
    return pos(*increments), list(reversed(rows)), columns

class Logic:
    def __init__(self, machine, tables):
        self.machine, self.tables = machine, tables
        self.facts = {}
        self.calls, self.edges, self.certificates, self.bases = [], [], [], []
    def domain(self, p, lower, target_lower, target_parity):
        require(p.a >= 0, 'Decreasing unbounded substitution')
        minimum = p.at(lower)
        require(minimum >= target_lower and minimum % 2 == target_parity and (2*p.a) % 2 == 0, 'Theorem domain/parity failure')
        return {'source_domain': f'x={lower}+2n, n>=0', 'substitution': str(p), 'minimum': minimum, 'step': 2*p.a, 'target_minimum': target_lower, 'target_parity': target_parity}
    def value(self, name, p, lower, child):
        p = lin(p)
        if name in self.facts:
            pattern, target_lower, value = self.facts[name]
            target = tuple(Lin(v.a*p.a, v.a*p.b+v.b) for v in pattern)
            domain = self.domain(p,lower,target_lower,target_lower%2)
            source = 'new complete mex theorem ' + name
        elif name in ('F1_even','F2_odd','F2_even','F3_odd','F3_even','F4_odd','F4_even'):
            k = int(name[1]); parity = 0 if name.endswith('even') else 1
            target = pos(1,*([0]*k),p,1)
            domain = self.domain(p,lower,1,parity)
            value = {1:{0:1,1:2},2:{0:2,1:1},3:{0:1,1:2},4:{0:2,1:1}}[k][parity]
            source = 'CRIM4_Q_TERMINAL_TWO_SUPPORT.md §2 (6)' if k <= 2 else 'CRIM4_Q_D4_U1_OBSTRUCTION.md §4 (4)/(5)'
        elif name == 'C_prefix_F':
            target=pos(1,1,0,0,p,0,1); value=2
            domain=self.domain(p,lower,4,0); source='CRIM4_Q_FOUR_LEFT_ONES_REDUCTION.md Part I §7, q=0 k=1'
        elif name == 'A3_even':
            target=pos(1,0,0,0,p,1,0); value=2
            domain=self.domain(p,lower,2,0); source='CRIM4_Q_O_D6_FIRST_DECREMENT_OBSTRUCTION.md §4 (11)'
        elif name == 'old_T_odd':
            target=pos(1,1,0,0,0,p,1,0); value=2
            domain=self.domain(p,lower,3,1); source='CRIM4_Q_O_D6_FIRST_DECREMENT_OBSTRUCTION.md §6 (12)'
        elif name == 'T4_even':
            target=pos(1,0,0,0,0,p,2); value=1
            domain=self.domain(p,lower,2,0); source='CRIM4_Q_O_D6_FOUR_ZERO_REPLY_OBSTRUCTION.md §3 (3)'
        elif name == 'OAE_Y':
            prefix=pos(2,0,0,0)
            _, rows, cols=conjugate(prefix)
            require(rows==[2,2,2,2] and cols==[4,4] and all(v%2==0 for v in rows[::2]+cols[::2]), 'OAE hypothesis fails')
            require(fixed_word(prefix)=='EENNNN', 'OAE word error')
            target=prefix+pos(p,1,0); value=1
            domain=self.domain(p,lower,3,1)
            domain.update({'n':1,'n_positive_odd':True,'prefix_rows_top_down':rows,'prefix_columns_left_right':cols,'literal_concatenation':True})
            source='CRIM4_Q_POSITIVE_AUXILIARY_LEMMAS.md Theorem 3 (specified Y suffix only)'
        elif name.startswith('hook'):
            k=int(name[4:]); target=pos(1,*([0]*k),p)
            domain=self.domain(p,lower,1,p.at(lower)%2)
            value=3 if (k+p.at(lower))%2==0 else 0
            source='CRIM4_Q_FOUR_LEFT_ONES_REDUCTION.md Part III hook input'
        elif name in ('bare_odd_two','S2_odd_two'):
            target=pos(p,2) if name=='bare_odd_two' else pos(1,1,p,2); value=2
            domain=self.domain(p,lower,3,1); source='CRIM4_Q_TWO_LEFT_ONES_LEMMAS.md §2.4'
        elif name == 'A_induction':
            require(p == X-2 and lower == 3, 'Wrong induction shift or domain')
            require(any(b['name']=='A1' for b in self.bases), 'Missing actual induction base')
            target=pos(1,0,1,0,0,p,1); value=2
            domain=self.domain(p,lower,1,1)
            domain.update({'rank':'(x-1)/2','predecessor_rank':'(x-3)/2','rank_difference':-1,'least_target':'A1'})
            source='strict induction hypothesis for A with actual A1 conjugate base'
        elif name == 'Q_star':
            target=pos(1,0,1,0,0); value=2
            require(any(b['name']=='Q_star' for b in self.bases), 'Missing Q-star base')
            domain={'fixed':True}; source='fixed conjugation Q_star ≅ (3,2)'
        elif name=='shared_Z':
            target=pos(2,0,0,1,1);value=2
            require(any(b['name']=='shared_Z' for b in self.bases),'Missing shared fixed Z conjugation')
            domain={'fixed':True};source='fixed conjugation Z ≅ (1,1,3,0)'
        elif name=='R2_even':
            target=pos(1,0,0,p,0);value=1
            domain=self.domain(p,lower,1,0);source='CRIM4_Q_FOUR_LEFT_ONES_REDUCTION.md Part III §2 (2.3)'
        elif name=='Mrow_odd':
            target=pos(2,0,0,p);value=3
            domain=self.domain(p,lower,1,1);source='CRIM4_Q_FOUR_LEFT_ONES_REDUCTION.md Part I §6'
        elif name=='S2_rectangle_odd':
            target=pos(1,1,p,0);value=2
            domain=self.domain(p,lower,3,1);source='CRIM4_Q_TWO_LEFT_ONES_LEMMAS.md §2.3 (2.3)'
        elif name=='EvenL':
            target=pos(2,0,0,p,1);value=1
            domain=self.domain(p,lower,4,0);source='CRIM4_Q_ORIGINAL_D4_REDUCTION.md §7; c>=4 only'
        elif name=='L_even':
            require('SH_L2' in self.facts and self.facts['SH_L2'][2]==1,'Missing new L2 mex proof')
            target=pos(2,0,0,p,1);value=1
            domain=self.domain(p,lower,2,0)
            domain.update({'piecewise_partition':['p=2: new fixed SH_L2 complete mex','p>=4 even: old EvenL contract'],'old_EvenL_lower_bound_unchanged':4})
            source='assembly of new fixed L2 and old EvenL, disjoint exhaustive even-domain cases'
        elif name=='Dold':
            target=pos(2,0,0,p,1);value=2
            domain=self.domain(p,lower,3,1);source='CRIM4_Q_SECOND_ZERO_LAST_REPLY.md §2 (2)'
        elif name=='Uold':
            target=pos(3,0,p,1);value=2
            domain=self.domain(p,lower,2,0);source='CRIM4_Q_FOUR_LEFT_ONES_REDUCTION.md Part I §4.1'
        elif name=='Wold':
            target=pos(3,0,p,0,1);value=2
            domain=self.domain(p,lower,3,1);source='CRIM4_Q_FOUR_LEFT_ONES_REDUCTION.md Part I §4.3'
        elif name=='ThreeRow':
            target=pos(3,0,0,p);value=2
            domain=self.domain(p,lower,1,1);source='CRIM4_Q_THREE_TWO_ZERO_ROW.md (1)'
        elif name=='Mone':
            target=pos(1,2,0,p,1);value=2
            domain=self.domain(p,lower,3,1);source='CRIM4_Q_LEFT_ZERO_BOUNDARY.md §3 (4)'
        else:
            raise AssertionError('Unknown theorem '+name)
        require(target == child, f'Theorem target mismatch {name}: {display(child)} versus {display(target)}')
        rec={'contract':name,'source':source,'tuple':display(child),'value':value,'domain':domain}
        self.calls.append(rec)
        return value, rec
    def exact(self, family, label, name, parameter):
        _,_,_,lower,_=TABLES[family]
        child=self.tables[family]['moves'][label]
        value, rec=self.value(name,parameter,lower,child)
        return {'kind':'exact','value':value,'justification':rec}
    def zero(self, family, label):
        _,_,_,lower,_=TABLES[family]
        child=self.tables[family]['moves'][label]
        profile=self.machine.profile(child,lower)
        require(profile['all_accepting'],f'Claimed zero rejected: {family} {label}')
        return {'kind':'exact','value':0,'justification':{'method':'DFA accepting on full orbit','profile':profile}}
    def reply(self, family,label,op,name,parameter):
        _,_,_,lower,_=TABLES[family]
        child=self.tables[family]['moves'][label]
        target=apply(child,op,lower)
        value,rec=self.value(name,parameter,lower,target)
        edge={'source':display(child),'operation':op,'target':display(target),'domain_lower':lower,'value':value,'contract':rec}
        self.edges.append(edge)
        return {'kind':'excluded','value':value,'justification':edge}
    def mex(self,family,target,rules):
        rows=self.tables[family]['rows']
        require(len(rules)==len(rows),'Mex certificate row count mismatch')
        exact=set(); certificate=[]
        for row,proof in zip(rows,rules):
            if proof['kind']=='exact':
                require(proof['value']!=target,'Target occurs as an option')
                exact.add(proof['value'])
            else:
                require(proof['kind']=='excluded' and proof['value']==target,'Insufficient exclusion')
            certificate.append({'operations':row['operations'],'child':row['child'],'proof':proof})
        require(set(range(target)).issubset(exact),'Missing smaller mex witnesses')
        self.facts[family]=(TABLES[family][2],TABLES[family][3],target)
        self.certificates.append({'family':family,'value':target,'known_option_values':sorted(exact),'complete_rows':certificate})
    def base(self,name,p,q,contract):
        actual,rows,cols=conjugate(p)
        w,wq=fixed_word(p),fixed_word(q)
        require(actual==q,'Partition conjugation mismatch')
        require(w[::-1].translate(str.maketrans('EN','NE'))==wq,'Boundary conjugation mismatch')
        value,rec=self.value(contract,lin(3),1,q)
        require(value==2,'Base needs two')
        self.bases.append({'name':name,'source_tuple':display(p),'target_tuple':display(q),'source_word':w,'target_word':wq,'rows_top_down':rows,'columns_left_right':cols,'value':value,'contract':rec})
    def explicit_edge(self,name,p,op,q,lower):
        actual=apply(p,op,lower)
        require(actual==q,'Literal edge mismatch '+name)
        rec={'name':name,'source':display(p),'operation':op,'target':display(q),'domain_lower':lower}
        self.edges.append(rec)
        return rec

def proof_logic(machine,tables):
    L=Logic(machine,tables)
    E,Z,R=L.exact,L.zero,L.reply
    L.mex('T2',1,[Z('T2','D1'),R('T2','D4','D5','F2_odd',X-1),E('T2','D5','F2_even',X),R('T2','M12','D4','F1_even',X),E('T2','M45','hook2',X+2),E('T2','drop','hook2',X)])
    L.mex('T3',2,[Z('T3','D1'),Z('T3','D5'),E('T3','D6','F3_even',X),E('T3','M12','T2',X),E('T3','M56','hook3',X+2),E('T3','drop','hook3',X)])
    L.explicit_edge('terminal source L -> T3',pos(1,1,0,0,0,X,2),'D1',pos(1,0,0,0,X,2),2)
    L.mex('S',1,[Z('S','D1'),Z('S','D5'),Z('S','M12'),Z('S','M56')])
    L.mex('R',1,[Z('R','D1'),R('R','D5','D7','OAE_Y',X-1),R('R','D6','D7','S',X),Z('R','D7'),Z('R','M12'),Z('R','M56'),Z('R','M67'),R('R','drop','D1','F3_even',X)])
    L.mex('Y',2,[Z('Y','D1'),R('Y','D2','drop','F4_even',X),R('Y','D6','D8','old_T_odd',X-1),R('Y','D7','M23','C_prefix_F',X),R('Y','D8','D1','A3_even',X),E('Y','M12','R',X),R('Y','M23','D6','C_prefix_F',X),R('Y','M67','D1','F3_odd',X+1),R('Y','M78','D1','T3',X),Z('Y','drop')])
    v_reply=E('V','D3','Y',X)
    require(v_reply['value']==2,'V lacks direct value-two option')
    L.certificates.append({'family':'V','conclusion':'not two','direct_option_label':'D3','direct_option_proof':v_reply,'no_exact_positive_value_assigned':True})
    # Check every additional V table information claim, even though the D3 edge
    # already proves the asserted obstruction.
    for label in ('D2','D6','D7','M12','M34'):
        Z('V',label)
    R('V','D1','D6','C_prefix_F',X)
    L.explicit_edge('O M67 -> V(d+1)',pos(1,1,1,0,0,1,X,1,1),'M67',pos(1,1,1,0,0,X+1,1,1),3)
    L.explicit_edge('V(c) D3 -> Y(c)',pos(1,1,1,0,0,X,1,1),'D3',pos(1,1,0,0,0,X,1,1),4)
    L.domain(X+1,3,4,0)
    L.base('A1',pos(1,0,1,0,0,1,1),pos(1,1,3,2),'S2_odd_two')
    L.base('Q_star',pos(1,0,1,0,0),pos(3,2),'bare_odd_two')
    L.mex('A',2,[E('A','D1','F2_odd',X),E('A','D3','F4_odd',X),R('A','D6','D6','A_induction',X-2),Z('A','D7'),Z('A','M12'),Z('A','M34'),Z('A','M67'),R('A','drop','drop','Q_star',X)])
    # The independently established fixed A1 base extends this theorem from
    # the induction-step domain >=3 to its stated positive-odd domain.
    L.facts['A']=(TABLES['A'][2],1,2)
    L.mex('B',2,[E('B','D1','T2',X),E('B','D3','T4_even',X),Z('B','D6'),R('B','D7','D6','A',X-1),Z('B','M12'),Z('B','M34'),Z('B','M67'),Z('B','drop')])
    L.explicit_edge('even A source -> A(c-1)',pos(1,0,1,0,0,X,1),'D6',pos(1,0,1,0,0,X-1,1),2)
    L.value('A',X-1,2,pos(1,0,1,0,0,X-1,1))
    L.explicit_edge('V M67 candidate',pos(1,1,1,0,0,X,1,1),'M67',pos(1,1,1,0,0,X+1,1),4)
    L.explicit_edge('M67 candidate D2 -> A(c+1)',pos(1,1,1,0,0,X+1,1),'D2',pos(1,0,1,0,0,X+1,1),4)
    L.value('A',X+1,4,pos(1,0,1,0,0,X+1,1))
    L.explicit_edge('V M78 candidate',pos(1,1,1,0,0,X,1,1),'M78',pos(1,1,1,0,0,X,2),4)
    L.explicit_edge('M78 candidate D2 -> B(c)',pos(1,1,1,0,0,X,2),'D2',pos(1,0,1,0,0,X,2),4)
    L.value('B',X,4,pos(1,0,1,0,0,X,2))
    # The shared-reply proof is reconstructed in its own namespace. It does
    # not call even Y, R, S, or T3 from the separate even-reply manuscript.
    shared_call_start=len(L.calls)
    L.base('shared_Z',pos(2,0,0,1,1),pos(1,1,3,0),'S2_rectangle_odd')
    L.mex('SH_L2',1,[E('SH_L2','D1','F2_even',2),E('SH_L2','D4','shared_Z',1),R('SH_L2','D5','D1','R2_even',2),R('SH_L2','M12','D1','F1_even',2),E('SH_L2','M45','Mrow_odd',3),Z('SH_L2','drop')])
    L.mex('SH_S',1,[Z('SH_S','D1'),Z('SH_S','D4'),Z('SH_S','D5'),Z('SH_S','M12'),Z('SH_S','M45'),Z('SH_S','M56')])
    L.mex('SH_T',1,[Z('SH_T','D1'),Z('SH_T','D4'),Z('SH_T','M12'),Z('SH_T','M45')])
    L.mex('SH_B_even',1,[Z('SH_B_even','D1'),R('SH_B_even','D4','D6','SH_S',X-1),R('SH_B_even','D5','D6','SH_T',X),Z('SH_B_even','D6'),Z('SH_B_even','M12'),Z('SH_B_even','M45'),Z('SH_B_even','M56'),R('SH_B_even','drop','D1','L_even',X)])
    L.mex('SH_R_odd',1,[Z('SH_R_odd','D1'),Z('SH_R_odd','D4'),Z('SH_R_odd','D5'),Z('SH_R_odd','M12'),E('SH_R_odd','M45','ThreeRow',X+2),E('SH_R_odd','drop','ThreeRow',X)])
    L.mex('SH_B_odd',2,[R('SH_B_odd','D1','drop','Dold',X),E('SH_B_odd','D4','SH_B_even',X-1),R('SH_B_odd','D5','M12','Wold',X),E('SH_B_odd','D6','SH_S',X),R('SH_B_odd','M12','D4','Wold',X),R('SH_B_odd','M45','M12','Uold',X+1),E('SH_B_odd','M56','SH_R_odd',X),Z('SH_B_odd','drop')])
    L.mex('SH_I',2,[R('SH_I','D1','drop','F2_even',X),Z('SH_I','D4'),Z('SH_I','D5'),Z('SH_I','M12'),Z('SH_I','M45'),E('SH_I','M56','EvenL',X)])
    L.mex('SH_Q',2,[E('SH_Q','D1','T2',X),Z('SH_Q','D4'),E('SH_Q','D5','EvenL',X),Z('SH_Q','M12'),Z('SH_Q','M45'),Z('SH_Q','drop')])
    L.mex('SH_A',2,[Z('SH_A','D1'),R('SH_A','D2','D6','C_prefix_F',X),R('SH_A','D5','M12','SH_B_odd',X-1),R('SH_A','D6','D2','C_prefix_F',X),R('SH_A','D7','D1','SH_I',X),E('SH_A','M12','SH_B_even',X),R('SH_A','M23','M45','Mone',X+1),R('SH_A','M56','D1','Dold',X+1),R('SH_A','M67','D1','SH_Q',X),Z('SH_A','drop')])
    L.explicit_edge('O M23 -> P(d)',pos(1,1,1,0,0,1,X,1,1),'M23',pos(1,2,0,0,1,X,1,1),3)
    L.explicit_edge('O-M23 child P(d) M56 -> shared A(d+1)',pos(1,2,0,0,1,X,1,1),'M56',pos(1,2,0,0,X+1,1,1),3)
    L.value('SH_A',X+1,3,pos(1,2,0,0,X+1,1,1))
    L.explicit_edge('O-M67 child V(d) M23 -> shared A(d+1)',pos(1,1,1,0,0,X+1,1,1),'M23',pos(1,2,0,0,X+1,1,1),3)
    L.value('SH_A',X+1,3,pos(1,2,0,0,X+1,1,1))
    shared_calls=L.calls[shared_call_start:]
    require(not any(c['contract'] in ('Y','R','S','T3','A','B') for c in shared_calls),'Shared proof improperly depends on the other new families')
    return {'mex_certificates':L.certificates,'contract_calls':L.calls,'literal_edges':L.edges,'fixed_bases':L.bases,'proved_families':{k:{'tuple':display(v[0]),'minimum':v[1],'parity':v[1]%2,'value':v[2]} for k,v in L.facts.items()}}

def main():
    parser=argparse.ArgumentParser(description=__doc__)
    parser.add_argument('--repo',type=Path,required=True)
    parser.add_argument('--proof-dir',type=Path,required=True)
    parser.add_argument('--output-dir',type=Path,required=True)
    args=parser.parse_args()
    started=utc()
    args.output_dir.mkdir(parents=True,exist_ok=True)
    proof_texts=[]; proofs=[]; sources={}; commands=[]
    def git(*tail):
        argv=['git','-C',str(args.repo),*tail]
        start=utc(); r=subprocess.run(argv,capture_output=True); end=utc()
        commands.append({'argv':argv,'start_utc':start,'end_utc':end,'exit':r.returncode,'stdout_sha256':sha(r.stdout),'stdout_bytes':len(r.stdout),'stderr':r.stderr.decode()})
        require(r.returncode==0,'git read failed: '+r.stderr.decode())
        return r.stdout
    head=git('rev-parse','HEAD').decode().strip()
    for name,want in PROOF_HASHES.items():
        data=(args.proof_dir/name).read_bytes()
        actual=sha(data)
        require(actual==want,'Frozen manuscript hash mismatch '+name)
        # Decode and inspect only after the preceding comparison succeeds.
        proof_texts.append(data.decode())
        proofs.append({'name':name,'sha256':actual,'bytes':len(data),'hash_verified_before_read':True})
    source_dir=args.output_dir/'pinned_sources'
    source_dir.mkdir(exist_ok=True)
    source_records=[]
    for name,want in SOURCE_HASHES.items():
        data=git('show',PIN+':research/'+name)
        require(sha(data)==want,'Pinned source hash mismatch '+name)
        (source_dir/name).write_bytes(data)
        sources[name]=data.decode()
        source_records.append({'path':'research/'+name,'sha256':sha(data),'bytes':len(data)})
    machine=Machine(sources['crim4_family_automaton_check.py'])
    results={}; total_pairs=0
    for name,(doc,section,p,lower,counts) in TABLES.items():
        raw=all_moves(p,lower)
        claimed=move_rows(proof_texts[doc],section)
        covered=[]; rows=[]; pairs=[]
        for labels,child,info in claimed:
            for label in labels:
                require(label in raw and raw[label]==child,f'Move-table mismatch {name} {label}')
            covered.extend(labels)
            rows.append({'operations':labels,'child':display(child),'dfa':machine.profile(child,lower),'manuscript_information':info})
        require(len(covered)==len(set(covered)) and set(covered)==set(raw),'Missing or duplicate raw operation '+name)
        require((len(raw),len(rows))==counts,'Count mismatch '+name)
        for i in range(len(claimed)):
            for j in range(i):
                answer=solve_equality(claimed[i][1],claimed[j][1],lower)
                require(answer['result']!='all' and not answer.get('in_domain',False),'Extra affine collision '+name)
                pairs.append({'left':claimed[i][0],'right':claimed[j][0],**answer})
        total_pairs+=len(pairs)
        results[name]={'source':display(p),'domain':f'x={lower}+2n, n>=0','moves':raw,'raw_count':len(raw),'distinct_count':len(rows),'rows':rows,'pair_count':len(pairs),'pair_equations':pairs}
    profile_checks=check_profiles(proof_texts,results,machine)
    logic=proof_logic(machine,results)
    old_residual=['D2','D8','M12','M23','M67','M89']
    intermediate_residual=[x for x in old_residual if x!='M67']
    new_residual=[x for x in old_residual if x not in ('M23','M67')]
    require(len(intermediate_residual)==5 and len(new_residual)==4,'Wrong residual subtraction')
    scope={'old_noncentral':old_residual,'even_reply_intermediate_noncentral':intermediate_residual,'removed_exactly':['M23','M67'],'new_noncentral':new_residual,'arbitrary_fixed_parameter_conditions':5,'d3_conditions':4,'central_condition':'G(C_d) != 2; only conditional on smaller O_(d-2)=2 for d>=5','original_parent_closed_odd_ge5':'13/18','original_parent_closed_d3':'12/18','unproved':['O=2','original D4 exclusion','original parent equality','general Q=3','staircase formula','Y2=2','shared A2=2']}
    # Record read-only current HEAD; mathematical inputs always remain at PIN.
    final_head=git('rev-parse','HEAD').decode().strip()
    for table in results.values():
        table['moves']={k:display(v) for k,v in table['moves'].items()}
    result={'verifier':'fresh independent symbolic implementation','started_utc':started,'ended_utc':utc(),'argv':sys.argv,'pinned_mathematical_commit':PIN,'observed_head_at_start':head,'observed_head_at_end':final_head,'proofs':proofs,'sources':source_records,'git_reads':commands,'dfa_literal':{'transitions':machine.transitions,'accepting':sorted(machine.accepting)},'tables':results,'profile_checks':profile_checks,'logic':logic,'scope':scope,'counts':{'complete_tables':len(results),'raw_operations':sum(t['raw_count'] for t in results.values()),'distinct_rows':sum(t['distinct_count'] for t in results.values()),'exact_pair_equations':total_pairs,'profiles':len(profile_checks),'full_mex_certificates':sum('value' in c for c in logic['mex_certificates']),'fixed_conjugations':len(logic['fixed_bases']),'source_contract_calls':len(logic['contract_calls']),'explicit_reply_edges':len(logic['literal_edges'])},'findings':{'P0':[],'P1':[],'P2':[]},'verdict':'ACCEPT all four frozen manuscripts, relative to fixed accepted old contracts','prohibited_methods_executed':[]}
    out=args.output_dir/'verification.json'
    out.write_text(json.dumps(result,ensure_ascii=False,indent=2)+'\n')
    print(json.dumps({'verdict':result['verdict'],'counts':result['counts'],'input_hashes':{x['name']:x['sha256'] for x in proofs},'transient':results['T2']['rows'][1]['dfa'],'fixed_conjugations':logic['fixed_bases'],'scope':scope,'verification_json_sha256':sha(out.read_bytes())},ensure_ascii=False,indent=2))

if __name__=='__main__':
    main()
