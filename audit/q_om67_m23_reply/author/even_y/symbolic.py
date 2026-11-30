"""Author-only named one-layer affine/DFA bookkeeping. No SG evaluation."""
from pathlib import Path
import ast
import json
import subprocess
from fractions import Fraction

REPO=Path('/workspace/scratch/41e6a1a96562/open-math-research')
FIXED='40ef6b9aef3663d4e1efbb1dd70541d7291ef0de'
TRANSITIONS=()
ACCEPTING={0,1,2,4,10,14,16}
def configure(repo):
    global TRANSITIONS
    source=subprocess.check_output(['git','show',FIXED+':research/crim4_family_automaton_check.py'],cwd=repo)
    module=ast.parse(source.decode())
    TRANSITIONS=next(ast.literal_eval(n.value) for n in module.body if isinstance(n,ast.Assign) and any(isinstance(t,ast.Name) and t.id=='TRANSITIONS' for t in n.targets))
    assert len(TRANSITIONS)==17
C=(1,0)
def A(x): return x if isinstance(x,tuple) else (0,x)
def fmt(t):
    def f(x):
        a,b=x
        return str(b) if a==0 else ('c' if b==0 else 'c'+('+' if b>0 else '')+str(b))
    return '('+','.join(f(x) for x in t)+')'
def run(q,w):
    for ch in w:q=TRANSITIONS[q][ch=='N']
    return q
def profile(t,minimum=4):
    variable=[i for i,(a,b) in enumerate(t) if a]
    if not variable:
        word=''.join('E'*b+'N' for a,b in t)
        q=run(0,word)
        return {'word':word,'state':q,'P':q in ACCEPTING}
    assert len(variable)==1
    i=variable[0];a,b=t[i];assert a==1 and minimum+b>=0
    u=''.join('E'*v+'N' for a,v in t[:i]);v='N'+''.join('E'*x+'N' for a,x in t[i+1:])
    q=run(0,u);r=run(q,'E'*(minimum+b));r2=run(r,'EE');s=run(r,v)
    out={'u':u,'q':q,'minimum_exponent':minimum+b,'r':r,'EE_r':r2,'v':v,'state':s,'P':s in ACCEPTING}
    if r2!=r:
        r3=run(r2,'EE');assert r3==r2,('needs explicit longer DFA orbit',fmt(t),r,r2,r3)
        out['tail_after_one_pair']={'r':r2,'EE_r':r3,'state':run(r2,v),'P':run(r2,v) in ACCEPTING}
    return out
def children(t,minimum=4):
    t=tuple(map(A,t));out=[]
    for i,(a,b) in enumerate(t):
        if a*minimum+b>0:
            s=list(t);s[i]=(a,b-1)
            while s and s[0]==(0,0):s.pop(0)
            out.append((f'D{i+1}',tuple(s)))
    for i in range(len(t)-1):
        x,y=t[i:i+2];out.append((f'M{i+1}{i+2}',t[:i]+((x[0]+y[0],x[1]+y[1]),)+t[i+2:]))
    out.append(('drop',t[:-1]));return out
def collisions(rows,minimum=4):
    out=[]
    for i,x in enumerate(rows):
        for j,y in enumerate(rows[i+1:],i+1):
            if len(x)!=len(y):continue
            value=None;impossible=False
            for (a,b),(z,w) in zip(x,y):
                if a==z:
                    if b!=w:impossible=True;break
                else:
                    v=Fraction(w-b,a-z)
                    if value is not None and value!=v:impossible=True;break
                    value=v
            if not impossible:
                assert value is not None
                if value.denominator==1 and value>=minimum and int(value)%2==minimum%2:out.append({'rows':[i,j],'parameter':int(value)})
    return out
def table(name,t,minimum=4):
    t=tuple(map(A,t));cs=children(t,minimum);groups={}
    for op,row in cs:groups.setdefault(row,[]).append(op)
    rows=[{'operations':ops,'tuple':fmt(row),'affine':row,'dfa':profile(row,minimum)} for row,ops in groups.items()]
    return {'name':name,'parameter_minimum':minimum,'parent':fmt(t),'parent_dfa':profile(t,minimum),'raw_operations':len(cs),'distinct_rows':len(rows),'domain_collisions':collisions(list(groups),minimum),'rows':rows}

if __name__=='__main__':
    configure(REPO)
    named={
        'V':(1,1,1,0,0,C,1,1),
        'V_D1':(1,1,0,0,C,1,1),
        'V_D2':(1,0,1,0,0,C,1,1),
        'V_D3':(1,1,0,0,0,C,1,1),
    }
    data=[table(name,t) for name,t in named.items()]
    Path(__file__).with_name('first_tables.json').write_text(json.dumps(data,indent=2)+'\n')
    for item in data:
        print(item['name'],item['parent'],'state',item['parent_dfa']['state'],'ops',item['raw_operations'],'rows',item['distinct_rows'],'collisions',item['domain_collisions'])
        for r in item['rows']:print(','.join(r['operations']),r['tuple'],'P' if r['dfa']['P'] else 'N',r['dfa']['state'],r['dfa'].get('tail_after_one_pair',''))
