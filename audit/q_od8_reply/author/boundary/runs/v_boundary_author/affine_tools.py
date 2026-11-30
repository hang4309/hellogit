"""Pure named one-layer affine/word bookkeeping, with inert old DFA data."""
from pathlib import Path
from fractions import Fraction
import ast, hashlib, subprocess

PIN='e223fab2ac62853f5fba48fcc040e4f5ea14294a'
X=(1,0)
DFA=()
ACCEPTING=set()
SOURCE_BINDINGS={}

def configure(repo):
    global DFA,ACCEPTING
    name='research/crim4_family_automaton_check.py'
    raw=subprocess.check_output(['git','show',PIN+':'+name],cwd=repo)
    SOURCE_BINDINGS[name]=hashlib.sha256(raw).hexdigest()
    parsed=ast.parse(raw.decode())
    for node in parsed.body:
        if isinstance(node,ast.Assign):
            if any(isinstance(t,ast.Name) and t.id=='TRANSITIONS' for t in node.targets):DFA=ast.literal_eval(node.value)
            if any(isinstance(t,ast.Name) and t.id=='ACCEPTING' for t in node.targets):
                assert isinstance(node.value,ast.Call) and isinstance(node.value.func,ast.Name) and node.value.func.id=='frozenset'
                ACCEPTING=set(ast.literal_eval(node.value.args[0]))
    assert len(DFA)==17 and ACCEPTING=={0,1,2,4,10,14,16}

def affine(v):return v if isinstance(v,tuple) else (0,v)
def position(t):return tuple(map(affine,t))
def word(t):return ''.join('E'*b+'N' for a,b in t)
def fmt(t):
    def f(v):
        a,b=v
        if not a:return str(b)
        assert a==1
        return 'x'+('+'+str(b) if b>0 else str(b) if b<0 else '')
    return '('+','.join(map(f,t))+')'
def run(q,w):
    for ch in w:q=DFA[q][int(ch=='N')]
    return q
def profile(t,minimum):
    t=position(t);indices=[i for i,(a,b) in enumerate(t) if a]
    if not indices:
        w=word(t);q=run(0,w);return {'word':w,'states':[q],'P':q in ACCEPTING}
    assert len(indices)==1
    i=indices[0];a,b=t[i];assert a==1 and minimum+b>=0
    u=word(t[:i]);v='N'+word(t[i+1:]);q=run(0,u);r=run(q,'E'*(minimum+b));orbit=[]
    while r not in orbit:orbit.append(r);r=run(r,'EE')
    states=[run(s,v) for s in orbit]
    return {'u':u,'q':q,'exponent_offset':b,'minimum_exponent':minimum+b,'run_states':orbit,'EE_images':[run(s,'EE') for s in orbit],'repeat_index':orbit.index(r),'v':v,'states':states,'P':all(s in ACCEPTING for s in states),'all_N':all(s not in ACCEPTING for s in states)}
def operations(t,minimum):
    t=position(t);out=[]
    for i,(a,b) in enumerate(t):
        assert a*minimum+b>=0
        if a*minimum+b==0:
            assert a==0,'Split domain at a zero endpoint before enumerating legal decrements'
            continue
        s=list(t);s[i]=(a,b-1)
        while s and s[0]==(0,0):s.pop(0)
        out.append(('D'+str(i+1),tuple(s)))
    for i in range(len(t)-1):
        a,b=t[i];c,d=t[i+1];out.append(('M'+str(i+1)+str(i+2),t[:i]+((a+c,b+d),)+t[i+2:]))
    out.append(('drop',t[:-1]));return out
def pair(x,y,minimum):
    if len(x)!=len(y):return {'status':'impossible_length'}
    z=None
    for (a,b),(c,d) in zip(x,y):
        if a==c:
            if b!=d:return {'status':'impossible_constant'}
        else:
            w=Fraction(d-b,a-c)
            if z is not None and z!=w:return {'status':'inconsistent'}
            z=w
    assert z is not None
    legal=z.denominator==1 and z>=minimum and (z-minimum)%2==0
    assert not legal,('extra collision',fmt(x),fmt(y),z)
    return {'status':'outside_domain','solution':str(z)}
def table(name,t,minimum):
    t=position(t);ops=operations(t,minimum);groups={}
    for op,row in ops:groups.setdefault(row,[]).append(op)
    rows=list(groups)
    return {'name':name,'parent':fmt(t),'minimum':minimum,'step':2,'parent_profile':profile(t,minimum),'raw_operations':len(ops),'distinct_rows':len(rows),'pairs':[{'i':i,'j':j,**pair(rows[i],rows[j],minimum)} for i in range(len(rows)) for j in range(i+1,len(rows))],'rows':[{'ops':groups[r],'tuple':fmt(r),'affine':r,'profile':profile(r,minimum)} for r in rows]}

def edge(name,source,operation,target,minimum):
    source=position(source);target=position(target)
    assert dict(operations(source,minimum))[operation]==target,(name,source,operation,target)
    return {'name':name,'source':fmt(source),'operation':operation,'target':fmt(target),'minimum':minimum,'step':2}
