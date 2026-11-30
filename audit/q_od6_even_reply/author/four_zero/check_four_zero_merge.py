#!/usr/bin/env python3
"""Author bookkeeping: named one-step tables, exact affine identities, no SG engine."""
import argparse
import ast
import hashlib
import itertools
import json
from pathlib import Path
import subprocess
import sympy as sp

PIN='72d33fcc7e748547fafff40c010b604be76cd7a2'
SOURCES=[
 'research/CRIM4_COMPOSITION_GAME.md',
 'research/crim4_family_automaton_check.py',
 'research/CRIM4_Q_TWO_LEFT_ONES_LEMMAS.md',
 'research/CRIM4_Q_FOUR_LEFT_ONES_REDUCTION.md',
 'research/CRIM4_Q_D4_U1_OBSTRUCTION.md',
 'research/CRIM4_Q_D4_CGAP_OBSTRUCTION.md',
 'research/CRIM4_Q_LEFT_ZERO_BOUNDARY.md',
]
d=sp.Symbol('d',integer=True)
c=sp.Symbol('c',integer=True)
FAMILIES={
 'R':((2,0,0,0,d,2),d,3),
 'A':((1,0,0,0,0,c,2),c,2),
 'L':((1,1,0,0,0,d,2),d,3),
 'B':((1,1,0,0,0,0,d,2),d,3),
}
GROUPS={
 'R':[['D1'],['D5'],['D6'],['M12','M23','M34','M45'],['M56'],['drop']],
 'A':[['D1'],['D6'],['D7'],['M12','M23','M34','M45','M56'],['M67'],['drop']],
 'L':[['D1'],['D2'],['D6'],['D7'],['M12'],['M23','M34','M45','M56'],['M67'],['drop']],
 'B':[['D1'],['D2'],['D7'],['D8'],['M12'],['M23','M34','M45','M56','M67'],['M78'],['drop']],
}

def trim(t):
    while t and t[0]==0:t=t[1:]
    return tuple(t)

def raw_options(t):
    out=[]
    for i,x in enumerate(t):
        if x!=0:
            a=list(t);a[i]-=1;out.append(('D'+str(i+1),trim(a)))
    for i in range(len(t)-1):
        out.append(('M'+str(i+1)+str(i+2),t[:i]+(t[i]+t[i+1],)+t[i+2:]))
    out.append(('drop',t[:-1]))
    return out

def grouped(t):
    rows={}
    for op,a in raw_options(t):rows.setdefault(a,[]).append(op)
    return rows

def collision(a,b,var,lower):
    if len(a)!=len(b):return {'status':'different_lengths'}
    differences=[sp.expand(x-y) for x,y in zip(a,b)]
    nonzero=[v for v in differences if v!=0]
    if not nonzero:return {'status':'identical'}
    solutions=sp.solve(nonzero,[var],dict=True)
    admissible=[]
    for sol in solutions:
        z=sol.get(var)
        if z is None:raise AssertionError((a,b,solutions))
        if z.is_integer and z>=lower and (int(z)-lower)%2==0:admissible.append(str(z))
    assert not admissible,(a,b,admissible)
    return {'status':'no_domain_solution','solutions':[{str(k):str(v) for k,v in s.items()} for s in solutions]}

def main():
    parser=argparse.ArgumentParser()
    parser.add_argument('--repo',type=Path,required=True)
    parser.add_argument('--output',type=Path,required=True)
    args=parser.parse_args()
    sources={}
    texts={}
    for path in SOURCES:
        frozen=subprocess.check_output(['git','show',PIN+':'+path],cwd=args.repo)
        assert (args.repo/path).read_bytes()==frozen,path
        texts[path]=frozen.decode()
        sources[path]=hashlib.sha256(frozen).hexdigest()
    literals={}
    for node in ast.parse(texts['research/crim4_family_automaton_check.py']).body:
        if isinstance(node,ast.Assign):
            for target in node.targets:
                if isinstance(target,ast.Name) and target.id in {'TRANSITIONS','ACCEPTING'}:
                    value=node.value
                    if isinstance(value,ast.Call):
                        assert isinstance(value.func,ast.Name) and value.func.id=='frozenset'
                        value=value.args[0]
                    literals[target.id]=ast.literal_eval(value)
    transition=literals['TRANSITIONS']; accepting=set(literals['ACCEPTING'])
    def walk(q,w):
        for letter in w:q=transition[q][int(letter=='N')]
        return q
    def profile(t,var,lower):
        positions=[i for i,x in enumerate(t) if sp.sympify(x).has(var)]
        assert len(positions)==1
        i=positions[0];shift=sp.expand(t[i]-var);assert shift.is_Integer
        u=''.join('E'*int(x)+'N' for x in t[:i])
        v='N'+''.join('E'*int(x)+'N' for x in t[i+1:])
        q=walk(0,u);seed=lower+int(shift);assert seed>=1
        r=walk(q,'E'*seed);exceptions=[];start=lower
        if walk(r,'EE')!=r:
            exceptions.append({'parameter':lower,'exponent':seed,'run_state':r,'final_state':walk(r,v)})
            r=walk(r,'EE');start+=2;seed+=2
        assert walk(r,'EE')==r,(t,var,lower,r)
        s=walk(r,v)
        return {'u':u,'q':q,'seed_parameter':start,'exponent':seed,'r':r,'EE':walk(r,'EE'),'v':v,'s':s,'P':s in accepting,'exceptions':exceptions}
    observations={'pin':PIN,'source_sha256':sources,'families':{},'replies':[],'scope':'symbolic one-layer bookkeeping only; manuscript supplies positive-value proofs'}
    totals={'raw_operations':0,'distinct_successors':0,'collision_pairs':0,'periodic_profiles':0,'transient_exceptions':0}
    tables={}
    for name,(t,var,lower) in FAMILIES.items():
        rows=grouped(t);assert list(rows.values())==GROUPS[name]
        tables[name]=dict(raw_options(t))
        checks=[]
        for a,b in itertools.combinations(rows,2):checks.append(collision(a,b,var,lower))
        formatted=[]
        for child,ops in rows.items():
            p=profile(child,var,lower)
            formatted.append({'operations':ops,'child':list(map(str,child)),'profile':p})
            totals['periodic_profiles']+=1;totals['transient_exceptions']+=len(p['exceptions'])
        raw=len(raw_options(t));totals['raw_operations']+=raw;totals['distinct_successors']+=len(rows);totals['collision_pairs']+=len(checks)
        observations['families'][name]={'source':list(map(str,t)),'variable':str(var),'domain_start':lower,'step':2,'raw_count':raw,'distinct_count':len(rows),'rows':formatted,'collision_checks':checks}
    replies=[
      ('A central',tables['A']['D6'],'D7',(1,0,0,0,0,c-1,1),'F4 odd; c-1>=1'),
      ('A zero merge',tables['A']['M12'],'D6',(1,0,0,0,c,1),'F3 even; c>=2'),
      ('L D2',tables['L']['D2'],'D7',(1,0,0,0,0,d,1),'F4 odd; d>=3'),
      ('L central',tables['L']['D6'],'D2',(1,0,0,0,0,d-1,2),'A even; d-1>=2'),
      ('L terminal decrement',tables['L']['D7'],'D7',(1,1,0,0,0,d,0),'N old; d>=3'),
      ('B first decrement',tables['B']['D1'],'D1',(d,2),'bare terminal two; d>=3'),
      ('B terminal merge',tables['B']['M78'],'M23',(1,1,0,0,0,d+2),'L old; d+2>=5'),
      ('B drop',tables['B']['drop'],'M23',(1,1,0,0,0,d),'L old; d>=3'),
      ('U D3',(1,1,1,0,0,0,d,1,1),'D3',(1,1,0,0,0,0,d,1,1),'identification only'),
      ('Z terminal merge',(1,1,0,0,0,0,d,1,1),'M89',(1,1,0,0,0,0,d,2),'new B=2'),
      ('Y M12 row',(2,0,0,0,d,1,1),'M67',(2,0,0,0,d,2),'new R=2; optional secondary consequence'),
    ]
    for label,source,op,target,contract in replies:
        actual=dict(raw_options(source))[op]
        assert actual==target,(label,actual,target)
        observations['replies'].append({'label':label,'source':list(map(str,source)),'move':op,'target':list(map(str,target)),'contract':contract})
    totals['legal_edges']=len(replies)
    observations['observed_totals']=totals
    args.output.write_text(json.dumps(observations,indent=2)+'\n')
    print(json.dumps({'output':str(args.output),'observed_totals':totals,'source_files':len(sources)},indent=2))

if __name__=='__main__':main()
