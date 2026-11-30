"""Author-only explicit affine one-layer tables, never an SG evaluator."""
from pathlib import Path
from fractions import Fraction
import ast, subprocess

PIN='e223fab2ac62853f5fba48fcc040e4f5ea14294a'
REPO=Path('/workspace/scratch/41e6a1a96562/open-math-research')
D=(1,0)
ACCEPTING={0,1,2,4,10,14,16}
def init(repo=REPO):
    global TRANSITIONS
    b=subprocess.check_output(['git','show',PIN+':research/crim4_family_automaton_check.py'],cwd=repo)
    m=ast.parse(b.decode())
    TRANSITIONS=next(ast.literal_eval(n.value) for n in m.body if isinstance(n,ast.Assign) and any(isinstance(t,ast.Name) and t.id=='TRANSITIONS' for t in n.targets))
def cv(x):return x if isinstance(x,tuple) else (0,x)
def fixed_word(t):return ''.join('E'*b+'N' for a,b in t)
def step(q,w):
    for c in w:q=TRANSITIONS[q][c=='N']
    return q
def fmt(t):
    def one(x):
        a,b=x
        return str(b) if not a else 'd' if not b else 'd'+('+' if b>0 else '')+str(b)
    return '('+','.join(map(one,t))+')'
def profile(t,minimum):
    vi=[i for i,(a,b) in enumerate(t) if a]
    if not vi:
        w=fixed_word(t);q=step(0,w)
        return {'word':w,'final':[q],'P':q in ACCEPTING}
    assert len(vi)==1
    i=vi[0];a,b=t[i];assert a==1 and minimum+b>=0
    u=fixed_word(t[:i]);v='N'+fixed_word(t[i+1:]);q=step(0,u)
    seed=step(q,'E'*(minimum+b));states=[];state=seed
    while state not in states:
        states.append(state);state=step(state,'EE')
    final=[step(x,v) for x in states]
    return {'u':u,'q':q,'minimum_exponent':minimum+b,'states':states,
            'repeat_index':states.index(state),'EE_images':[step(x,'EE') for x in states],
            'v':v,'final':final,'P':all(x in ACCEPTING for x in final)}
def moves(t,minimum):
    out=[]
    for i,(a,b) in enumerate(t):
        if a*minimum+b>0:
            z=list(t);z[i]=(a,b-1)
            while z and z[0]==(0,0):z.pop(0)
            out.append(('D'+str(i+1),tuple(z)))
    for i in range(len(t)-1):
        a,b=t[i];c,e=t[i+1]
        out.append(('M'+str(i+1)+str(i+2),t[:i]+((a+c,b+e),)+t[i+2:]))
    out.append(('drop',t[:-1]));return out
def pair_equations(rows,minimum):
    observations=[]
    for i,x in enumerate(rows):
        for j,y in enumerate(rows[i+1:],i+1):
            result={'i':i,'j':j}
            if len(x)!=len(y):result['reason']='different tuple lengths'
            else:
                candidate=None;impossible=False
                for (a,b),(c,e) in zip(x,y):
                    if a==c:
                        if b!=e:impossible=True;break
                    else:
                        v=Fraction(e-b,a-c)
                        if candidate is not None and candidate!=v:impossible=True;break
                        candidate=v
                if impossible:result['reason']='inconsistent affine coordinate equations'
                else:
                    assert candidate is not None
                    result['only_solution']=str(candidate)
                    assert candidate.denominator!=1 or candidate<minimum or int(candidate)%2!=minimum%2,(i,j,candidate)
                    result['reason']='outside stated parity domain'
            observations.append(result)
    return observations
def table(name,t,minimum):
    t=tuple(map(cv,t));raw=moves(t,minimum);groups={}
    for op,z in raw:groups.setdefault(z,[]).append(op)
    rows=[{'ops':ops,'tuple':fmt(z),'affine':z,'profile':profile(z,minimum)} for z,ops in groups.items()]
    return {'name':name,'source':fmt(t),'affine_source':t,'minimum':minimum,'source_profile':profile(t,minimum),
            'raw_count':len(raw),'distinct_rows':len(rows),'pair_equations':pair_equations(list(groups),minimum),'rows':rows}
def show(obj):
    print(obj['name'],obj['source'],obj['raw_count'],obj['distinct_rows'],obj['source_profile'])
    for row in obj['rows']:print(','.join(row['ops']),row['tuple'],'P' if row['profile']['P'] else 'N',row['profile']['final'])
