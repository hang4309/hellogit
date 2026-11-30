#!/usr/bin/env python3
"""New named one-step affine tables and literal replies only. No SG computation."""
import ast, hashlib, json
from fractions import Fraction
from pathlib import Path
BASE=Path('/workspace/scratch/261f044369bd/open-math-research')
OUT=Path(__file__).parent
HASHES={
'research/crim4_family_automaton_check.py':'74c0a8d24c7156c167249ec96c67c6e64993e58092fefcc12da68ff5c77c3a66',
'research/CRIM4_Q_POSITIVE_AUXILIARY_LEMMAS.md':'9e0a8aa504a3b20c3f900f8f4f246e5d5aec85c7ed8afc242ec65d561c19a415',
'research/CRIM4_Q_SIX_LEFT_EVEN_ROW.md':'6308267004d537603b81069b3118a760d622118e11293bfaf4f9217935ca401e',
'research/CRIM4_Q_FOUR_LEFT_ONES_REDUCTION.md':'2dd99ae0beafe8a20137d4c6b13b06c5d4682727b98e8d108a8541b7c18b8a9e',
'research/CRIM4_Q_SIX_LEFT_ODD_BOUNDARY_CLOSURE.md':'07d23121378c6dac456ad181a66bd15fbc1a739d7587339c7ab33fbdaa9544b1',
}
for path,h in HASHES.items():assert hashlib.sha256((BASE/path).read_bytes()).hexdigest()==h,path
nodes=ast.parse((BASE/'research/crim4_family_automaton_check.py').read_text()).body
T=next(ast.literal_eval(n.value) for n in nodes if isinstance(n,ast.Assign) and any(isinstance(k,ast.Name) and k.id=='TRANSITIONS' for k in n.targets))
ACCEPT={0,1,2,4,10,14,16}
assert len(T)==17 and all(len(t)==2 for t in T)
C=lambda k:(0,k)
x=(1,0)
pref={k:tuple(map(C,v)) for k,v in {'V':(2,0,1,1),'U':(2,1,1,0),'R':(3,1,1,1),'W':(5,1),'R0':(3,1),'S':(1,1,3,1),'T':(2,0,1,1,1),'J':(2,1,1,0,1)}.items()}
ORBITS={}
def E_const(s,k):
    assert k>=0
    for _ in range(k):s=T[s][0]
    return s

def E_affine(s,a,b,lower,parity):
    if a==0:return E_const(s,b)
    assert a==1 and lower+b>=1
    seq=[];seen={};q=s
    while q not in seen:
        seen[q]=len(seq);seq.append(q);q=T[q][0]
    mu=seen[q];period=len(seq)-mu
    # Enumeration here is of a <=17-state automaton orbit, never parameter samples.
    first=lower+b;residue=(parity+b)%2
    states=set()
    for i in range(first,max(first,mu)+2*period):
        if i%2==residue:
            j=i if i<len(seq) else mu+(i-mu)%period
            states.add(seq[j])
    assert len(states)==1,(s,a,b,lower,parity,seq,mu,period,states)
    result=next(iter(states))
    ORBITS[str((s,a,b,lower,parity))]={'orbit':seq,'preperiod':mu,'period':period,'result':result}
    return result

def state(v,lower=4,parity=0):
    s=0
    for a,b in v:s=T[E_affine(s,a,b,lower,parity)][1]
    return s

def dec(v,i):
    w=list(v);a,b=w[i];w[i]=(a,b-1)
    assert a==1 or b>=1
    while w and w[0]==C(0):w.pop(0)
    return tuple(w)
def merge(v,i):
    a,b=v[i];c,d=v[i+1]
    return v[:i]+((a+c,b+d),)+v[i+2:]
def delete(v):return v[:-1]
def operations(v):
    result=[]
    for i,z in enumerate(v):
        if z!=C(0):result.append((f'D{i+1}',dec(v,i)))
    for i in range(len(v)-1):result.append((f'M{i+1},{i+2}',merge(v,i)))
    result.append(('Drop',delete(v)))
    return result

def collision(v,w,lower,parity):
    if len(v)!=len(w):return False
    root=None
    for (a,b),(c,d) in zip(v,w):
        da,db=a-c,b-d
        if da==0:
            if db!=0:return False
        else:
            r=Fraction(-db,da)
            if root is not None and r!=root:return False
            root=r
    if root is None:return True
    return root.denominator==1 and root>=lower and int(root)%2==parity

TABLES={};REPLIES=[]
def table(name,v,expected_nonp,lower=4,parity=0):
    raw=operations(v);groups={}
    for op,w in raw:groups.setdefault(w,[]).append(op)
    vs=list(groups)
    for i,w in enumerate(vs):
        for z in vs[i+1:]:assert not collision(w,z,lower,parity),(name,w,z)
    nonp={op for op,w in raw if state(w,lower,parity) not in ACCEPT}
    assert nonp==set(expected_nonp),(name,nonp,expected_nonp)
    assert any(state(w,lower,parity) in ACCEPT for _,w in raw),name
    TABLES[name]={'parent':v,'parameter':{'minimum':lower,'parity':parity},'raw_count':len(raw),'distinct_count':len(vs),'rows':[{'operations':ops,'child':w,'state':state(w,lower,parity),'P':state(w,lower,parity) in ACCEPT} for w,ops in groups.items()]}
    return dict(raw)

def reply(label,source,operation,target):
    kind,i=operation
    actual=dec(source,i) if kind=='D' else merge(source,i) if kind=='M' else delete(source)
    assert actual==target,(label,actual,target)
    REPLIES.append({'label':label,'source':source,'operation':[kind,None if kind=='Drop' else i+1],'target':target})

FIVE=('V','U','R','W','R0')
for p in FIVE:
    for tag,tail in [('A',((1,-1),C(1),C(0))),('B',(x,C(0),C(0)))]:
        rows=table(f'{tag}_{p}',pref[p]+tail,())
        assert all(state(w)==2 for w in rows.values())
for tag,tail in [('A',((1,-1),C(1),C(0))),('B',(x,C(0),C(0)))]:
    rows=table(f'{tag}_S',pref['S']+tail,('D1','M2,3'))
    reply(f'{tag}_S/D1',rows['D1'],('D',0),pref['R0']+tail)
    reply(f'{tag}_S/M23',rows['M2,3'],('M',0),pref['W']+tail)
for p in ('T','J'):
    for tag,tail in [('B',(x,C(0),C(0))),('C',((1,1),C(0)))]:
        rows=table(f'{tag}_{p}',pref[p]+tail,())
        assert all(state(w)==2 for w in rows.values())
for p in FIVE+('S',):
    k=len(pref[p]);v=pref[p]+(x,C(1),C(1))
    nonp=[f'D{k+1}',f'D{k+2}','Drop']
    if p=='S':nonp+=['D1','M2,3']
    rows=table(f'E_{p}',v,nonp)
    reply(f'E_{p}/central',rows[f'D{k+1}'],('D',len(v)-1),pref[p]+((1,-1),C(1),C(0)))
    reply(f'E_{p}/first-right',rows[f'D{k+2}'],('D',len(v)-1),pref[p]+(x,C(0),C(0)))
    reply(f'E_{p}/drop',rows['Drop'],('Drop',0),pref[p]+(x,))
    if p=='S':
        reply('E_S/D1',rows['D1'],('D',0),pref['R0']+(x,C(1),C(1)))
        reply('E_S/M23',rows['M2,3'],('M',0),pref['W']+(x,C(1),C(1)))
for p,p0 in [('T','V'),('J','U')]:
    v=pref[p]+(x,C(1),C(1));rows=table(f'E_{p}',v,('D7','M5,6','M6,7','Drop'))
    assert TABLES[f'E_{p}']['raw_count']==15 and TABLES[f'E_{p}']['distinct_count']==14
    reply(f'E_{p}/D7',rows['D7'],('D',7),pref[p]+(x,C(0),C(0)))
    reply(f'E_{p}/M56',rows['M5,6'],('D',4),pref[p0]+(x,C(1),C(1)))
    reply(f'E_{p}/M67',rows['M6,7'],('D',6),pref[p]+((1,1),C(0)))
    reply(f'E_{p}/drop',rows['Drop'],('Drop',0),pref[p]+(x,))
S6=(C(1),)*6
h=S6+(x,C(1),C(1));rows=table('H',h,('D1','D3','D5','D7','D8','M2,3','M4,5','Drop'))
assert TABLES['H']['raw_count']==TABLES['H']['distinct_count']==18
reply('H/D3',rows['D3'],('M',0),pref['T']+(x,C(1),C(1)))
reply('H/D5',rows['D5'],('M',0),pref['J']+(x,C(1),C(1)))
reply('H/D7',rows['D7'],('D',8),S6+((1,-1),C(1),C(0)))
reply('H/D8',rows['D8'],('D',8),S6+(x,C(0),C(0)))
reply('H/M23',rows['M2,3'],('M',0),pref['R']+(x,C(1),C(1)))
reply('H/M45',rows['M4,5'],('M',2),pref['S']+(x,C(1),C(1)))
reply('H/drop',rows['Drop'],('Drop',0),S6+(x,))
reply('H/D1 conditional',rows['D1'],('M',5),(C(1),)*5+((1,1),C(1)))
k=S6+(x,C(0),C(1))
krows=table('K',k,('D1','D2','D4','D6','D7','M1,2','M3,4','M5,6','Drop'),3,1)
assert TABLES['K']['raw_count']==17 and TABLES['K']['distinct_count']==16
reply('K central candidate',k,('D',6),S6+((1,-1),C(0),C(1)))
reply('parent M78',S6+((1,1),C(1)),('M',6),S6+((1,2),))
result={'scope':'New named one-step affine tables, literal replies, fixed DFA orbits; no SG evaluation or parameter sampling','fixed_commit':'5275716774783ba7434176e07e4f6d64d6062fac','fixed_source_sha256':HASHES,'tables':TABLES,'literal_replies':REPLIES,'exact_E_orbits':ORBITS,'mathematical_status':'H is conditional on its D1 avoiding 1; K remains open; right-interface exclusion unconditional'}
(OUT/'central_symbolic_ledger.json').write_text(json.dumps(result,indent=2)+'\n')
print(json.dumps({'named_tables':len(TABLES),'raw_rows':sum(t['raw_count'] for t in TABLES.values()),'distinct_rows':sum(t['distinct_count'] for t in TABLES.values()),'literal_replies':len(REPLIES),'E_orbits':len(ORBITS),'H_status':result['mathematical_status']},indent=2))
