"""Independent frozen-scope check of the M45 support manuscript."""
from pathlib import Path
import subprocess
import sys
from symbolic_core import (Affine, Audit, LiteralDFA, check_table, comp, fmt,
                           literal_reply, mex_one, protected_even, verify_hash)

ROOT = Path('/workspace/scratch/261f044369bd')
REPO = ROOT / 'open-math-research'
AUDIT = Audit()
EXPECTED_HEAD = 'afe4b9966ab4cc5b2ae1cc478ef231bd405a7205'
SOURCES = {
    ROOT / 'even5_zero_author/terminal_support/CRIM4_Q_FIVE_LEFT_ZERO_M45_SUPPORT.md':
        'eed24c7f2ce4812103af46b92f90937056da87d7edac00edbf09e996f4ff7fdb',
    REPO / 'research/CRIM4_COMPOSITION_GAME.md':
        '4c2eca80442b11a3bc44334c7830ba93dbdb5440015d6912247baeb42dc7cb67',
    REPO / 'research/CRIM4_Q_TWO_LEFT_ONES_LEMMAS.md':
        '8b8edb6232abf95dd0000267d123f4fda0032efaf223530adc88b1369ea16fb1',
    REPO / 'research/CRIM4_Q_POSITIVE_AUXILIARY_LEMMAS.md':
        '9e0a8aa504a3b20c3f900f8f4f246e5d5aec85c7ed8afc242ec65d561c19a415',
    REPO / 'research/crim4_family_automaton_check.py':
        '74c0a8d24c7156c167249ec96c67c6e64993e58092fefcc12da68ff5c77c3a66',
}


def run():
    print('METHOD static affine identities, named one-step tables, literal replies, exact finite DFA orbits. Parameter d=3+2h, h>=0. No parameter instances are evaluated.', flush=True)
    head = subprocess.run(['git', 'rev-parse', 'HEAD'], cwd=REPO, text=True, capture_output=True, check=True).stdout.strip()
    AUDIT.check(head == EXPECTED_HEAD, 'fixed accepted-source HEAD', head)
    data = {path: verify_hash(path, digest, AUDIT) for path, digest in SOURCES.items()}
    dfa = LiteralDFA(data[REPO / 'research/crim4_family_automaton_check.py'])
    AUDIT.check(len(dfa.transitions) == 17 and all(len(row) == 2 for row in dfa.transitions), 'literal DFA shape', len(dfa.transitions))
    AUDIT.check(dfa.accepting == {0,1,2,4,10,14,16}, 'literal accepting set', sorted(dfa.accepting))
    AUDIT.check(dfa.word(0,'EE') == 2, 'Old Lemma 1 initial state', dfa.word(0,'EE'))
    for group, other in [({2,8},{4,5}), ({4,5},{2,8})]:
        outputs = {dfa.word(s,c) for s in group for c in 'EN'}
        AUDIT.check(outputs <= other, 'protected-end parity invariant', f'{sorted(group)} -> {sorted(outputs)} <= {sorted(other)}')
    for s in (2,8):
        AUDIT.check(dfa.word(s,'NN') == 2, 'even protected terminal NN', f'{s}-> {dfa.word(s,"NN")}')
    for s in (4,5):
        AUDIT.check(dfa.word(s,'NN') == 5, 'odd protected terminal NN', f'{s}-> {dfa.word(s,"NN")}')
    AUDIT.check(dfa.word(0,'ENEN') == 10, 'S2 literal prefix state', dfa.word(0,'ENEN'))
    for s in (0,2,10):
        AUDIT.check(dfa.word(s,'EE') == 2, 'Old Lemma 3.1 EE synchronization', f'{s}-> {dfa.word(s,"EE")}')

    d = Affine(2,3)
    AUDIT.check(d.k == 2 and d.b == 3, 'exact odd domain including d=3', str(d))
    bare = {}
    for a in (3,5):
        name = f'W_{a}(d)'
        parent = comp(a,d,0)
        table = {
            'D1': comp(a-1,d,0),
            'D2': comp(a,d-1,0),
            'M12': comp(a+d,0),
            'M23': comp(a,d),
            'drop': comp(a,d),
        }
        actual = check_table(name,parent,table,[['M23','drop']],AUDIT)
        for op in ('D1','D2','M12'):
            protected_even(f'{name}/{op}',table[op],AUDIT)
        for op,child in table.items():
            AUDIT.check(child[0].b >= 2, f'{name}/{op} suffix-lift EE condition', f'min initial increment={child[0].b}')
            dfa.prove_p(f'{name}/{op}',child,AUDIT)
        AUDIT.check(dfa.word(0,'E'*a+'N') == 8, f'bare a={a} claimed prefix state', dfa.word(0,'E'*a+'N'))
        AUDIT.check(dfa.word(8,'EEE') == 5, f'bare a={a} claimed d=3 offset', dfa.word(8,'EEE'))
        orbit,cycle = dfa.orbit(5,'EE')
        AUDIT.check(orbit == (5,) and cycle == 0, f'bare a={a} exact EE orbit', (orbit,cycle))
        AUDIT.check(dfa.word(5,'N') == 2, f'bare a={a} final N', dfa.word(5,'N'))
        mex_one(name,{op:'P' for op in table},actual,AUDIT)
        bare[a] = parent

    R = comp(1,1,3,d,0)
    table = {
        'D1': comp(1,3,d,0),
        'D2': comp(1,0,3,d,0),
        'D3': comp(1,1,2,d,0),
        'D4': comp(1,1,3,d-1,0),
        'M12': comp(2,3,d,0),
        'M23': comp(1,4,d,0),
        'M34': comp(1,1,d+3,0),
        'M45': comp(1,1,3,d),
        'drop': comp(1,1,3,d),
    }
    actual = check_table('R_d',R,table,[['M45','drop']],AUDIT)
    p_rows = ('D3','D4','M34','M45','drop')
    for op in p_rows:
        suffix = table[op][2:]
        AUDIT.check(table[op][:2] == comp(1,1) and suffix[0].b >= 2,
                    f'R_d/{op} exact S2 lift hypotheses', f'suffix={fmt(suffix)}, min initial={suffix[0].b}')
        dfa.prove_p(f'R_d/{op}/bare-suffix',suffix,AUDIT)
        dfa.prove_p(f'R_d/{op}/complete',table[op],AUDIT)
    replies = {'D1':('D1',3),'D2':('D1',3),'M12':('M12',5),'M23':('M12',5)}
    for op,(reply,a) in replies.items():
        target = literal_reply(table[op],reply)
        AUDIT.check(target == bare[a], f'R_d/{op} literal one-move reply {reply}', f'{fmt(table[op])}->{fmt(target)} = W_{a}(d)')
    facts = {op:('P' if op in p_rows else 'reply-to-1') for op in table}
    mex_one('R_d',facts,actual,AUDIT)
    C = comp(1,1,1,2,d,0)
    reply = literal_reply(C,'M34')
    AUDIT.check(reply == R,'C_d exact M34 reply to proved R_d=1',f'{fmt(C)}->{fmt(reply)}')
    print('SCOPE_ACCEPT: G(1,1,3,d,0)=1 and G(1,1,1,2,d,0)!=1 for odd d>=3. No exact C_d, Z_d, I_d, or even-interface result is concluded.',flush=True)
    print('DEPENDENCY_DAG: fixed move semantics + fixed DFA/P lemmas -> W_3,W_5 -> R_d -> C_d exclusion. All positive new dependencies proved in this script; no I_d/even-interface premise.',flush=True)
    return AUDIT.finish()


if __name__ == '__main__':
    sys.exit(run())
