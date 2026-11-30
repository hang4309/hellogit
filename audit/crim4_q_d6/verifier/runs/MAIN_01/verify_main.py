"""Fresh verifier's own narrow checker for the nine frozen D6 main tables.

Auxiliary mathematics is not rerun. Its previously sealed evidence is hash
checked only. The old DFA is AST literal data, never executable code here.
No SG calculation, recursive move expansion, parameter sampling or search.
"""
from pathlib import Path
from fractions import Fraction
import ast
import hashlib
import itertools
import json
import re

ROOT=Path('/workspace/scratch/ed9e1de5dec9/d6_verify')
FROZEN=ROOT/'frozen_inputs'
DOC=FROZEN/'CRIM4_Q_SIX_LEFT_D6_ODD_SUPPORT.md'
EXPECTED='3a7f326d3cedd8170b53ccaa446e6c7d57d04e6d6d439e574d577e3e9f2db3a4'
assert hashlib.sha256(DOC.read_bytes()).hexdigest()==EXPECTED
BODY=DOC.read_text()
MANIFEST=json.loads((ROOT/'MAIN_INPUT_HASH_MANIFEST.json').read_text())
SOURCE_TEXT={}
for rel,sha in MANIFEST['accepted_sources'].items():
    raw=(FROZEN/'accepted'/rel).read_bytes()
    assert hashlib.sha256(raw).hexdigest()==sha,rel
    SOURCE_TEXT[Path(rel).name]=raw.decode()

seal_path=ROOT/'AUXILIARY_JUDGMENT_SEAL.json'
assert hashlib.sha256(seal_path.read_bytes()).hexdigest()=='39fdfe955cfe5641b63d06dfee4b5dc367b6fe294aa4b0ecf2b89205d91c964a'
aux_seal=json.loads(seal_path.read_text())
for name,sha in aux_seal['files'].items():
    assert hashlib.sha256((ROOT/name).read_bytes()).hexdigest()==sha,('changed sealed auxiliary file',name)
aux_path=FROZEN/'CRIM4_Q_SIX_LEFT_D6_TERMINAL_SUPPORTS.md'
assert hashlib.sha256(aux_path.read_bytes()).hexdigest()=='45b163fbb4c7951a0822659eb09737f31e5b6044fcd5147b267747a67b3e21de'
assert MANIFEST['auxiliary']['sha256'] in BODY

T=A=None
for node in ast.parse(SOURCE_TEXT['crim4_family_automaton_check.py']).body:
    if not isinstance(node,ast.Assign):
        continue
    names={n.id for n in node.targets if isinstance(n,ast.Name)}
    if 'TRANSITIONS' in names:
        T=ast.literal_eval(node.value)
    if 'ACCEPTING' in names:
        v=node.value
        assert isinstance(v,ast.Call) and isinstance(v.func,ast.Name)
        assert v.func.id=='frozenset' and len(v.args)==1 and not v.keywords
        A=frozenset(ast.literal_eval(v.args[0]))
assert len(T)==17 and all(len(row)==2 and all(0<=x<17 for x in row) for row in T)
assert A==frozenset({0,1,2,4,10,14,16})

def coordinate(s):
    s=s.strip()
    if 'd' not in s:
        return (0,int(s))
    assert re.fullmatch(r'd(?:[+-]\d+)?',s),s
    return (1,int(s[1:] or 0))

def composition(s):
    s=s.strip().strip('`')
    assert s.startswith('(') and s.endswith(')'),s
    return tuple(coordinate(x) for x in s[1:-1].split(','))

def show(x):
    def c(v):
        a,b=v
        if a==0:
            return str(b)
        assert a==1
        return 'd'+(('+'+str(b)) if b>0 else str(b) if b<0 else '')
    return '('+','.join(c(v) for v in x)+')'

def minimum(c):
    a,b=c
    assert a>=0
    return 3*a+b

def trim(x):
    while x and x[0]==(0,0):
        x=x[1:]
    assert not x or minimum(x[0])>0
    return x

def apply(x,op):
    if op=='drop':
        assert x
        return x[:-1]
    if op.startswith('D'):
        i=int(op[1:])-1
        assert 0<=i<len(x) and minimum(x[i])>0
        return trim(x[:i]+((x[i][0],x[i][1]-1),)+x[i+1:])
    m=re.fullmatch(r'M(\d)(\d)',op)
    assert m,op
    i,j=(int(n)-1 for n in m.groups())
    assert 0<=i<j<len(x) and j==i+1
    return x[:i]+((x[i][0]+x[j][0],x[i][1]+x[j][1]),)+x[j+1:]

def complete_named_table(x):
    assert all(minimum(c)>=0 for c in x) and minimum(x[0])>0
    operations=[f'D{i+1}' for i,c in enumerate(x) if minimum(c)>0]
    operations += [f'M{i+1}{i+2}' for i in range(len(x)-1)]+['drop']
    table={}
    for operation in operations:
        table.setdefault(apply(x,operation),[]).append(operation)
    return table

def collision(x,y):
    if len(x)!=len(y):
        return None
    root=None
    for (a,b),(c,e) in zip(x,y):
        slope,constant=a-c,b-e
        if slope==0:
            if constant!=0:
                return None
        else:
            current=Fraction(-constant,slope)
            if root is not None and root!=current:
                return None
            root=current
    if root is None:
        return 'all-domain identity'
    if root.denominator==1 and root>=3 and root.numerator%2==1:
        return int(root)
    return None

def delta(q,word):
    assert set(word)<={'E','N'}
    for letter in word:
        q=T[q][letter=='N']
    return q

def profile(x):
    variable=[i for i,c in enumerate(x) if c[0]!=0]
    assert len(variable)==1
    i=variable[0]
    assert x[i][0]==1
    prefix=''.join('E'*b+'N' for a,b in x[:i])
    tail='N'+''.join('E'*b+'N' for a,b in x[i+1:])
    exponent=3+x[i][1]
    assert exponent>=1
    q=delta(0,prefix)
    r=delta(q,'E'*exponent)
    fixed=delta(r,'EE')
    assert fixed==r,(show(x),q,exponent,r,fixed)
    return {'fixed_prefix':prefix,'q':q,'seed_exponent':exponent,'r':r,
            'EE':fixed,'tail':tail,'last_state':delta(r,tail)}

def cells(line):
    return [x.strip() for x in line.strip().strip('|').split('|')]

profiles={}
for line in BODY.splitlines():
    if re.match(r'^\| p\d+ \|',line):
        p,q,e,r,f,tail,last=cells(line)
        profiles[p]={'q':int(q),'seed_exponent':int(e),'r':int(r),'EE':int(f),
                     'tail':tail.strip('`'),'last_state':int(last)}
assert len(profiles)==31

# Accepted-source exact formula anchors; their mathematical scope was read
# independently from these fixed accepted files, not from an author checker.
four=SOURCE_TEXT['CRIM4_Q_FOUR_LEFT_ONES_REDUCTION.md']
assert 'Now let T_d=(2,1,0,d) for odd d>=3.' in four
assert r'\boxed{G(T_d)=1\quad(d\ge3\text{ odd}).}\tag{4.3}' in four
assert 'C_c=(1,1,0,0,c)&1&2.' in four
assert 'All four hold for positive c.' in four
assert 'For every positive c, put A_c=(1,1,1,1,c).' in four
assert r'\boxed{G(A_c)=1\quad(c\text{ odd})' in four
three=SOURCE_TEXT['CRIM4_Q_THREE_LEFT_ONES_INTERFACE.md']
assert r'E_c=(1,1,1,c,1)\qquad(c\ge1).' in three
assert '1,&c\\text{ odd}' in three
ustar=SOURCE_TEXT['CRIM4_Q_FIVE_LEFT_ODD_TERMINAL_ZERO.md']
assert 'For odd d>=3 put' in ustar and 'U^*_d=(2,1,1,0,d,0)' in ustar
assert r'\boxed{G(U^*_d)=1\qquad(d\ge3\text{ odd}).}\tag{3}' in ustar
evenu=SOURCE_TEXT['CRIM4_Q_SIX_LEFT_EVEN_ROW.md']
assert 'For even c>=0 define' in evenu and 'U_c&=(2,1,1,0,c)' in evenu
assert r'G(V_c)=G(U_c)=G(R_c)=G(W_c)=1' in evenu
assert r'\qquad(c\ge0\text{ even}).}\tag{2}' in evenu
d8=SOURCE_TEXT['CRIM4_Q_SIX_LEFT_D8_ODD_SUPPORT.md']
start=d8.index('### C: `(1,1,1,1,1,0,d,0,0)`')
end=d8.index('\n### ',start+1)
d8c=d8[start:end]
assert 'Domain: odd d >= 3.' in d8c and 'G(C_d)=1.' in d8c
fiveeven=SOURCE_TEXT['CRIM4_Q_FIVE_LEFT_EVEN_INTERFACE.md']
assert 'For every even integer c>=4, put' in fiveeven
assert 'E_c=X_c(5,1)=(1,1,1,1,1,c,1).' in fiveeven
assert r'\boxed{G(E_c)=1\qquad(c\ge4\text{ even}).}' in fiveeven
old=SOURCE_TEXT['CRIM4_Q_POSITIVE_AUXILIARY_LEMMAS.md']
assert '**Theorem 3.** If $\\mu$ is OAE, including the empty partition' in old
assert r'G\bigl(\mu\diamond Y_d(n)\bigr)=1' in old
assert r'\quad(d\ge3\text{ odd},\ n\ge1\text{ odd}).' in old

def domain_call(expression,required_parity,required_minimum,source):
    a,b=coordinate(expression)
    assert a==1
    lower=3*a+b
    step=2*a
    assert lower>=required_minimum and lower%2==required_parity and step%2==0
    return {'source':source,'argument':expression,'least_argument':lower,
            'step':step,'required_minimum':required_minimum,
            'required_parity':'odd' if required_parity else 'even',
            'uniform_domain':'d=3+2k, integer k>=0'}

OLD_TARGETS={
    'OldT':('(2,1,0,d)','d',1,3,'Four Part II.4 equation (4.3)'),
    'OldCRow':('(1,1,0,0,d)','d',1,1,'Four Part I.6 and Part II equation (0.1)'),
    'ThreeOddInterface':('(1,1,1,d,1)','d',1,1,'Three-left interface equation (1)'),
    'Ustar':('(2,1,1,0,d,0)','d',1,3,'Five-left odd terminal-zero Section 2 equation (3)'),
    'EvenU':('(2,1,1,0,d+1)','d+1',0,0,'Six-left even row Section 2 equation (2)'),
    'FourOddRow':('(1,1,1,1,d)','d',1,1,'Four Part II statement'),
    'D8C':('(1,1,1,1,1,0,d,0,0)','d',1,3,'Accepted D8 Section 5 family C'),
    'FiveEven':('(1,1,1,1,1,d+1,1)','d+1',0,4,'Five-left even interface equation (1)'),
}
KNOWN={name:composition(spec[0]) for name,spec in OLD_TARGETS.items()}
source_calls={name:domain_call(arg,parity,lower,source)
              for name,(_,arg,parity,lower,source) in OLD_TARGETS.items()}
for name,x in {
    'T1':'(1,0,1,1,1,0,d,1,0)',
    'T2':'(1,1,1,0,1,0,d,1,0)',
    'T3':'(2,1,1,1,0,d,1,0)',
    'T4':'(1,1,2,1,0,d,1,0)',
}.items():
    KNOWN[name]=composition(x)
    source_calls[name]=domain_call('d',1,3,'Separately verified and sealed auxiliary '+name)

prefix=composition('(1,1,1,1,0,0)')
suffix=composition('(d,1,0)')
word=''.join('E'*b+'N' for a,b in prefix)
assert word=='ENENENENNN'
rows_bottom=[]
width=0
for letter in word:
    if letter=='E':
        width+=1
    else:
        rows_bottom.append(width)
rows=tuple(reversed(rows_bottom))
cols=tuple(sum(r>=j for r in rows) for j in range(1,width+1))
assert rows==(4,4,4,3,2,1) and cols==(6,5,4,3)
assert all(r%2==0 for r in rows[::2]) and all(c%2==0 for c in cols[::2])
KNOWN['T5']=composition('(1,1,1,1,0,0,d,1,0)')
assert prefix+suffix==KNOWN['T5']
source_calls['T5']=domain_call('d',1,3,'Old Theorem 3 with n=1')
source_calls['T5']['n']=1
source_calls['T5']['prefix']={'increments':show(prefix),'word':word,'rows':rows,'columns':cols,
                             'odd_indexed_rows_even':True,'odd_indexed_columns_even':True}

PARENTS={
    'B':('(2,0,1,d,0)','3.1 B'),
    'Ev':('(2,0,1,0,d-1,0)','3.2 Ev'),
    'Ej':('(2,1,0,0,d-1,0)','3.3 Ej'),
    'Ep':('(3,1,0,d-1,0)','3.4 Ep'),
    'Wv':('(2,0,1,0,d,1)','4.1 Wv'),
    'Wj':('(2,1,0,0,d,1)','4.2 Wj'),
    'Wp':('(3,1,0,d,1)','4.3 Wp'),
    'A':('(1,1,1,1,0,d,1)','5.1 Complete A table'),
    'H':('(1,1,1,1,1,0,d,1,1)','7.1 Complete H table'),
}
SOURCE_MARKERS={
    'OldT':'OldT,','OldCRow':'OldCRow,','ThreeOddInterface':'ThreeOddInterface',
    'Ustar':'Ustar,','EvenU':'EvenU at','FourOddRow':'FourOddRow at',
    'D8C':'accepted D8 C_d,','FiveEven':'FiveEven at',
    'T1':'T1_d,','T2':'T2_d,','T3':'T3_d,','T4':'T4_d,','T5':'Old with prefix',
    'B':'B_d,','Ev':'Ev_d =','Ej':'Ej_d =','Ep':'Ep_d =',
    'Wv':'Wv_d,','Wj':'Wj_d,','Wp':'Wp_d,','A':'A_d,',
}
totals={'families':0,'raw_operations':0,'distinct_children':0,'P_children':0,'N_children':0,'literal_replies':0,'pairwise_collision_obligations':0}
observations={}
used_sources=set()
new_domains={name:domain_call('d-1',0,2,'New full all-P theorem equation (3)') for name in ['Ev','Ej','Ep']}
for name,(text,heading_text) in PARENTS.items():
    parent=composition(text)
    heading=re.search(r'^### '+re.escape(heading_text)+r': `([^`]+)`\s*$',BODY,re.M)
    assert heading and composition(heading.group(1))==parent,(name,'heading')
    next_heading=re.search(r'^#{2,3} ',BODY[heading.end():],re.M)
    body=BODY[heading.end():heading.end()+next_heading.start() if next_heading else None]
    stated=re.search(r'(\d+) raw operations, (\d+) distinct children: (\d+) P and (\d+) N',body)
    assert stated,name
    table=complete_named_table(parent)
    comparisons=[]
    for left,right in itertools.combinations(table,2):
        found=collision(left,right)
        assert found is None,(name,show(left),show(right),found)
        comparisons.append([show(left),show(right),'no solution in odd d>=3'])
    parsed={}
    row_records=[]
    P=N=0
    for line in body.splitlines():
        if not re.match(r'^\| (?:D\d|M\d|drop)',line):
            continue
        op_text,child_text,state_text,reason=cells(line)
        operations=op_text.split(', ')
        child=composition(child_text)
        assert child not in parsed
        parsed[child]=operations
        assert child in table and set(operations)==set(table[child]),(name,operations,show(child))
        state,pid=state_text.split(' / ')
        observed=profile(child)
        assert int(state)==observed['last_state']
        assert {k:v for k,v in observed.items() if k!='fixed_prefix'}==profiles[pid],(name,operations,observed,profiles[pid])
        row={'operations':operations,'child':show(child),'profile_name':pid,'profile':observed}
        if observed['last_state'] in A:
            assert reason=='P, hence SG 0'
            row['classification']='P (exact SG 0)'
            P+=1
        else:
            m=re.fullmatch(r'(D\d+|M\d+|drop) to `([^`]+)` = 1 \((.*)\)',reason)
            assert m,(name,reason)
            op,target_text,claimed_source=m.groups()
            target=composition(target_text)
            matches=[n for n,x in KNOWN.items() if x==target]
            assert len(matches)==1,(name,'not uniquely established before use',show(target),matches)
            dependency=matches[0]
            assert claimed_source.startswith(SOURCE_MARKERS[dependency]),(name,claimed_source,dependency)
            assert apply(child,op)==target,(name,operations,op,show(target))
            row['classification']='N; SG 1 excluded by actual reply, with no exact N value inferred'
            row['reply']={'operation':op,'target':show(target),'dependency':dependency,
                          'claimed_source':claimed_source,'source_value':1}
            used_sources.add(dependency)
            N+=1
            totals['literal_replies']+=1
        row_records.append(row)
    assert parsed==table,(name,'complete ledger mismatch')
    counts=(sum(map(len,table.values())),len(table),P,N)
    assert counts==tuple(map(int,stated.groups())),(name,counts,stated.groups())
    assert P>0 and N==sum('reply' in row for row in row_records)
    KNOWN[name]=parent
    observations[name]={'parent':text,'raw_operations':counts[0],'distinct_children':counts[1],
                        'P_children':P,'N_children':N,'rows':row_records,
                        'collision_equation_results':comparisons,
                        'mex_obligation':'zero occurs, every other child has an actual option of value one, hence no option has value one'}
    totals['families']+=1
    totals['raw_operations']+=counts[0]
    totals['distinct_children']+=counts[1]
    totals['P_children']+=P
    totals['N_children']+=N
    totals['pairwise_collision_obligations']+=len(comparisons)
    print(json.dumps({'family':name,'raw_operations':counts[0],'distinct_children':counts[1],
                      'P_children':P,'N_children':N,'all_domain_collision_pairs':len(comparisons),
                      'reply_targets':[r['reply']['dependency'] for r in row_records if 'reply' in r]},sort_keys=True))

assert totals=={'families':9,'raw_operations':93,'distinct_children':76,'P_children':53,'N_children':23,'literal_replies':23,'pairwise_collision_obligations':330}
assert set(source_calls)<=used_sources
assert all(observations[n]['N_children']==0 for n in ['B','Ev','Ej','Ep'])
assert min(r['profile']['seed_exponent'] for f in observations.values() for r in f['rows'])==1
for n in ['Ev','Ej','Ep']:
    central=[row for row in observations[n]['rows'] if any(v==(1,-2) for v in composition(row['child']))]
    assert len(central)==1 and central[0]['profile']['seed_exponent']==1
    assert central[0]['profile']['last_state'] in A

original_parent=composition('(1,1,1,1,1,1,d,1,1)')
assert apply(original_parent,'D6')==KNOWN['H']
hrows=observations['H']['rows']
p_operations=[row['operations'] for row in hrows if 'reply' not in row]
assert p_operations==[['D3'],['D7'],['D9'],['M23'],['M45'],['M56','M67'],['M89']]
assert not any('D6' in row['operations'] for row in hrows)
assert next(r for r in hrows if r['operations']==['D1'])['reply']['dependency']=='A'
assert next(r for r in hrows if r['operations']==['drop'])['reply']['dependency']=='A'
shared=composition('(1,1,1,1,0,0,d,1,1)')
assert shared not in KNOWN.values()
assert next(r for r in hrows if r['operations']==['D5'])['reply']['dependency']=='T5'
assert apply(shared,'D9')==KNOWN['T5']

evidence={'main_sha256':EXPECTED,'accepted_commit':MANIFEST['accepted_commit'],
          'auxiliary_seal_sha256':MANIFEST['auxiliary']['prior_judgment_seal_sha256'],
          'accepted_source_hashes':MANIFEST['accepted_sources'],
          'scope':'Exactly nine named complete one-step symbolic tables, plus explicitly prescribed replies and original D6 edge',
          'source_calls':source_calls,'new_even_support_domains':new_domains,
          'even_reparameterization':'c=d-1=2+2k; inverse d=c+1=3+2k, a bijection between the full stated domains',
          'families':observations,'totals':totals,
          'original_parent_edge':{'parent':show(original_parent),'operation':'D6','child':show(KNOWN['H'])},
          'H_P_operation_groups':p_operations,
          'dependency_order':list(PARENTS),
          'shared_candidate':'Not assigned an exact positive value; its displayed D9 edge to T5 excludes value one only'}
(ROOT/'main_observations.json').write_text(json.dumps(evidence,indent=2)+'\n')
print(json.dumps({'verified_obligations':totals,'source_call_endpoint_arguments':{n:s['least_argument'] for n,s in source_calls.items()},
                  'new_even_support_least_parameter':2,'least_central_child_E_exponent':1,
                  'auxiliary_mathematics_rerun':False,'prior_auxiliary_seal':'unchanged',
                  'uniformity':'Exact d=3+2k seed/EE identities and affine equality equations, with no parameter sampling.'},sort_keys=True))
