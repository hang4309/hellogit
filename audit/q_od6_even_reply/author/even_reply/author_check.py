#!/usr/bin/env python3
"""Seven specified symbolic one-layer mex tables; no SG evaluation or search."""
import argparse, ast, hashlib, itertools, json, subprocess
from pathlib import Path
import sympy as sp

PIN='72d33fcc7e748547fafff40c010b604be76cd7a2'
COMPANION_HASH='55cdfee12fd9c613c4de6ef8cd02208289e789c380aac28c4bbba9ee753e4b9c'
SOURCES=[
 'research/CRIM4_COMPOSITION_GAME.md',
 'research/crim4_family_automaton_check.py',
 'research/CRIM4_Q_FOUR_LEFT_ONES_REDUCTION.md',
 'research/CRIM4_Q_D4_U1_OBSTRUCTION.md',
 'research/CRIM4_Q_D4_CGAP_OBSTRUCTION.md',
 'research/CRIM4_Q_D4_SHORT_K_OBSTRUCTION.md',
 'research/CRIM4_Q_SIX_LEFT_D6_ODD_SUPPORT.md',
 'research/CRIM4_Q_THREE_TWO_ZERO_ROW.md',
 'research/CRIM4_Q_ORIGINAL_D4_REDUCTION.md',
]
c=sp.Symbol('c',integer=True)
FAMILIES={
 'E':(1,0,1,0,0,0,c),
 'T':(2,1,0,c),
 'F':(2,0,0,c,0),
 'J':(2,1,0,0,c,1),
 'N':(1,2,0,0,0,c,0),
 'M':(1,2,0,0,0,c,1),
 'K':(1,1,1,0,0,0,c,1),
}
GROUPS={
 'E':['D1','D3','D7','M12,M23','M34,M45,M56,M67','drop'],
 'T':['D1','D2','D4','M12','M23,M34','drop'],
 'F':['D1','D4','M12,M23,M34','M45,drop'],
 'J':['D1','D2','D5','D6','M12','M23,M34,M45','M56','drop'],
 'N':['D1','D2','D6','M12','M23,M34,M45,M56','M67,drop'],
 'M':['D1','D2','D6','D7','M12','M23,M34,M45,M56','M67','drop'],
 'K':['D1','D2','D3','D7','D8','M12','M23','M34,M45,M56,M67','M78','drop'],
}
P_ROWS={'E':['D1','D3','M34','drop'],'T':['D2','M12','M23','drop'],
 'F':['D4','M12','drop'],'J':['drop'],'N':['D1'],'M':['D2','M67'],'K':['D1','drop']}

def trim(t):
    while t and t[0]==0:t=t[1:]
    return tuple(t)
def moves(t):
    out=[]
    for i,x in enumerate(t):
        if x!=0:
            a=list(t);a[i]-=1;out.append(('D'+str(i+1),trim(a)))
    for i in range(len(t)-1):out.append(('M'+str(i+1)+str(i+2),t[:i]+(t[i]+t[i+1],)+t[i+2:]))
    out.append(('drop',t[:-1]));return out
def group(t):
    out={}
    for op,x in moves(t):out.setdefault(x,[]).append(op)
    return out

def main():
    ap=argparse.ArgumentParser();ap.add_argument('--repo',type=Path,required=True)
    ap.add_argument('--companion',type=Path,required=True);ap.add_argument('--output',type=Path,required=True)
    args=ap.parse_args();source_hashes={};texts={}
    companion=args.companion.read_bytes();assert hashlib.sha256(companion).hexdigest()==COMPANION_HASH
    for p in SOURCES:
        b=subprocess.check_output(['git','show',PIN+':'+p],cwd=args.repo)
        assert b==(args.repo/p).read_bytes(),p
        source_hashes[p]=hashlib.sha256(b).hexdigest();texts[p]=b.decode()
    literal={}
    for node in ast.parse(texts['research/crim4_family_automaton_check.py']).body:
        if isinstance(node,ast.Assign):
            for x in node.targets:
                if isinstance(x,ast.Name) and x.id in {'TRANSITIONS','ACCEPTING'}:
                    v=node.value
                    if isinstance(v,ast.Call):
                        assert isinstance(v.func,ast.Name) and v.func.id=='frozenset';v=v.args[0]
                    literal[x.id]=ast.literal_eval(v)
    tr=literal['TRANSITIONS'];accept=set(literal['ACCEPTING'])
    def walk(q,w):
        for a in w:q=tr[q][int(a=='N')]
        return q
    def profile(t):
        ix=[i for i,x in enumerate(t) if sp.sympify(x).has(c)]
        if not ix:
            w=''.join('E'*int(x)+'N' for x in t);s=walk(0,w)
            return {'fixed_word':w,'s':s,'P':s in accept}
        assert len(ix)==1;i=ix[0];shift=sp.expand(t[i]-c);assert shift.is_Integer
        u=''.join('E'*int(x)+'N' for x in t[:i]);v='N'+''.join('E'*int(x)+'N' for x in t[i+1:])
        q=walk(0,u);exponent=4+int(shift);assert exponent>=3
        r=walk(q,'E'*exponent);assert walk(r,'EE')==r,(t,r)
        s=walk(r,v)
        return {'u':u,'q':q,'exponent_at_c4':exponent,'r':r,'EE':walk(r,'EE'),'v':v,'s':s,'P':s in accept}
    out={'pin':PIN,'companion_sha256':COMPANION_HASH,'source_sha256':source_hashes,'domain':'all even c>=4','tables':{},'edges':[],'lower_bounds':{}}
    counts={'raw_operations':0,'distinct_successors':0,'collision_pairs':0,'variable_profiles':0,'fixed_profiles':0}
    raw={}
    for name,t in FAMILIES.items():
        rows=group(t);raw[name]=dict(moves(t));assert [','.join(a) for a in rows.values()]==GROUPS[name]
        pairs=[]
        for a,b in itertools.combinations(rows,2):
            if len(a)!=len(b):pairs.append({'type':'different_lengths'});continue
            dif=[sp.expand(x-y) for x,y in zip(a,b) if sp.expand(x-y)!=0];assert dif
            solutions=sp.solve(dif,[c],dict=True)
            for sol in solutions:
                z=sol[c];assert not(z.is_integer and z>=4 and int(z)%2==0),(a,b,z)
            pairs.append({'type':'no_even_solution_c_ge4','solutions':[{str(k):str(v) for k,v in so.items()} for so in solutions]})
        records=[]
        for child,ops in rows.items():
            pr=profile(child);counts['fixed_profiles' if 'fixed_word' in pr else 'variable_profiles']+=1
            records.append({'operations':ops,'child':list(map(str,child)),'profile':pr})
        for op in P_ROWS[name]:assert profile(raw[name][op])['P'],(name,op)
        n=len(moves(t));counts['raw_operations']+=n;counts['distinct_successors']+=len(rows);counts['collision_pairs']+=len(pairs)
        out['tables'][name]={'source':list(map(str,t)),'raw_count':n,'distinct_count':len(rows),'rows':records,'collision_checks':pairs}
    edges=[
      ('E central',raw['E']['D7'],'M12',(1,1,0,0,0,c-1),'Old L odd 2'),
      ('J D1',raw['J']['D1'],'drop',(1,1,0,0,c),'C row even 2'),
      ('J D2',raw['J']['D2'],'drop',(2,0,0,0,c),'R row even 2'),
      ('J M12',raw['J']['M12'],'M45',(3,0,0,c+1),'Three-two-zero odd row 2'),
      ('J zero merge',raw['J']['M23'],'drop',FAMILIES['T'],'new T=2'),
      ('N central',raw['N']['D6'],'D1',(2,0,0,0,c-1,0),'Old K odd 2'),
      ('N zero merge',raw['N']['M23'],'D1',FAMILIES['F'],'new F=2'),
      ('M D1',raw['M']['D1'],'D1',(1,0,0,0,c,1),'F3 even 1'),
      ('M M12',raw['M']['M12'],'D6',(3,0,0,0,c,0),'companion E even 1'),
      ('M zero merge',raw['M']['M23'],'D1',(2,0,0,c,1),'EvenL c>=4 value1'),
      ('M drop',raw['M']['drop'],'D2',(1,1,0,0,0,c),'L row even 1'),
      ('K D2',raw['K']['D2'],'drop',FAMILIES['E'],'new E=2'),
      ('K D3',raw['K']['D3'],'D1',(1,0,0,0,0,c,1),'F4 even 2'),
      ('K central',raw['K']['D7'],'M23',(1,2,0,0,0,c-1,1),'companion M odd 2'),
      ('K terminal decrement',raw['K']['D8'],'M23',FAMILIES['N'],'new N=2'),
      ('K M12',raw['K']['M12'],'drop',(2,1,0,0,0,c),'V row even 2'),
      ('K zero merge',raw['K']['M34'],'M12',FAMILIES['J'],'new J=2'),
      ('O D6',(1,1,1,0,0,1,c-1,1,1),'D6',(1,1,1,0,0,0,c-1,1,1),'source identification'),
      ('U reply',(1,1,1,0,0,0,c-1,1,1),'M78',FAMILIES['K'],'new K=2'),
      ('O M78',(1,1,1,0,0,1,c-1,1,1),'M78',(1,1,1,0,0,1,c,1),'source identification'),
      ('O V78 reply',(1,1,1,0,0,1,c,1),'D6',FAMILIES['K'],'new K=2'),
    ]
    for label,source,move,target,contract in edges:
        assert dict(moves(source))[move]==target,(label,dict(moves(source))[move],target)
        out['edges'].append({'label':label,'source':list(map(str,source)),'move':move,'target':list(map(str,target)),'contract':contract})
    bounds={
      'J M56':(raw['J']['M56'],[
        ('D5',(2,1,0,0,c),0,'DFA'),('D1',(1,1,0,0,c+1),1,'C row odd'),('M12',(3,0,0,c+1),2,'Three-two-zero odd row')]),
      'N D2':(raw['N']['D2'],[
        ('M12',(2,0,0,0,c,0),0,'DFA'),('D2',(1,0,0,0,0,c,0),1,'R4 even'),('D1',(1,0,0,0,c,0),2,'R3 even')]),
      'N last':(raw['N']['drop'],[
        ('D6',(1,2,0,0,0,c-1),0,'DFA'),('D2',(1,1,0,0,0,c),1,'L row even'),('D1',(2,0,0,0,c),2,'R row even')]),
      'K M78':(raw['K']['M78'],[
        ('D7',(1,1,1,0,0,0,c),0,'DFA'),('M12',(2,1,0,0,0,c+1),1,'V row odd'),('D1',(1,1,0,0,0,c+1),2,'Old L odd')]),
    }
    for name,(source,items) in bounds.items():
        records=[]
        for move,target,value,contract in items:
            assert dict(moves(source))[move]==target,(name,move,target)
            pr=profile(target)
            if value==0:assert pr['P']
            records.append({'move':move,'target':list(map(str,target)),'value':value,'contract':contract,'profile':pr})
        assert {r['value'] for r in records}=={0,1,2}
        out['lower_bounds'][name]={'source':list(map(str,source)),'bound':'G>=3','witnesses':records}
    counts['legal_reply_or_identification_edges']=len(edges)
    counts['three_witness_bounds']=len(bounds)
    counts['bound_edges']=sum(len(x[1]) for x in bounds.values())
    out['observed_totals']=counts
    args.output.write_text(json.dumps(out,indent=2)+'\n')
    print(json.dumps({'output':str(args.output),'observed_totals':counts},indent=2))
if __name__=='__main__':main()
