#!/usr/bin/env python3
"""Independent symbolic block audit of the D/C auxiliary chain and strip.

No SG calculation, recursive game tree, parameter sampling, or old test
execution. Values of old results are contracts separately read by the
reviewer. Blocks carry arbitrary nonnegative affine counts.
"""
from dataclasses import dataclass
from hashlib import sha256
import json
from pathlib import Path
import subprocess
import sympy as s

ROOT=Path('/workspace/scratch/261f044369bd')
REPO=ROOT/'open-math-research'
DRAFT=ROOT/'q_v4_dc_strip_draft.md'
EXPECTED='182a26140078df35ba7648e0c8328ac866fd55532a2ba1ae1cfa61c715c54753'
ZFINAL=ROOT/'q_v4_suffix_final.md'
ZSHA='123ec6148083ada4af4b1b15d160027b31175b3b7eeca7fcdd7c4456d9e55a96'
h,p,q,a,b,t,k,r=s.symbols('h p q a b t k r',integer=True,nonnegative=True)
variables=(h,p,q,a,b,t,k,r)
c=2*h+4
d=2*h+5
obs=[]
def digest(path): return sha256(path.read_bytes()).hexdigest()
def eq(x,y): return s.expand(s.sympify(x)-s.sympify(y))==0
def nonnegative(x):
    poly=s.Poly(s.expand(x),*variables)
    return poly.total_degree()<=1 and all(v>=0 for v in poly.coeffs())
def verify(name,condition,value):
    assert bool(condition),(name,value)
    obs.append({'check':name,'observed':value})

@dataclass(frozen=True)
class Atom:
    value:object
    label:str=''
@dataclass(frozen=True)
class Ones:
    count:object
def A(value,label=''): return Atom(s.expand(value),label)
def U(count):
    assert nonnegative(count),count
    return Ones(s.expand(count))
def norm(z):
    out=[]
    for x in z:
        if isinstance(x,Atom) and eq(x.value,1): x=U(1)
        if isinstance(x,Ones):
            if eq(x.count,0): continue
            if out and isinstance(out[-1],Ones): out[-1]=U(out[-1].count+x.count)
            else: out.append(x)
        else: out.append(A(x.value))
    return tuple(out)
def show(z): return '['+', '.join('1^('+str(x.count)+')' if isinstance(x,Ones) else str(x.value) for x in norm(z))+']'
def index(z,label):
    hits=[i for i,x in enumerate(z) if isinstance(x,Atom) and x.label==label]
    assert len(hits)==1,(label,z)
    return hits[0]
def dec(z,label,new='edit'):
    z=list(z); i=index(z,label)
    assert nonnegative(z[i].value-1)
    z[i]=A(z[i].value-1,new)
    assert isinstance(z[0],Atom) and nonnegative(z[0].value-1)
    return z
def merge(z,left,right,new='edit'):
    z=list(z); i=index(z,left); j=index(z,right)
    assert j==i+1,(left,right,z)
    z[i:j+1]=[A(z[i].value+z[j].value,new)]
    return z
def drop(z,label):
    assert index(z,label)==len(z)-1
    return list(z[:-1])
def length(z): return s.expand(sum(2*x.count if isinstance(x,Ones) else x.value+1 for x in z))
def F(c_,m,q_): return [A(c_),U(q_)]+[A(0)]*m+[A(1)]
def M(c_,q_): return [A(c_),U(q_),A(0),A(3)]
def E(c_,p_): return [A(c_),U(p_),A(2),A(1)]
def J(d_,p_,t_): return [A(d_),U(p_),A(2),U(t_),A(0),A(1)]
def Z(d_,p_,q_): return [A(d_),U(p_),A(0),U(q_),A(0),A(1)]
def X(d_,n_): return [A(d_),U(n_)]
def case(name,source,expected_source,first,reply,target,descent=None):
    verify(name+' source identity',norm(source)==norm(expected_source),show(source))
    child=first(source); out=reply(child)
    verify(name+' legal single reply identity',norm(out)==norm(target),
           {'child':show(child),'reply':show(out),'target':show(target)})
    if descent:
        old,new=descent
        verify(name+' strict parameter descent',eq(old-new,1),
               {'source':str(s.expand(old)),'target':str(s.expand(new)),'difference':str(s.expand(old-new))})
def step(name,source,op,target):
    actual=op(source)
    verify(name,norm(actual)==norm(target),{'source':show(source),'actual':show(actual),'target':show(target)})

verify('draft hash before content use',digest(DRAFT)==EXPECTED,digest(DRAFT))
verify('independent approved Z input',digest(ZFINAL)==ZSHA,digest(ZFINAL))
actual_head=subprocess.check_output(['git','-C',str(REPO),'rev-parse','HEAD'],text=True).strip()
verify('fixed repository HEAD',actual_head=='ab45922aec042178ac06f29c9feb0e1c6838ca04',actual_head)

# Prefix survival and contraction, independently on an arbitrary canonical U.
pw={'':'','S':'ENEN','D':'EENN','C':'ENENNN'}
rank={'':0,'S':0,'D':1,'C':2}
targets={'D':{('E',0):('',0),('N',0):('',2)},
         'C':{('E',0):('',0),('N',0):('D',0),('N',1):('S',0)}}
prefix_checks=[]
def trim(w):
    while w and w[0][0]=='N':w=w[1:]
    return w
for P in ('D','C'):
    letters=[(ch,ch+str(sum(v==ch for v in pw[P][:i+1]))) for i,ch in enumerate(pw[P])]
    for ch in ('E','N'):
        tags=[label for letter,label in letters if letter==ch]
        for i,tag in enumerate(tags):
            partner=tags[i^1]
            child=trim([x for x in letters+[('U','U')] if x[1]!=tag])
            verify(P+' '+tag+' partner survival',partner in [x[1] for x in child],
                   {'partner':partner,'child':''.join(x[0] for x in child),'suffix':'arbitrary E...N'})
            result=trim([x for x in child if x[1]!=partner])
            T,spill=targets[P][(ch,i//2)]
            actual=''.join(x[0] for x in result)
            verify(P+' '+tag+' contraction',actual==pw[T]+'E'*spill+'U' and rank[T]<rank[P],
                   {'actual':actual,'target_prefix':T or 'empty','spill':spill,'rank_decreases':True})
            prefix_checks.append((P,tag,partner,T,spill))
verify('all ordered first-prefix deletions covered',len(prefix_checks)==10,len(prefix_checks))
for label,expr,bound in [('even c',c,4),('odd d',d,5),('odd c-1 short input',c-1,3),
                         ('even d-1 E input',d-1,4),('even d+1 F input',d+1,4)]:
    verify('domain '+label,nonnegative(expr-bound),{'parameter':str(expr),'minimum':bound})

# B is lifted from the fixed complete bare-child P classification.
B=[A(c),U(q),A(0),A(2,'last')]
step('B final decrement reaches old F',B,lambda z:dec(z,'last'),F(c,1,q))
step('B final deletion is zero witness',B,lambda z:drop(z,'last'),[A(c),U(q),A(0)])
verify('B all imported P children remain EE-initial',nonnegative(c-1-2),
       {'least_initial_increment':str(c-1),'bare_classification':'Old Lemma 6.1','P_lift':'OAE only'})
step('even-X b=1 even-row reply',[A(c),A(1,'last')],lambda z:drop(z,'last'),[A(c)])
step('even-X b>=2 F reply',[A(c),U(q),A(1,'fix'),A(1)],
     lambda z:dec(z,'fix'),F(c,1,q))
step('M3 p=0 even-row reply',[A(c),A(3,'last')],lambda z:drop(z,'last'),[A(c)])
step('M3 p>0 M reply',[A(c),U(q),A(1,'fix'),A(3)],lambda z:dec(z,'fix'),M(c,q))
Mw=[A(c),U(q),A(0),A(3,'last')]
step('M final decrement B witness',Mw,lambda z:dec(z,'last'),[A(c),U(q),A(0),A(2)])
step('M final deletion P witness',Mw,lambda z:drop(z,'last'),[A(c),U(q),A(0)])
Ew=[A(c),U(p),A(2),A(1,'last')]
step('E final decrement W witness',Ew,lambda z:dec(z,'last'),[A(c),U(p),A(2),A(0)])
step('E final deletion P witness',Ew,lambda z:drop(z,'last'),[A(c),U(p),A(2)])

# Standard one-run repairs used in M and E, including the last 1.
for family,tail in [('M',[A(0),A(3)]),('E',[A(2),A(1)])]:
    constructor=M if family=='M' else E
    src=[A(c,'x'),A(1,'y'),U(q)]+tail
    case(family+' central decrement',src,constructor(c,q+1),
         lambda z:dec(z,'x','v'),lambda z:merge(z,'v','y'),constructor(c,q),(q+1,q))
    case(family+' central merge',src,constructor(c,q+1),
         lambda z:merge(z,'x','y','v'),lambda z:dec(z,'v'),constructor(c,q),(q+1,q))
    src=[A(c),U(a),A(1,'x'),A(1,'y'),U(b)]+tail
    case(family+' arbitrary nonfinal run decrement',src,constructor(c,a+b+2),
         lambda z:dec(z,'x','v'),lambda z:merge(z,'v','y'),constructor(c,a+b+1),(a+b+2,a+b+1))
    case(family+' arbitrary within-run merge',src,constructor(c,a+b+2),
         lambda z:merge(z,'x','y','v'),lambda z:dec(z,'v'),constructor(c,a+b+1),(a+b+2,a+b+1))
    src=[A(c),U(a),A(1,'x'),A(tail[0].value,'y')]+tail[1:]
    case(family+' last run-1 decrement',src,constructor(c,a+1),
         lambda z:dec(z,'x','v'),lambda z:merge(z,'v','y'),constructor(c,a),(a+1,a))

case('M old-zero left edge',[A(c),U(q),A(1,'x'),A(0,'y'),A(3)],M(c,q+1),
     lambda z:merge(z,'x','y','fix'),lambda z:dec(z,'fix'),M(c,q),(q+1,q))
case('M old-zero right edge',[A(c),U(q),A(1,'fix'),A(0,'x'),A(3,'y')],M(c,q+1),
     lambda z:merge(z,'x','y'),lambda z:dec(z,'fix'),M(c,q),(q+1,q))
case('E last run-1 / distinguished-2 merge',[A(c),U(p),A(1,'x'),A(2,'y'),A(1)],E(c,p+1),
     lambda z:merge(z,'x','y','v'),lambda z:dec(z,'v'),E(c,p),(p+1,p))
step('E distinguished-2 decrement has even-X target',[A(c),U(p),A(2,'x'),A(1)],
     lambda z:dec(z,'x'),X(c,p+2))
step('E distinguished-2/final-1 merge has M consequence target',[A(c),U(p),A(2,'x'),A(1,'y')],
     lambda z:merge(z,'x','y'),[A(c),U(p),A(3)])

# Complete symbolic zero-run bases; no numeric central parameter is instantiated.
def tuple_dec(z,i):
    z=list(z); assert nonnegative(z[i]-1);z[i]-=1;return tuple(z)
def tuple_merge(z,i):return z[:i]+(s.expand(z[i]+z[i+1]),)+z[i+2:]
def tuple_children(z):
    return ([('D'+str(i),tuple_dec(z,i)) for i,x in enumerate(z) if not eq(x,0)]
            +[('M'+str(i),tuple_merge(z,i)) for i in range(len(z)-1)]+[('last',z[:-1])])
for name,parent,expected in [
 ('M q=0',(c,0,3),[('D0',(c-1,0,3)),('D2',(c,0,2)),('M0',(c,3)),('M1',(c,3)),('last',(c,0))]),
 ('E p=0',(c,2,1),[('D0',(c-1,2,1)),('D1',(c,1,1)),('D2',(c,2,0)),
                      ('M0',(c+2,1)),('M1',(c,3)),('last',(c,2))]),
 ('J p=s=0',(d,2,0,1),[('D0',(d-1,2,0,1)),('D1',(d,1,0,1)),('D3',(d,2,0,0)),
                           ('M0',(d+2,0,1)),('M1',(d,2,1)),('M2',(d,2,1)),('last',(d,2,0))]),
 ('T t=1',(d,1,2),[('D0',(d-1,1,2)),('D1',(d,0,2)),('D2',(d,1,1)),
                       ('M0',(d+1,2)),('M1',(d,3)),('last',(d,1))]),
 ('T t=2',(d,1,1,2),[('D0',(d-1,1,1,2)),('D1',(d,0,1,2)),('D2',(d,1,0,2)),
                        ('D3',(d,1,1,1)),('M0',(d+1,1,2)),('M1',(d,2,2)),
                        ('M2',(d,1,3)),('last',(d,1,1))]),
]:
    actual=tuple_children(parent)
    verify(name+' complete affine immediate move table',actual==expected,
           {'parent':str(parent),'operations':[{'move':m,'child':str(z)} for m,z in actual]})
verify('M q=0 central child old odd-rectangle reply',(c-1,0,3)[:-1]==(c-1,0),
       {'target':str((c-1,0)),'domain':'odd c-1>=3; includes c=4'})
verify('M q=0 old-zero child even-row reply',(c,3)[:-1]==(c,),
       {'target':str((c,)),'domain':'positive even c; here >=4'})
verify('E p=0 central child old terminal-two reply',(c-1,2,1)[:-1]==(c-1,2),
       {'target':str((c-1,2)),'domain':'odd c-1>=3; includes c=4',
        'D_source':'Support Section 4','C_source':'First Section 5 item 1'})

# NN suffix: exact W identities plus fixed DFA seed and loops for its exceptional child.
W=[A(c),U(p),A(2,'x'),A(0,'last')]
verify('W odd affine boundary length',eq(length(W),2*(h+p+4)+1),str(length(W)))
verify('W protected initial run, even after one deletion',nonnegative(c-1-2),
       {'initial':str(c),'initial_after_E_deletion':str(c-1),'terminal_N_run':'exactly NN'})
step('W final-N deletion',W,lambda z:drop(z,'last'),[A(c),U(p),A(2)])
step('W penultimate-N deletion',W,lambda z:merge(z,'x','last'),[A(c),U(p),A(2)])
DELTA=((1,0),(2,3),(4,5),(6,7),(2,8),(8,2),(9,10),(8,3),(5,5),
       (11,12),(1,13),(9,14),(15,9),(15,10),(16,12),(12,12),(14,9))
def run(state,word):
    for ch in word:state=DELTA[state][0 if ch=='E' else 1]
    return state
for name,st,word,target in [('even-c seed E^4',0,'EEEE',2),('initial even-run EE loop',2,'EE',2),
                            ('initial N',2,'N',5),('arbitrary p EN loop',5,'EN',5),
                            ('terminal EEN',5,'EEN',2)]:
    actual=run(st,word)
    verify('W exceptional P DFA '+name,actual==target,{'start':st,'word':word,'end':actual})
verify('W exceptional child reaches accepting state',2 in {0,1,2,4,10,14,16},
       {'whole_word':'E^(4+2h) N (EN)^p EEN','state':2,
        'unbounded_proof':'fixed seed, EE loop, EN loop; no parameter instances'})

# Complete J repair families with both variable runs and each absent-run boundary.
src=[A(d,'x'),A(1,'y'),U(p),A(2),U(t),A(0),A(1)]
case('J central decrement p>0',src,J(d,p+1,t),lambda z:dec(z,'x','v'),
     lambda z:merge(z,'v','y'),J(d,p,t),(p+t+1,p+t))
case('J central merge p>0',src,J(d,p+1,t),lambda z:merge(z,'x','y','v'),
     lambda z:dec(z,'v'),J(d,p,t),(p+t+1,p+t))
src=[A(d,'x'),A(2,'y'),U(t),A(0),A(1)]
case('J central decrement p=0',src,J(d,0,t),lambda z:dec(z,'x','v'),
     lambda z:merge(z,'v','y'),F(d+1,1,t))
case('J central merge p=0',src,J(d,0,t),lambda z:merge(z,'x','y','v'),
     lambda z:dec(z,'v'),F(d+1,1,t))
src=[A(d),U(p),A(2,'v'),A(0),A(1)]
case('J distinguished-2 decrement s=0',src,J(d,p,0),lambda z:dec(z,'v','fix'),
     lambda z:dec(z,'fix'),F(d,2,p))
src=[A(d),U(p),A(2,'v'),U(t),A(1,'fix'),A(0),A(1)]
case('J distinguished-2 decrement s>0',src,J(d,p,t+1),lambda z:dec(z,'v'),
     lambda z:dec(z,'fix'),F(d,2,p+t+1))
for which in ('p','s'):
    if which=='p':
        src=[A(d),U(a),A(1,'x'),A(1,'y'),U(b),A(2),U(t),A(0),A(1)]
        original=J(d,a+b+2,t);target=J(d,a+b+1,t);oldL=a+b+t+2
        last=[A(d),U(a),A(1,'x'),A(2,'y'),U(t),A(0),A(1)]
        lastoriginal=J(d,a+1,t);lasttarget=J(d,a,t);lastL=a+t+1
    else:
        src=[A(d),U(p),A(2),U(a),A(1,'x'),A(1,'y'),U(b),A(0),A(1)]
        original=J(d,p,a+b+2);target=J(d,p,a+b+1);oldL=p+a+b+2
        last=[A(d),U(p),A(2),U(a),A(1,'x'),A(0,'y'),A(1)]
        lastoriginal=J(d,p,a+1);lasttarget=J(d,p,a);lastL=p+a+1
    case('J arbitrary '+which+' run decrement with 1 successor',src,original,
         lambda z:dec(z,'x','v'),lambda z:merge(z,'v','y'),target,(oldL,oldL-1))
    case('J arbitrary '+which+' within-run merge',src,original,
         lambda z:merge(z,'x','y','v'),lambda z:dec(z,'v'),target,(oldL,oldL-1))
    case('J last '+which+' run decrement',last,lastoriginal,
         lambda z:dec(z,'x','v'),lambda z:merge(z,'v','y'),lasttarget,(lastL,lastL-1))
src=[A(d),U(p),A(1,'x'),A(2,'y'),U(t),A(0),A(1)]
case('J left 1/distinguished-2 merge',src,J(d,p+1,t),lambda z:merge(z,'x','y','v'),
     lambda z:dec(z,'v'),J(d,p,t),(p+t+1,p+t))
src=[A(d),U(p),A(2,'x'),A(1,'y'),U(t),A(0),A(1)]
case('J distinguished-2/right 1 merge',src,J(d,p,t+1),lambda z:merge(z,'x','y','v'),
     lambda z:dec(z,'v'),J(d,p,t),(p+t+1,p+t))
src=[A(d),U(p),A(2),U(t),A(1,'x'),A(0,'y'),A(1)]
case('J old-zero left edge s>0',src,J(d,p,t+1),lambda z:merge(z,'x','y','fix'),
     lambda z:dec(z,'fix'),J(d,p,t),(p+t+1,p+t))
src=[A(d),U(p),A(2),U(t),A(1,'fix'),A(0,'x'),A(1,'y')]
case('J old-zero right edge s>0',src,J(d,p,t+1),lambda z:merge(z,'x','y'),
     lambda z:dec(z,'fix'),J(d,p,t),(p+t+1,p+t))
src=[A(d,'center'),U(p),A(2,'x'),A(0,'y'),A(1)]
case('J old-zero left edge s=0',src,J(d,p,0),lambda z:merge(z,'x','y'),
     lambda z:dec(z,'center'),E(d-1,p))
src=[A(d,'center'),U(p),A(2),A(0,'x'),A(1,'y')]
case('J old-zero right edge s=0',src,J(d,p,0),lambda z:merge(z,'x','y'),
     lambda z:dec(z,'center'),E(d-1,p))
Jw=[A(d),U(p),A(2),U(t),A(0),A(1,'last')]
verify('J zero witness affine even length',eq(length(drop(Jw,'last')),2*(h+p+t+5)),str(length(drop(Jw,'last'))))
verify('J one witness affine odd length',eq(length(dec(Jw,'last')),2*(h+p+t+5)+1),str(length(dec(Jw,'last'))))

# No desired X equality is imported into T. Only the two independent witnesses.
X2=[A(d),A(1,'x'),A(1,'last')]
step('X(d,2) independent zero option',X2,lambda z:drop(z,'last'),[A(d),A(1)])
step('X(d,2) independent one option',X2,lambda z:dec(z,'last'),[A(d),A(1),A(0)])
step('X(d,2) old terminal-two option forbids assuming equality 2',X2,
     lambda z:merge(z,'x','last'),[A(d),A(2)])
step('T2 exceptional (d,1,3) has T1 option',[A(d),A(1),A(3,'last')],
     lambda z:dec(z,'last'),[A(d),A(1),A(2)])
verify('T imported P children all EE-initial',nonnegative(d-1-2),
       {'least_initial_increment':str(d-1),'source':'Old Lemma 7','new_value_use':'only P preservation'})

# Complete X strip response grammar; identities are valid for all exposed p,r.
n=2*k+4
step('X central decrement even-spike exclusion',[A(d,'v'),U(n)],lambda z:dec(z,'v'),X(d-1,n))
step('X central merge even-spike exclusion',[A(d,'x'),A(1,'y'),U(n-1)],
     lambda z:merge(z,'x','y'),X(d+1,n-1))
src=[A(d,'center'),U(p),A(1,'v'),A(1)]
case('X internal right decrement with r=1',src,X(d,p+2),lambda z:dec(z,'v'),
     lambda z:dec(z,'center'),F(d-1,1,p))
src=[A(d),U(p),A(1,'v'),U(r),A(1,'fix'),A(1)]
case('X internal right decrement with r>=2',src,X(d,p+r+3),lambda z:dec(z,'v'),
     lambda z:dec(z,'fix'),Z(d,p,r))
src=[A(d,'center'),U(p),A(1,'x'),A(1,'y'),A(1)]
case('X right merge with r=1',src,X(d,p+3),lambda z:merge(z,'x','y'),
     lambda z:dec(z,'center'),E(d-1,p))
src=[A(d),U(p),A(1,'x'),A(1,'y'),U(r),A(1,'fix'),A(1)]
case('X right merge with r>=2',src,X(d,p+r+4),lambda z:merge(z,'x','y'),
     lambda z:dec(z,'fix'),J(d,p,r))
step('X n=4 terminal merge reaches independent T2',[A(d),A(1),A(1),A(1,'x'),A(1,'y')],
     lambda z:merge(z,'x','y'),[A(d),A(1),A(1),A(2)])
src=[A(d),U(2*k+4),A(1,'x'),A(1,'y')]
case('X n>=6 terminal merge has earlier strip reply',src,X(d,2*k+6),
     lambda z:merge(z,'x','y','last'),lambda z:drop(z,'last'),X(d,2*k+4))
verify('X n>=6 terminal reply is in prior even-n>=4 domain',nonnegative((2*k+4)-4),
       {'source_n':str(2*k+6),'reply_n':str(2*k+4),'strict_decrease':2})
Xw=[A(d),U(n-1),A(1,'last')]
step('X final deletion P witness',Xw,lambda z:drop(z,'last'),X(d,n-1))
step('X final decrement uses exact Y suffix',Xw,lambda z:dec(z,'last'),[A(d),U(n-1),A(0)])
verify('X Y suffix has positive odd one-count',eq(n-1,2*k+3),
       {'count':str(n-1),'minimum':3,'Old_Theorem_3_domain':'positive odd n'})

# Dependency ordering: perform the complete D chain before any C chain.
sequence=['evenX','B','M','M3','W','E','J','X2lower','T1','T2','X']
deps={'evenX':[],'B':[],'M':['B'],'M3':['M'],'W':[],
      'E':['W','evenX','M3'],'J':['E'],'X2lower':[],
      'T1':['X2lower'],'T2':['T1','X2lower'],'X':['evenX','E','J','T2']}
order=[P+':'+family for P in ('D','C') for family in sequence]
edges=[]
for P in ('D','C'):
    for family in sequence:
        for prerequisite in deps[family]:edges.append((P+':'+prerequisite,P+':'+family))
        if P=='C' and family in {'B','M','W','E','J','T1','T2','X'}:
            edges.append(('D:'+family,'C:'+family))
verify('entire D-before-C dependency graph is acyclic',
       all(order.index(x)<order.index(y) for x,y in edges),
       {'topological_order':order,'edges':edges,
        'old_or_separate_inputs':['row','odd rectangle','odd terminal-two','F','Z','bare/S families','OAE P','Old Y'],
        'allowed_self_inductions':['M: q-1','E: p-1','J: p+s-1','X: n-2 after n=4 T2 base']})

source_paths=['research/CRIM4_Q_POSITIVE_AUXILIARY_LEMMAS.md',
 'research/CRIM4_Q_TWO_LEFT_ONES_LEMMAS.md','research/CRIM4_Q_FOUR_LEFT_ONES_REDUCTION.md',
 'research/CRIM4_Q_TERMINAL_TWO_SUPPORT.md','research/CRIM4_Q_FIRST_LEFT_MERGE.md',
 'research/crim4_q_child_automaton_check.py']
result={'head':actual_head,'draft_sha256':digest(DRAFT),'Z_input_sha256':digest(ZFINAL),
        'source_hashes':{x:digest(REPO/x) for x in source_paths},
        'kind':'symbolic affine-run identities, fixed-DFA seed/loop checks, prefix survival and dependency audit',
        'parameter_convention':'h,p,q,a,b,t,k,r are arbitrary nonnegative integers; c=2h+4,d=2h+5',
        'not_used':['SG computation','recursive game tree','numeric parameter sweep','old test execution'],
        'source_code_read_only_note':'DFA constants read from the fixed source; its bounded-loop main was not executed',
        'completeness':{
          'M':'positive c/run/3; central and run merges; both old-zero edges; q=0 separately',
          'E':'positive c/run/2/final1; central and run merges; run/2; 2/final1; p=0 separately',
          'J':'positive d/both runs/2/final1; central/run/2 interfaces; both zero edges; p=s=0 separately',
          'T':'complete fixed t=1 and t=2 immediate move lists symbolic in d',
          'X':'central decrement/merge; all tail decrements via r=0,1,>=2; tail merges via r=0,1,>=2; final deletion',
          'prefixes':'10 possible first letters, each with surviving paired reply on opaque E...N suffix'},
        'observation_count':len(obs),'observations':obs}
out=ROOT/'scratchreview'/'v4_dc_strip_evidence.json'
out.write_text(json.dumps(result,ensure_ascii=False,indent=2)+'\n')
print(json.dumps({'status':'all asserted D/C symbolic identities verified',
                  'observations':len(obs),'prefix_first_deletions':len(prefix_checks),
                  'evidence':str(out),'evidence_sha256':digest(out)},ensure_ascii=False))
