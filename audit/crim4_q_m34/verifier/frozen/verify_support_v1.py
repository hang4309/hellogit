#!/usr/bin/env python3
"""Independent one-step affine verification. No SG recursion or parameter scan.

Allowed calculations: one explicitly named parent table per family; exact
affine equality solving; fixed DFA prefix/seed/EE/tail identities; eight
specified replies, one endpoint reply and three stated original-L replies.
The draft is parsed only as a claim ledger, never as executable code.
"""
from pathlib import Path
from fractions import Fraction
from itertools import combinations
import hashlib
import json
import re

ROOT = Path('/workspace/scratch/ed9e1de5dec9/m34_fresh_verification')
MANUSCRIPT_SHA = '4d3af4d27a7f18ecbb632c6c2f7a086b8b71aaf1418ff1814d097e94d971bd25'
CONSTANTS_SHA = 'a0e23e1d9d6d0a5cbf9fbe2bd1733de6fd9dc65e13369b2f9683ccfd70052108'

def checked_bytes(relative, sha):
    data = (ROOT / relative).read_bytes()
    assert hashlib.sha256(data).hexdigest() == sha, relative
    return data

draft = checked_bytes('frozen/support_manuscript.md', MANUSCRIPT_SHA).decode()
constants = json.loads(checked_bytes('accepted/dfa_constants.json', CONSTANTS_SHA))
assert constants['accepted_source_sha256'] == '74c0a8d24c7156c167249ec96c67c6e64993e58092fefcc12da68ff5c77c3a66'
DELTA = constants['constants']['TRANSITIONS']
ACCEPTING = set(constants['constants']['ACCEPTING'])
assert len(DELTA) == 17 and all(len(row) == 2 for row in DELTA)
assert ACCEPTING == {0, 1, 2, 4, 10, 14, 16}

# An affine coordinate is exactly (a,b), meaning a*d+b on odd d >= 3.
def c(n):
    return (0, n)

D = (1, 0)

def tuple_of(*items):
    return tuple(x if isinstance(x, tuple) else c(x) for x in items)

PARENTS = {
    'R': tuple_of(4, 2, D, 1, 0),
    'Z': tuple_of(1, 1, 2, 2, D, 1, 0),
    'U': tuple_of(1, 3, 1, 1, D, 0, 1),
    'V': tuple_of(1, 0, 2, 1, 1, D, 1, 0),
}
TARGETS = {
    'OldB2': tuple_of(2, 2, D, 1, 0),
    'OldS4': tuple_of(1, 1, 1, 1, D, 1, 0),
    'OldH': tuple_of(3, 1, 1, D, 0),
    'OldCor': tuple_of(4, 1, 1, D, 0, 0),
    'R': PARENTS['R'],
}
REPLIES = {
    ('Z', 'D1'): ('D1', 'OldB2'),
    ('Z', 'D3'): ('D4', 'OldS4'),
    ('Z', 'M23'): ('M12', 'R'),
    ('U', 'D1'): ('drop', 'OldH'),
    ('U', 'D7'): ('M12', 'OldCor'),
    ('U', 'M12'): ('D6', 'OldCor'),
    ('U', 'drop'): ('D1', 'OldH'),
    ('V', 'M12'): ('D2', 'OldS4'),
}

def affine_text(x):
    a, b = x
    if a == 0:
        return str(b)
    assert a == 1
    return 'd' if b == 0 else 'd' + ('+' if b > 0 else '') + str(b)

def tuple_text(t):
    return '(' + ','.join(affine_text(x) for x in t) + ')'

def guaranteed_positive(x):
    a, b = x
    assert a >= 0
    return 3*a + b >= 1

def canonical(t):
    assert t and guaranteed_positive(t[0])
    assert all(a >= 0 and 3*a+b >= 0 for a,b in t)

def actual_move(t, label):
    """Apply only one explicitly requested legal move; never recurse."""
    canonical(t)
    if label == 'drop':
        result = t[:-1]
    elif label.startswith('D'):
        j = int(label[1:]) - 1
        assert 0 <= j < len(t) and guaranteed_positive(t[j]), (tuple_text(t), label)
        a,b = t[j]
        result = t[:j] + ((a,b-1),) + t[j+1:]
        if j == 0:
            while result and result[0] == c(0):
                result = result[1:]
    else:
        m = re.fullmatch(r'M([1-9])([1-9])', label)
        assert m
        i,j = int(m[1])-1, int(m[2])-1
        assert j == i+1 and 0 <= i and j < len(t)
        combined = (t[i][0]+t[j][0], t[i][1]+t[j][1])
        result = t[:i] + (combined,) + t[j+1:]
    if result:
        canonical(result)
    return result

def complete_one_step(t):
    """Only called on the four explicitly named parents."""
    canonical(t)
    labels = ['D'+str(i+1) for i,x in enumerate(t) if guaranteed_positive(x)]
    labels += ['M'+str(i+1)+str(i+2) for i in range(len(t)-1)]
    labels += ['drop']
    return [(label, actual_move(t,label)) for label in labels]

def collision(left,right):
    """Exact intersection of affine coordinate equations and odd d>=3."""
    if len(left) != len(right):
        return {'kind':'none', 'reason':'different tuple lengths'}
    candidate = None
    equations = []
    for (a,b),(u,v) in zip(left,right):
        slope, intercept = a-u, b-v
        equations.append([slope,intercept])
        if slope == 0:
            if intercept != 0:
                return {'kind':'none','reason':'inconsistent constant coordinate','equations_seen':equations}
        else:
            root = Fraction(-intercept,slope)
            if candidate is not None and candidate != root:
                return {'kind':'none','reason':'inconsistent affine roots','equations_seen':equations}
            candidate = root
    if candidate is None:
        return {'kind':'all','reason':'identical affine tuple'}
    inside = candidate.denominator == 1 and candidate.numerator >= 3 and candidate.numerator % 2 == 1
    return {'kind':'point' if inside else 'none','candidate':str(candidate),'reason':'inside domain' if inside else 'outside odd d>=3','equations':equations}

def read_word(state, word):
    for symbol in word:
        assert symbol in 'EN'
        state = DELTA[state][0 if symbol == 'E' else 1]
    return state

def profile(t):
    """Finite seed plus EE fixed point is an identity for all d=3+2k."""
    variable = [i for i,(a,b) in enumerate(t) if a]
    assert len(variable) == 1
    j = variable[0]
    assert t[j][0] == 1
    before = ''.join('E'*b+'N' for a,b in t[:j])
    after = 'N' + ''.join('E'*b+'N' for a,b in t[j+1:])
    assert all(a == 0 for a,b in t[:j]+t[j+1:])
    exponent = 3+t[j][1]
    assert exponent >= 0
    q = read_word(0,before)
    seed = read_word(q,'E'*exponent)
    loop = read_word(seed,'EE')
    assert loop == seed, (tuple_text(t),seed,loop)
    terminal = read_word(seed,after)
    return {'prefix':before,'q':q,'seed_exponent':exponent,'r':seed,'EE':loop,'tail':after,'final':terminal,'P':terminal in ACCEPTING}

def parse_tuple(text):
    text = text.strip().strip('`')
    assert text.startswith('(') and text.endswith(')')
    out = []
    for coordinate in text[1:-1].split(','):
        coordinate = coordinate.strip()
        if coordinate.startswith('d'):
            suffix = coordinate[1:]
            assert not suffix or re.fullmatch(r'[+-]\d+',suffix)
            out.append((1,int(suffix) if suffix else 0))
        else:
            assert re.fullmatch(r'\d+',coordinate)
            out.append(c(int(coordinate)))
    return tuple(out)

claimed_tables = {name:[] for name in PARENTS}
claimed_profiles = {}
current = None
for line in draft.splitlines():
    heading = re.match(r'### \d\.1 Complete ([RZUV]) table:',line)
    if heading:
        current = heading[1]
        continue
    if line.startswith('## '):
        current = None
    if not line.startswith('|'):
        continue
    cells = [x.strip() for x in line.strip().strip('|').split('|')]
    if current and re.fullmatch(r'(?:D\d+|M\d+|drop)(?:, (?:D\d+|M\d+|drop))*', cells[0]):
        labels = cells[0].split(', ')
        state, name = [x.strip() for x in cells[2].split('/')]
        claimed_tables[current].append({'labels':labels,'tuple':parse_tuple(cells[1]),'state':int(state),'profile':name,'exclusion':cells[3]})
    if re.fullmatch(r'p\d+',cells[0]):
        name,q,seed,r,ee,tail,final = cells
        assert name not in claimed_profiles
        claimed_profiles[name] = {'q':int(q),'seed_exponent':int(seed),'r':int(r),'EE':int(ee),'tail':tail.strip('`'),'final':int(final)}
assert len(claimed_profiles) == 17

ledger = {'domain':'d=3+2k, k any nonnegative integer','inputs':{'manuscript_sha256':MANUSCRIPT_SHA,'dfa_json_sha256':CONSTANTS_SHA},'families':{},'collision_obligations':[],'specified_replies':[],'claims_checked':[]}
counts = {}
closed = set()
seen_reply_keys = set()
for family,parent in PARENTS.items():
    raw = complete_one_step(parent)
    unique = {}
    for label,child in raw:
        unique.setdefault(child,[]).append(label)
    claimed = claimed_tables[family]
    assert len(claimed) == len(unique)
    observed_labels = [label for row in claimed for label in row['labels']]
    assert len(set(observed_labels)) == len(observed_labels)
    assert set(observed_labels) == {label for label,child in raw}
    expected_lookup = {row['tuple']:row for row in claimed}
    assert len(expected_lookup) == len(claimed)
    assert set(expected_lookup) == set(unique)
    records = []
    p_count = 0
    n_count = 0
    for child,labels in unique.items():
        row = expected_lookup[child]
        assert row['labels'] == labels,(family,labels,row['labels'])
        trace = profile(child)
        assert trace['final'] == row['state']
        expected_profile = claimed_profiles[row['profile']]
        assert all(trace[key] == value for key,value in expected_profile.items()), (family,labels,trace,expected_profile)
        record = {'operations':labels,'child':tuple_text(child),'trace':trace,'draft_profile':row['profile']}
        key = (family,labels[0])
        if trace['P']:
            p_count += 1
            assert 'P, hence SG 0' in row['exclusion']
            assert key not in REPLIES
            record['not_one_reason'] = 'DFA accepts, hence SG 0 under accepted P/N theorem'
        else:
            n_count += 1
            assert key in REPLIES,(family,labels)
            seen_reply_keys.add(key)
            reply,target_name = REPLIES[key]
            target = actual_move(child,reply)
            assert target == TARGETS[target_name]
            assert reply+' to' in row['exclusion']
            assert tuple_text(target) in row['exclusion']
            if target_name in PARENTS:
                assert target_name in closed
            certificate = {'family':family,'child_operations':labels,'child':tuple_text(child),'reply':reply,'target':tuple_text(target),'target_contract':target_name,'parameter':'unchanged d, odd d>=3'}
            ledger['specified_replies'].append(certificate)
            record['reply'] = certificate
            record['not_one_reason'] = 'has a specified legal SG-1 option, so cannot have SG 1'
        records.append(record)
    local_pairs = 0
    for (left,left_labels),(right,right_labels) in combinations(unique.items(),2):
        decision = collision(left,right)
        assert decision['kind'] == 'none',(family,left_labels,right_labels,decision)
        ledger['collision_obligations'].append({'family':family,'left_operations':left_labels,'right_operations':right_labels,'left':tuple_text(left),'right':tuple_text(right),'solution':decision})
        local_pairs += 1
    assert p_count >= 1
    assert p_count+n_count == len(unique)
    # This is the local mex certificate, not a numerical SG evaluator:
    # every child is either known 0 or has a known 1 child, hence no child
    # has value 1; a 0 child is explicitly present.
    closed.add(family)
    counts[family] = {'raw_operations':len(raw),'distinct_children':len(unique),'P':p_count,'N':n_count,'distinct_pair_equations':local_pairs}
    ledger['families'][family] = {'parent':tuple_text(parent),'counts':counts[family],'rows':records,'mex_certificate':'0 occurs and 1 is absent from the complete option set; SG=1'}
assert seen_reply_keys == set(REPLIES)
assert sum(x['distinct_pair_equations'] for x in counts.values()) == 226
assert counts == {
    'R':{'raw_operations':9,'distinct_children':8,'P':8,'N':0,'distinct_pair_equations':28},
    'Z':{'raw_operations':13,'distinct_children':12,'P':9,'N':3,'distinct_pair_equations':66},
    'U':{'raw_operations':13,'distinct_children':12,'P':8,'N':4,'distinct_pair_equations':66},
    'V':{'raw_operations':14,'distinct_children':12,'P':11,'N':1,'distinct_pair_equations':66},
}

# One explicitly named exclusion, with no exact SG claim for T.
T = tuple_of(1,2,2,D,1,0)
assert actual_move(T,'D1') == TARGETS['OldB2']
ledger['claims_checked'].append({'claim':'T != 1','from':tuple_text(T),'move':'D1 and leading trim','to':tuple_text(TARGETS['OldB2']),'contract':'OldB2, fixed prefix (2,2), odd d>=3'})

# Verify the finite OAE prefix and the precise protected-end call.
prefix = (1,1,1,1)
cumulative = []
total = 0
for value in prefix:
    total += value
    cumulative.append(total)
rows = list(reversed(cumulative))
columns = [sum(length >= j for length in rows) for j in range(1,rows[0]+1)]
assert rows == [4,3,2,1] and columns == [4,3,2,1]
assert all(x%2 == 0 for x in rows[::2]+columns[::2])
assert TARGETS['OldS4'][:4] == tuple(c(x) for x in prefix)
assert TARGETS['OldS4'][4:] == tuple_of(D,1,0)
cor = TARGETS['OldCor']
length = (sum(a for a,b in cor),sum(b for a,b in cor)+len(cor))
assert length == (1,12)
assert cor[0] == c(4) and cor[-2:] == (c(0),c(0))
ledger['claims_checked'].append({'claim':'OldS4 domain','OAE_rows':rows,'OAE_columns':columns,'suffix':'(d,1,0)=Y_d(1)','domain':'odd d>=3; n=1 odd'})
ledger['claims_checked'].append({'claim':'OldCor domain','target':tuple_text(cor),'canonical_length':'d+12, odd','initial_E_count':4,'terminal_N_at_least':3,'domain':'odd d>=3'})

# Three named original-L applications only: this is not a full L proof.
L = tuple_of(1,1,2,1,1,D,1,1)
for first,second,target_name in [('D2','D8','V'),('M23','D6','U'),('M45','D7','Z')]:
    middle = actual_move(L,first)
    target = actual_move(middle,second)
    assert target == PARENTS[target_name]
    ledger['claims_checked'].append({'claim':'specified L child is not 1','L':tuple_text(L),'first':first,'child':tuple_text(middle),'reply':second,'target':tuple_text(target),'contract':target_name})

output = ROOT / 'support_ledger_v1.json'
assert not output.exists()
output.write_text(json.dumps(ledger,indent=2,sort_keys=True)+'\n')
print(json.dumps({'counts':counts,'collision_obligations':len(ledger['collision_obligations']),'specified_N_replies':len(ledger['specified_replies']),'claimed_profiles_checked':len(claimed_profiles),'distinct_child_profiles_checked':sum(v['distinct_children'] for v in counts.values()),'endpoint':'T D1 -> OldB2, hence T != 1','dependency_order':['accepted contracts','R','Z/U/V'],'scope':'Four supports and T exclusion only; original L not closed here'},indent=2))
for family,data in ledger['families'].items():
    print('\n'+family+' '+data['parent'])
    for row in data['rows']:
        trace=row['trace']
        print(','.join(row['operations'])+' '+row['child']+' q='+str(trace['q'])+' E^'+str(trace['seed_exponent'])+' -> '+str(trace['r'])+' EE -> '+str(trace['EE'])+' tail='+trace['tail']+' state='+str(trace['final'])+' '+row['not_one_reason'])
    print(data['mex_certificate'])
print('\nAll 226 affine collision obligations and every specified literal reply are recorded in support_ledger_v1.json.')
