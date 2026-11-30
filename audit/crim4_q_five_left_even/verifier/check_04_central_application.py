"""Restricted application verification: three new witnesses, R2 scope,
one parent D7 substitution, and exact inherited obligation-set subtraction.
Does not construct/recheck the old R2 or old eighteen-child parent table.
"""
from pathlib import Path
from itertools import combinations
import re
import subprocess
import sys
from symbolic_core import Affine, Audit, collision, comp, fmt, literal_reply, verify_hash

ROOT=Path('/workspace/scratch/261f044369bd')
REPO=ROOT/'open-math-research'
HEAD='afe4b9966ab4cc5b2ae1cc478ef231bd405a7205'
AUDIT=Audit()
INPUTS={
 ROOT/'even5_assembly_author/CRIM4_Q_SIX_LEFT_EVEN_CENTRAL_CLOSURE.md':'66d5e15d77e59de15301e439119119ac0eb523fe40c3d271f84b4b8c1e9ce278',
 ROOT/'even5_interface_author/CRIM4_Q_FIVE_LEFT_EVEN_INTERFACE.md':'fc1f2a5282fc91439dd2714c42fc068c653ef1637fd01a61c35007a86333f06c',
 ROOT/'even5_zero_author/CRIM4_Q_FIVE_LEFT_ODD_TERMINAL_ZERO.md':'f141326d85cb4af9cffe3cbee56d89050c46fc8f7248bed1fc393ffee136d7b3',
 ROOT/'even5_zero_author/terminal_support/CRIM4_Q_FIVE_LEFT_ZERO_M45_SUPPORT.md':'eed24c7f2ce4812103af46b92f90937056da87d7edac00edbf09e996f4ff7fdb',
 REPO/'research/CRIM4_COMPOSITION_GAME.md':'4c2eca80442b11a3bc44334c7830ba93dbdb5440015d6912247baeb42dc7cb67',
 REPO/'research/CRIM4_Q_POSITIVE_AUXILIARY_LEMMAS.md':'9e0a8aa504a3b20c3f900f8f4f246e5d5aec85c7ed8afc242ec65d561c19a415',
 REPO/'research/CRIM4_Q_FOUR_LEFT_BASE_D3.md':'d022cb39249eaa4eabd3fe6b9f61cad00b40f9397a0bc2be5121738e9cfcfefd',
 REPO/'research/CRIM4_Q_SIX_LEFT_V2_CENTRAL_REDUCTION_R2.md':'38c0d987aff092898520b51396e249a9350781ab3c3d5d10ca88ee59d6a7babc',
 REPO/'research/CRIM4_Q_SIX_LEFT_TWO_RIGHT_REDUCTION.md':'2912c29f671820f02df65211a4445c10a92996a7e451b64e590ac26c0d0a797f',
}


def parity_domain(label,x,parity,minimum):
    valid=x.k>=0 and x.k%2==0 and x.b%2==parity and x.b>=minimum
    AUDIT.check(valid,label,f'parameter={x}; parity={parity}; threshold={minimum}')
    return valid


def run():
    print('METHOD application-only: exactly three witnesses from new A_c, then one literal parent D7 edge. Old R2 theorem and parent ledger are read/used, not recomputed. No DFA or SG evaluation.',flush=True)
    head=subprocess.run(['git','rev-parse','HEAD'],cwd=REPO,text=True,capture_output=True,check=True).stdout.strip()
    AUDIT.check(head==HEAD,'fixed source checkpoint',head)
    data={p:verify_hash(p,s,AUDIT) for p,s in INPUTS.items()}
    get=lambda name:data[REPO/f'research/{name}.md'].decode()
    old=get('CRIM4_Q_POSITIVE_AUXILIARY_LEMMAS')
    oldcompact=' '.join(old.split())
    AUDIT.check('$X_d(a,b)$ is P when $d\\ge3$ is odd and $a+b$ is odd.' in oldcompact,'exact accepted odd-spike P domain','odd spike >=3, odd outer sum')
    four=get('CRIM4_Q_FOUR_LEFT_BASE_D3')
    AUDIT.check('G(X_d(4,2))=2\\quad(d\\ge3\\text{ odd})' in four,'exact accepted four-left-two-right theorem','G=2 for odd spike >=3')
    r2=get('CRIM4_Q_SIX_LEFT_V2_CENTRAL_REDUCTION_R2')
    compact=''.join(r2.split())
    AUDIT.check('for every even c>=4' in r2 and 'G(X_c(6,2))=1\\quad\\Longleftrightarrow\\quadG(X_c(5,2))\\ne1.' in compact,'exact accepted R2 equivalence and domain','even c>=4; X_c(5,2)!=1 iff X_c(6,2)=1')
    AUDIT.check('No value for (2), or for X_c(5,2), is assumed in the proof of (1).' in ' '.join(r2.split()),'R2 sufficient candidate is not a premise','accepted source explicitly separates equation (2) from proof of equivalence (1)')
    print('REUSED_NEW_THEOREMS: prior runs establish the M45 support, odd Z, and even interface in that dependency order. No prior mathematics is executed here.',flush=True)

    c=Affine(2,4)
    A=comp(1,1,1,1,1,c,1,1)
    witnesses={
      'D6':(comp(1,1,1,1,1,c-1,1,1),0,'fixed odd-spike P'),
      'drop':(comp(1,1,1,1,1,c,1),1,'new run03 even interface'),
      'M56':(comp(1,1,1,1,c+1,1,1),2,'fixed four-left-two-right'),
    }
    for op,(target,value,source) in witnesses.items():
        actual=literal_reply(A,op)
        AUDIT.check(actual==target,f'A_c literal witness {op}',f'{fmt(A)}->{fmt(actual)}; value={value}, source={source}')
    parity_domain('zero witness c-1 in fixed odd domain',c-1,1,3)
    AUDIT.check((5+2)%2==1,'zero witness odd outer count',5+2)
    parity_domain('one witness c in new even domain',c,0,4)
    parity_domain('two witness c+1 in fixed odd domain',c+1,1,3)
    for (op,x),(oq,y) in combinations(witnesses.items(),2):
        result,root=collision(x[0],y[0])
        AUDIT.check(result.startswith('none:'),f'three-witness affine distinctness {op}/{oq}',f'{result}; root={root}')
    AUDIT.check(witnesses['drop'][0][4]==Affine(0,1) and witnesses['M56'][0][4]==c+1,'frozen fifth-coordinate distinction',f'drop[5]={witnesses["drop"][0][4]}, merge[5]={witnesses["M56"][0][4]}')
    AUDIT.check({v for child,v,source in witnesses.values()}=={0,1,2},'mex lower bound uses exactly 0/1/2 witnesses',sorted(v for child,v,source in witnesses.values()))
    print('DEDUCTION G(X_c(5,2))>=3: 0,1,2 occur among actual option values; other options need not be enumerated. This is not an equality claim.',flush=True)
    parity_domain('R2 application domain for same c',c,0,4)
    AUDIT.check(1<3,'R2 residual condition follows from lower bound','G>=3 implies G!=1')
    print('DEDUCTION accepted R2 yields G(X_c(6,2))=1 for even c>=4. No old R2 helper/table was constructed or evaluated.',flush=True)

    d=Affine(2,5)
    parent=comp(1,1,1,1,1,1,d,1,1)
    child=literal_reply(parent,'D7')
    wanted=comp(1,1,1,1,1,1,d-1,1,1)
    AUDIT.check(child==wanted,'only new odd-parent edge: literal D7',f'{fmt(parent)}->{fmt(child)}')
    AUDIT.check(d-1==c,'parent D7 parameter substitution',f'd={d}, d-1={d-1}, c={c}')
    parity_domain('odd parent domain for D7 closure',d,1,5)
    parity_domain('D7 target in new central theorem',d-1,0,4)
    AUDIT.check(d.b==5 and (d-1).b==4,'selected endpoint substitution d=5 -> c=4','algebraic domain endpoints; no numerical game computation')
    AUDIT.check(3-1==2 and 2<4,'d=3 stays outside new central/R2 application','c=2<4; D7 remains unclosed there')

    ledger=get('CRIM4_Q_SIX_LEFT_TWO_RIGHT_REDUCTION')
    section=ledger.split('## 2. Complete parent option table',1)[1].split('All nine coordinates are positive.',1)[0]
    inherited={}
    for line in section.splitlines():
        if not line.startswith('|'):
            continue
        columns=[x.strip() for x in line.split('|')[1:-1]]
        if len(columns)!=3:
            continue
        label=columns[0]
        match=re.match(r'^(D\d+|M\d+)',label)
        if match:
            normalized=match.group(1)
        elif label=='Delete final 1':
            normalized='drop'
        else:
            continue
        inherited[normalized]=(columns[1],columns[2])
    AUDIT.check(len(inherited)==18,'read inherited ledger label count, without recomputation',list(inherited))
    old_open={label for label,(child_text,reason) in inherited.items() if reason=='Not closed by these fixed-input replies'}
    old_closed=set(inherited)-old_open
    expected_old_open={'D3','D4','D5','D6','D7','D8','M12','M23','M34','M45'}
    expected_old_closed={'D1','D2','D9','M56','M67','M78','M89','drop'}
    AUDIT.check(old_open==expected_old_open,'exact inherited ten unresolved labels',sorted(old_open))
    AUDIT.check(old_closed==expected_old_closed,'exact inherited eight closed labels',sorted(old_closed))
    AUDIT.check(inherited['D7'][0]=='(1,1,1,1,1,1,d-1,1,1)=X_(d-1)(6,2)','accepted D7 ledger substitution agrees with new edge',inherited['D7'][0])
    new_closed=old_closed|{'D7'}
    new_open=old_open-{'D7'}
    expected_new_closed={'D1','D2','D7','D9','M56','M67','M78','M89','drop'}
    expected_new_open={'D3','D4','D5','D6','D8','M12','M23','M34','M45'}
    AUDIT.check(new_closed==expected_new_closed and len(new_closed)==9,'new nine closed labels for odd d>=5',sorted(new_closed))
    AUDIT.check(new_open==expected_new_open and len(new_open)==9,'precise nine remaining original exclusions',sorted(new_open))
    AUDIT.check(not(new_closed & new_open) and new_closed|new_open==set(inherited),'updated ledger remains an exact partition',f'closed={len(new_closed)}, open={len(new_open)}, all={len(inherited)}')
    AUDIT.check('M12' in new_open,'first-merge residual remains open','refuting I_d=1 does not settle M12')
    print('SCOPE_ACCEPT: X_c(5,2)>=3 and X_c(6,2)=1 for even c>=4; odd-parent D7=1 for odd d>=5; nine listed exclusions remain. At d=3 retain old eight closed/ten open status.',flush=True)
    print('NONCONCLUSIONS: no exact X_c(5,2), X5(6,2), general Q, exact Q=3, or staircase value follows.',flush=True)
    return AUDIT.finish()


if __name__=='__main__':
    sys.exit(run())
