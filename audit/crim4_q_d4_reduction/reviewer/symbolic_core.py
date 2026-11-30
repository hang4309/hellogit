"""Reviewer-owned affine one-step and literal finite-state helpers.

The functions do not compute SG values or recursively enumerate options.
"""
import ast
from collections import defaultdict
from fractions import Fraction

ZERO = (0, 0)
VARIABLE = (1, 0)

def constant(n):
    return (0, n)

def coordinates(*xs):
    return tuple(VARIABLE if isinstance(x, str) else constant(x) for x in xs)

def polynomial_text(x, variable="p"):
    a,b = x
    if a == 0:
        return str(b)
    assert a == 1
    return variable + (f"+{b}" if b > 0 else str(b) if b < 0 else "")

def composition_text(xs, variable="p"):
    return "(" + ",".join(polynomial_text(x,variable) for x in xs) + ")"

def nonnegative(x, lower):
    a,b = x
    return a >= 0 and a*lower+b >= 0

def positive(x, lower):
    a,b = x
    return a >= 0 and a*lower+b > 0

def canonical(xs, lower):
    xs = list(xs)
    while xs and xs[0] == ZERO:
        xs.pop(0)
    assert all(nonnegative(x,lower) for x in xs)
    assert not xs or positive(xs[0],lower), "leading-zero trim changes inside the parameter domain"
    return tuple(xs)

def operation(xs, label, lower):
    xs = list(xs)
    if label.startswith("D"):
        i = int(label[1:])-1
        assert 0 <= i < len(xs) and positive(xs[i],lower)
        a,b = xs[i]
        xs[i] = (a,b-1)
    elif label.startswith("M"):
        assert len(label) == 3
        i,j = int(label[1])-1,int(label[2])-1
        assert j == i+1 and 0 <= i < j < len(xs)
        a,b = xs[i]
        c,e = xs[j]
        xs[i:j+1] = [(a+c,b+e)]
    else:
        assert label == "drop" and xs
        xs.pop()
    return canonical(xs,lower)

def one_step_table(xs, lower):
    assert all(x == ZERO or positive(x,lower) for x in xs), "legal operation changes at a domain boundary"
    labels = [f"D{i+1}" for i,x in enumerate(xs) if positive(x,lower)]
    labels += [f"M{i+1}{i+2}" for i in range(len(xs)-1)] + ["drop"]
    return {label: operation(xs,label,lower) for label in labels}

def grouped_table(edges):
    groups = defaultdict(list)
    for label,child in edges.items():
        groups[child].append(label)
    return dict(groups)

def affine_expression(node, variable):
    if isinstance(node,ast.Constant):
        assert isinstance(node.value,int)
        return constant(node.value)
    if isinstance(node,ast.Name):
        assert node.id == variable
        return VARIABLE
    assert isinstance(node,ast.BinOp) and isinstance(node.op,(ast.Add,ast.Sub))
    a,b = affine_expression(node.left,variable)
    c,e = affine_expression(node.right,variable)
    sign = 1 if isinstance(node.op,ast.Add) else -1
    return a+sign*c,b+sign*e

def parse_composition(text, variable):
    node = ast.parse(text,mode="eval").body
    assert isinstance(node,ast.Tuple)
    return tuple(affine_expression(x,variable) for x in node.elts)

def collision(xs,ys,lower,parity):
    if len(xs) != len(ys):
        return {"kind":"different_length"}
    equations = [(a-c,b-e) for (a,b),(c,e) in zip(xs,ys)]
    contradictions = [i+1 for i,(a,b) in enumerate(equations) if a == 0 and b != 0]
    if contradictions:
        return {"kind":"constant_contradiction", "equations":equations,"contradictory_coordinates":contradictions}
    roots = {Fraction(-b,a) for a,b in equations if a}
    if len(roots) > 1:
        return {"kind":"inconsistent_roots", "equations":equations,"roots":list(map(str,sorted(roots)))}
    if not roots:
        return {"kind":"identical", "equations":equations}
    r, = roots
    legal = r.denominator == 1 and r >= lower and r.numerator % 2 == parity
    return {"kind":"legal_root" if legal else "excluded_root", "equations":equations,"root":str(r)}

def literal_dfa(path):
    values = {}
    for node in ast.parse(path.read_text()).body:
        if not (isinstance(node,ast.Assign) and len(node.targets) == 1 and isinstance(node.targets[0],ast.Name)):
            continue
        name = node.targets[0].id
        if name == "TRANSITIONS":
            values[name] = ast.literal_eval(node.value)
        elif name == "ACCEPTING":
            call = node.value
            assert isinstance(call,ast.Call) and isinstance(call.func,ast.Name) and call.func.id == "frozenset"
            assert len(call.args) == 1 and not call.keywords
            values[name] = frozenset(ast.literal_eval(call.args[0]))
    assert len(values["TRANSITIONS"]) == 17
    assert values["ACCEPTING"] == frozenset({0,1,2,4,10,14,16})
    return values["TRANSITIONS"],values["ACCEPTING"]

def delta(transitions,state,word):
    for letter in word:
        assert letter in "EN"
        state = transitions[state][0 if letter == "E" else 1]
    return state

def dfa_profile(transitions,xs,lower):
    indices = [i for i,(a,b) in enumerate(xs) if a]
    if not indices:
        word = "".join("E"*b+"N" for a,b in xs)
        return {"kind":"fixed", "word":word, "state":delta(transitions,0,word)}
    assert len(indices) == 1
    i, = indices
    assert xs[i][0] == 1
    prefix = "".join("E"*b+"N" for a,b in xs[:i])
    tail = "N"+"".join("E"*b+"N" for a,b in xs[i+1:])
    exponent = lower + xs[i][1]
    assert exponent >= 0
    q = delta(transitions,0,prefix)
    r = delta(transitions,q,"E"*exponent)
    ee = delta(transitions,r,"EE")
    assert ee == r, (xs,lower,q,exponent,r,ee)
    return {"kind":"variable", "u":prefix, "q":q,"seed_exponent":exponent,"r":r,"EE(r)":ee,"v":tail,"state":delta(transitions,r,tail)}
