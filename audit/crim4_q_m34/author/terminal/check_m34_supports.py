"""Author transcription check of R, Z, U, V only; no SG evaluation.

Complete named affine one-step ledgers, exact collision equations, exact
finite DFA seed/EE identities, and each prescribed reply applied once.
Old code is AST-read as literal transition data, never executed/imported.
"""
from pathlib import Path
from fractions import Fraction
import ast,hashlib,json,subprocess

ROOT=Path('/workspace/scratch/ed9e1de5dec9')
REPO=ROOT/'open-math-research'
BASE='9b1535a18da79a7b65d1c0bd6d3033e035957f87'
OUT=Path(__file__).parent
SOURCE_PATHS=[
 'research/CRIM4_COMPOSITION_GAME.md',
 'research/crim4_family_automaton_check.py',
 'research/CRIM4_Q_POSITIVE_AUXILIARY_LEMMAS.md',
 'research/CRIM4_Q_FIRST_LEFT_MERGE.md',
 'research/CRIM4_Q_SIX_LEFT_V2_FIRST_MERGE_REDUCTION.md',
]
sources={p:subprocess.check_output(['git','show',BASE+':'+p],cwd=REPO) for p in SOURCE_PATHS}
source_hashes={p:hashlib.sha256(v).hexdigest() for p,v in sources.items()}
T=P=None
for node in ast.parse(sources[SOURCE_PATHS[1]].decode()).body:
    if isinstance(node,ast.Assign):
        names=[x.id for x in node.targets if isinstance(x,ast.Name)]
        if 'TRANSITIONS' in names:T=ast.literal_eval(node.value)
        if 'ACCEPTING' in names:P=set(ast.literal_eval(node.value.args[0]))
assert T is not None and P is not None

def term(x):
    if isinstance(x,int):return (0,x)
    assert x.startswith('d')
    return (1,int(x[1:] or '0'))
def minimum(x):return 3*x[0]+x[1]
def shape(items):return tuple(term(x) for x in items)
def fmt(x):
    return '('+','.join(str(b) if a==0 else 'd'+('+'+str(b) if b>0 else str(b) if b else '') for a,b in x)+')'
def trim(x):
    while x and x[0]==(0,0):x=x[1:]
    return x
def apply(x,op):
    if op=='drop':return x[:-1]
    if op.startswith('D'):
        i=int(op[1:])-1;a,b=x[i]
        assert minimum(x[i])>0
        y=x[:i]+((a,b-1),)+x[i+1:]
        return trim(y) if i==0 else y
    assert op.startswith('M') and len(op)==3
    i,j=int(op[1])-1,int(op[2])-1;assert j==i+1
    a,b=x[i];c,e=x[j]
    return x[:i]+((a+c,b+e),)+x[j+1:]
def moves(x):
    ops=[f'D{i+1}' for i,v in enumerate(x) if v!=(0,0)]
    ops += [f'M{i+1}{i+2}' for i in range(len(x)-1)]+['drop']
    return [(op,apply(x,op)) for op in ops]
def transition(q,w):
    for ch in w:q=T[q][0 if ch=='E' else 1]
    return q
def word(x):
    assert all(a==0 and b>=0 for a,b in x)
    return ''.join('E'*b+'N' for a,b in x)
def profile(x):
    ids=[i for i,v in enumerate(x) if v[0]]
    assert len(ids)==1
    i=ids[0];a,b=x[i];assert a==1 and 3+b>=0
    u=word(x[:i]);v='N'+word(x[i+1:]);q=transition(0,u)
    r=transition(q,'E'*(3+b));s=transition(r,v)
    assert transition(r,'EE')==r,(fmt(x),q,r,b)
    return {'u':u,'q':q,'seed_exponent':3+b,'r':r,'EE':r,'v':v,'state':s}
def collision(x,y):
    if len(x)!=len(y):return {'solution_in_domain':None,'reason':'different lengths'}
    candidate=None
    for (a,b),(c,e) in zip(x,y):
        if a==c:
            if b!=e:return {'solution_in_domain':None,'reason':'inconsistent constant coordinate'}
        else:
            z=Fraction(e-b,a-c)
            if candidate is not None and candidate!=z:return {'solution_in_domain':None,'reason':'inconsistent variable equations'}
            candidate=z
    assert candidate is not None,'identical rows must be grouped'
    possible=candidate.denominator==1 and candidate>=3 and int(candidate)%2==1
    return {'solution_in_domain':int(candidate) if possible else None,'rational_candidate':str(candidate)}

OLD={
 'OldB2':shape([2,2,'d',1,0]),
 'OldS4':shape([1,1,1,1,'d',1,0]),
 'OldH':shape([3,1,1,'d',0]),
 'OldCor':shape([4,1,1,'d',0,0]),
}
FAMILIES={
 'R':shape([4,2,'d',1,0]),
 'Z':shape([1,1,2,2,'d',1,0]),
 'U':shape([1,3,1,1,'d',0,1]),
 'V':shape([1,0,2,1,1,'d',1,0]),
}
REPLIES={
 'R':{},
 'Z':{'D1':('D1','OldB2'),'D3':('D4','OldS4'),'M23':('M12','R')},
 'U':{'D1':('drop','OldH'),'D7':('M12','OldCor'),'M12':('D6','OldCor'),'drop':('D1','OldH')},
 'V':{'M12':('D2','OldS4')},
}
ledger={};complete=set(OLD);pair_total=raw_total=p_total=reply_total=0
for name,parent in FAMILIES.items():
    raw=moves(parent);groups={}
    for op,x in raw:groups.setdefault(x,[]).append(op)
    xs=list(groups);pairs=[]
    for i,x in enumerate(xs):
        for y in xs[i+1:]:
            c=collision(x,y);assert c['solution_in_domain'] is None,(name,fmt(x),fmt(y),c)
            pairs.append({'left':fmt(x),'right':fmt(y),**c})
    rows=[];used=set()
    for x,ops in groups.items():
        pr=profile(x);is_p=pr['state'] in P
        row={'ops':ops,'child':x,'tuple':fmt(x),'profile':pr,'is_P':is_p}
        if not is_p:
            keys=[op for op in ops if op in REPLIES[name]];assert len(keys)==1,(name,ops)
            key=keys[0];reply,target_name=REPLIES[name][key]
            assert target_name in complete,(name,target_name)
            target=(OLD|FAMILIES)[target_name]
            assert apply(x,reply)==target,(name,ops,reply,target_name)
            row['reply']={'operation':reply,'target_name':target_name,'target':target,'tuple':fmt(target)}
            used.add(key);reply_total+=1
        else:p_total+=1
        rows.append(row)
    assert used==set(REPLIES[name])
    assert any(row['is_P'] for row in rows)
    ledger[name]={'parent':parent,'parent_tuple':fmt(parent),'raw_operations':len(raw),'distinct_children':len(rows),'rows':rows,'pairwise_collisions':pairs}
    complete.add(name);pair_total+=len(pairs);raw_total+=len(raw)
    print(name,':',len(raw),'raw;',len(rows),'children;',sum(x['is_P'] for x in rows),'P;',len(used),'literal replies')

# Exact old-call hypotheses, checked symbolically rather than at samples.
mu=(1,1,1,1);bottom=[];s=0
for v in mu:s+=v;bottom.append(s)
rows=list(reversed(bottom));cols=[sum(r>=j for r in rows) for j in range(1,rows[0]+1)]
assert all(v%2==0 for v in rows[::2]) and all(v%2==0 for v in cols[::2])
assert word(shape(mu))=='ENENENEN'
cor=OLD['OldCor'];assert cor[0][1]>=3 and cor[-2:]==((0,0),(0,0))
length_coefficient=sum(a for a,b in cor);length_constant=sum(b for a,b in cor)+len(cor)
assert (length_coefficient,length_constant)==(1,12) # d+12 odd for odd d
assert apply(shape([1,2,2,'d',1,0]),'D1')==OLD['OldB2']
contracts={
 'OldB2':{'tuple':fmt(OLD['OldB2']),'source':'CRIM4_Q_FIRST_LEFT_MERGE.md section2 equation3, B2=(2,2)','domain':'unchanged odd d>=3'},
 'OldS4':{'tuple':fmt(OLD['OldS4']),'source':'CRIM4_Q_POSITIVE_AUXILIARY_LEMMAS.md Theorem3','domain':'unchanged odd d>=3, n=1','prefix_rows':rows,'prefix_columns':cols,'prefix_word':'ENENENEN'},
 'OldH':{'tuple':fmt(OLD['OldH']),'source':'CRIM4_Q_SIX_LEFT_V2_FIRST_MERGE_REDUCTION.md section7.2','domain':'unchanged odd d>=3'},
 'OldCor':{'tuple':fmt(OLD['OldCor']),'source':'CRIM4_Q_POSITIVE_AUXILIARY_LEMMAS.md Corollary1.1','word_length':'d+12, odd','initial_E_run':4,'terminal_N_run':3},
}
counts={'families':len(ledger),'raw_operations':raw_total,'distinct_parent_child_records':sum(x['distinct_children'] for x in ledger.values()),'P_children':p_total,'literal_N_replies':reply_total,'affine_pair_checks':pair_total}
result={'fixed_source_commit':BASE,'source_sha256':source_hashes,'contracts':contracts,'tables':ledger,'counts':counts}
(OUT/'m34_supports_ledger.json').write_text(json.dumps(result,indent=2)+'\n')
print(json.dumps(counts,sort_keys=True))
print('Author transcription check completed; no independent acceptance is claimed.')
