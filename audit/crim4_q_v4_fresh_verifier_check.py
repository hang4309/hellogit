#!/usr/bin/env python3
"""Fresh, source-pinned symbolic verification of the Q v4 Z and endpoint notes.

No SG evaluator, game-tree recursion, parameter grid, old test execution, or
positive-value inference from P/N is present. Every variable below ranges over
ALL nonnegative integers. Finite loops enumerate syntax, states, and moves at
the single claimed endpoint, never a parameter box.
"""
from __future__ import annotations

import argparse
import ast
from dataclasses import dataclass
import hashlib
import json
from pathlib import Path
import subprocess

CHECKPOINT = "ab45922aec042178ac06f29c9feb0e1c6838ca04"
SUFFIX_SHA = "123ec6148083ada4af4b1b15d160027b31175b3b7eeca7fcdd7c4456d9e55a96"
ENDPOINT_SHA = "d022cb39249eaa4eabd3fe6b9f61cad00b40f9397a0bc2be5121738e9cfcfefd"
DRAFT_SHAS = {
    "suffix": "a5c4c360e2573be0544bcc82fa0403466b859d9e97e53ef78ded2adda26f54a4",
    "endpoint": "a81dfe6d67fb6b764cd582eb06b3e5ae118537277e77fb9b8e317c9a799505ec",
}
SOURCE_SHAS = {
    "CRIM4_COMPOSITION_GAME.md": "4c2eca80442b11a3bc44334c7830ba93dbdb5440015d6912247baeb42dc7cb67",
    "CRIM4_Q_POSITIVE_AUXILIARY_LEMMAS.md": "9e0a8aa504a3b20c3f900f8f4f246e5d5aec85c7ed8afc242ec65d561c19a415",
    "CRIM4_Q_TWO_LEFT_ONES_LEMMAS.md": "8b8edb6232abf95dd0000267d123f4fda0032efaf223530adc88b1369ea16fb1",
    "CRIM4_Q_FOUR_LEFT_ONES_REDUCTION.md": "2dd99ae0beafe8a20137d4c6b13b06c5d4682727b98e8d108a8541b7c18b8a9e",
    "CRIM4_Q_FOUR_LEFT_ONES_BASE_CLOSURE.md": "ba5afa2100691d0b2dfd81afb7ab5f86425759957eac5b03fceb0bb3872d06e9",
    "CRIM4_Q_LAST_LEFT_MERGE_AND_BASE.md": "4d5c87a883f4c8adb4708cb36489ce093af4ed2e83cbce2b89857a63be6db3d1",
    "CRIM4_Q_FIRST_LEFT_MERGE.md": "8b5e83a54f9a343a70f56cdedcabc22eb7d27a097023e1c886658c52ea764617",
    "CRIM4_Q_FIRST_ZERO_LAST_REPLY.md": "329b955f3fbc90dc2f33ce94eb7247c523e19b9e7773f30ce3d5d3a8715ac68a",
    "CRIM4_Q_SECOND_ZERO_LAST_REPLY.md": "ddf2afbdeaa7e46d7b9857f3cd4090049257addda81679b63dd938c957a3b2bd",
    "CRIM4_Q_LEFT_ZERO_C_REPLY.md": "0afa86c6772847d0ad2301007e89831c67b931c30282121686f103f1b3e41055",
    "CRIM4_Q_FOUR_LEFT_ONES_TERMINAL_TWO.md": "2da770257b61926ac3518d2f1a475204778395ef75dd502443b0885d4c69e33f",
    "CRIM4_Q_THREE_LEFT_ONES_INTERFACE.md": "39894967d3afb38ec7c3937ba17ff3bd679df31a2bf8f6e6b3edef63e9b88126",
    "crim4_family_automaton_check.py": "74c0a8d24c7156c167249ec96c67c6e64993e58092fefcc12da68ff5c77c3a66",
}


def need(condition, description):
    if not condition:
        raise AssertionError(description)


def sha(data):
    return hashlib.sha256(data).hexdigest()


@dataclass(frozen=True)
class Aff:
    """Integer affine form in universally quantified nonnegative variables."""
    c: int = 0
    terms: tuple = ()

    def __add__(self, other):
        other = af(other)
        d = dict(self.terms)
        for k, v in other.terms:
            d[k] = d.get(k, 0) + v
        return Aff(self.c + other.c, tuple(sorted((k, v) for k, v in d.items() if v)))

    __radd__ = __add__

    def __neg__(self):
        return Aff(-self.c, tuple((k, -v) for k, v in self.terms))

    def __sub__(self, other):
        return self + (-af(other))

    def ge(self, lower=0):
        return self.c >= lower and all(v >= 0 for _, v in self.terms)

    def parity(self, residue):
        return self.c % 2 == residue and all(v % 2 == 0 for _, v in self.terms)

    def __str__(self):
        parts = ([str(self.c)] if self.c or not self.terms else [])
        return "+".join(parts + [k if v == 1 else f"{v}*{k}" for k, v in self.terms])


def af(x):
    return x if isinstance(x, Aff) else Aff(x)


def var(name, coefficient=1):
    return Aff(0, ((name, coefficient),))


@dataclass(frozen=True)
class Piece:
    kind: str
    value: Aff
    tag: str = ""


def A(value, tag=""):
    return Piece("atom", af(value), tag)


def B(length, tag=""):
    return Piece("ones", af(length), tag)


def clean(xs):
    return [x for x in xs if x.kind != "ones" or x.value != Aff()]


def norm(xs):
    out = []
    for x in clean(xs):
        need(x.value.ge(), f"negative symbolic piece: {x}")
        k, v = ("ones", Aff(1)) if x.kind == "atom" and x.value == Aff(1) else (x.kind, x.value)
        if k == "ones" and out and out[-1][0] == "ones":
            out[-1] = (k, out[-1][1] + v)
        else:
            out.append((k, v))
    return tuple(out)


def show(xs):
    return "(" + ", ".join(str(v) if k == "atom" else f"1^({v})" for k, v in norm(xs)) + ")"


def same(xs, ys, label):
    need(norm(xs) == norm(ys), f"{label}: {show(xs)} != {show(ys)}")


def index_tag(xs, tag):
    result = [i for i, x in enumerate(xs) if x.tag == tag]
    need(len(result) == 1, f"tag {tag} ambiguous")
    return result[0]


def dec_atom(xs, i):
    x = xs[i]
    need(x.kind == "atom" and x.value.ge(1), "decrement must be positive")
    ys = xs[:i] + [A(x.value - 1, x.tag)] + xs[i + 1:]
    # All symbolic suffix words keep a first increment at least four.
    need(ys[0].kind == "atom" and ys[0].value.ge(1), "unexpected trimming")
    return ys


def merge_boundary(xs, i):
    x, y = xs[i:i + 2]
    a = x.value if x.kind == "atom" else Aff(1)
    b = y.value if y.kind == "atom" else Aff(1)
    if x.kind == "ones":
        need(x.value.ge(1), "left block may be empty")
    if y.kind == "ones":
        need(y.value.ge(1), "right block may be empty")
    middle = ([B(x.value - 1)] if x.kind == "ones" else [])
    middle += [A(a + b, "merged")]
    middle += ([B(y.value - 1)] if y.kind == "ones" else [])
    return clean(xs[:i] + middle + xs[i + 2:])


def merge_zero_successor(xs, i):
    """0+v=v for any next coordinate v; intervening optional blocks allowed."""
    need(xs[i].kind == "atom" and xs[i].value == Aff(), "zero required")
    tail_length = sum((x.value if x.kind == "ones" else Aff(1) for x in xs[i + 1:]), Aff())
    need(tail_length.ge(1), "zero has no successor")
    return xs[:i] + xs[i + 1:]


def dec_block_from_right(xs, i, distance):
    x = xs[i]
    need(x.kind == "ones" and x.value.ge(distance), "selected one may not exist")
    return clean(xs[:i] + [B(x.value - distance), A(0), B(distance - 1)] + xs[i + 1:])


def z(d, p, q):
    return clean([A(d, "d"), B(p, "p"), A(0, "z1"), B(q, "q"), A(0, "z2"), A(1, "last")])


def f(d, t, k):
    return clean([A(d), B(t)] + [A(0)] * k + [A(1)])


PREFIX = {"empty": (), "S": (1, 1), "D": (2, 0), "R": (3, 1), "C": (1, 1, 0, 0), "A": (1, 1, 1, 1)}
RANK = {"empty": 0, "S": 0, "D": 1, "R": 2, "C": 2, "A": 3}


def word(seq):
    return "".join("E" * n + "N" for n in seq)


def f_domain(prefix, d, t, k):
    if prefix == "empty":
        return d.ge(3) and t.ge() and k >= 1 and (d + k).parity(1)
    return prefix in PREFIX and t.ge() and ((k == 1 and d.ge(4) and d.parity(0)) or (k == 2 and d.ge(5) and d.parity(1)))


def z_domain(d, p, q):
    return d.ge(5) and d.parity(1) and p.ge() and q.ge()


def run_dfa(trans, state, w):
    for ch in w:
        state = trans[state][ch == "N"]
    return state


def star_closure(trans, states, block):
    """Exact reachability under block^n, n>=0, over the finite state set."""
    seen = set(states)
    todo = list(states)
    edges = []
    while todo:
        s = todo.pop()
        t = run_dfa(trans, s, block)
        edges.append([s, t])
        if t not in seen:
            seen.add(t)
            todo.append(t)
    return seen, sorted(edges)


def load_inputs(args):
    sources, manifest = {}, []
    for name, expected in SOURCE_SHAS.items():
        path = "research/" + name
        data = subprocess.check_output(["git", "show", CHECKPOINT + ":" + path], cwd=args.repo)
        need(sha(data) == expected, f"fixed source hash mismatch: {path}")
        sources[name] = data.decode()
        blob = subprocess.check_output(["git", "rev-parse", CHECKPOINT + ":" + path], cwd=args.repo, text=True).strip()
        manifest.append({"path": path, "git_blob": blob, "sha256": expected, "bytes": len(data)})
    deltas = []
    for name, path, expected in (("suffix", args.suffix, SUFFIX_SHA), ("endpoint", args.endpoint, ENDPOINT_SHA)):
        data = Path(path).read_bytes()
        need(sha(data) == expected, f"final hash mismatch: {name}")
        new = b"**Status:** proved by complete symbolic mex arguments on the stated domains."
        old = b"**Status:** symbolic proof draft for independent review."
        need(data.count(new) == 1, "exactly one final status expected")
        recovered_draft = data.replace(new, old)
        need(sha(recovered_draft) == DRAFT_SHAS[name], "non-status delta detected")
        deltas.append({"document": name, "final_sha256": expected, "recovered_draft_sha256": sha(recovered_draft), "exact_delta": "one Status line", "bytes": len(data)})
    tree = ast.parse(sources["crim4_family_automaton_check.py"])
    constants = {}
    for node in tree.body:
        if isinstance(node, ast.Assign) and len(node.targets) == 1 and isinstance(node.targets[0], ast.Name):
            name = node.targets[0].id
            if name == "TRANSITIONS":
                constants[name] = ast.literal_eval(node.value)
            if name == "ACCEPTING":
                need(isinstance(node.value, ast.Call) and isinstance(node.value.func, ast.Name) and node.value.func.id == "frozenset", "unexpected acceptance declaration")
                constants[name] = frozenset(ast.literal_eval(node.value.args[0]))
    need(len(constants["TRANSITIONS"]) == 17, "17 states expected")
    return sources, manifest, deltas, constants["TRANSITIONS"], constants["ACCEPTING"]


def cite_contracts(sources):
    """Hash-pinned statement anchors, not a parser claiming to prove old theorems."""
    anchors = [
        ("CRIM4_Q_POSITIVE_AUXILIARY_LEMMAS.md", "**Theorem 4.**", "bare F: d>=3,k>=1,t>=0,d+k odd"),
        ("CRIM4_Q_POSITIVE_AUXILIARY_LEMMAS.md", "**Lemma 6.3.**", "bare Z: odd d>=5,p,q>=0"),
        ("CRIM4_Q_POSITIVE_AUXILIARY_LEMMAS.md", "**Theorem 3.**", "OAE meld Y_d(n): odd d>=3, odd n>=1, SG1"),
        ("CRIM4_Q_TWO_LEFT_ONES_LEMMAS.md", "## 3. The exact restricted F lift", "S F: even c>=4,k=1; odd d>=5,k=2; every t>=0"),
        ("CRIM4_Q_TWO_LEFT_ONES_LEMMAS.md", "### 5.1 Z, by induction on p+q", "S Z: odd d>=5,p,q>=0"),
        ("CRIM4_Q_FOUR_LEFT_ONES_REDUCTION.md", "### 1. The exact prefix contraction closure", "finite paired-prefix contractions and protected-ends SG1 lift"),
        ("CRIM4_Q_FOUR_LEFT_ONES_REDUCTION.md", "### 2. D-prefix F is fully proved", "D restricted F, both domains, every t>=0"),
        ("CRIM4_Q_FOUR_LEFT_ONES_REDUCTION.md", "### 5. R-prefix F is fully proved", "R restricted F, both domains, every t>=0"),
        ("CRIM4_Q_FOUR_LEFT_ONES_REDUCTION.md", "### 7. C-prefix F and the S4 prefix-move condition", "C restricted F, both domains, every t>=0"),
        ("CRIM4_Q_FOUR_LEFT_ONES_BASE_CLOSURE.md", "## 5. The complete mex at C_*", "fixed C_*=(1,1,1,1,2,0,1), SG2"),
        ("CRIM4_Q_FOUR_LEFT_ONES_BASE_CLOSURE.md", "### 7.1 Every positive even central c at least 4, one zero", "A F1: even c>=4,every t>=0; not general c=2"),
        ("CRIM4_Q_FOUR_LEFT_ONES_BASE_CLOSURE.md", "### 7.2 Every odd central d at least 5, two zeros", "A F2: odd d>=5,every t>=0"),
        ("CRIM4_Q_FOUR_LEFT_ONES_BASE_CLOSURE.md", "### 7.3 The resulting even-spike exclusion strip", "X_c(4,b)!=2: even c>=4,b>=1"),
        ("CRIM4_Q_LAST_LEFT_MERGE_AND_BASE.md", "## 4. Full mex of X_d(4,2) for odd d>=5", "old base: odd d>=5 only; L_d terminal reply valid odd d>=3"),
        ("CRIM4_Q_FIRST_ZERO_LAST_REPLY.md", "K_d=(1,0,1,1,d,1)", "first-zero terminal reply SG2: odd d>=3"),
        ("CRIM4_Q_SECOND_ZERO_LAST_REPLY.md", "K_d=(1,1,0,1,d,1)", "second-zero terminal reply SG2: odd d>=3"),
        ("CRIM4_Q_LEFT_ZERO_C_REPLY.md", "C_d=(1,1,1,0,d,0,1)", "C reply SG2: odd d>=3"),
        ("CRIM4_Q_FIRST_LEFT_MERGE.md", "G(2,1,1,d,1,1)=1", "first merge SG1: odd d>=3"),
        ("CRIM4_Q_FOUR_LEFT_ONES_TERMINAL_TWO.md", "G(1,2,1,d,2)=2", "terminal-two reply SG2: odd d>=3"),
        ("CRIM4_Q_THREE_LEFT_ONES_INTERFACE.md", "G(X_c(3,2))", "interface exclusion: even c>=2"),
    ]
    result = []
    for name, anchor, domain in anchors:
        need(anchor in sources[name], f"missing citation anchor: {name}: {anchor}")
        line = sources[name][:sources[name].index(anchor)].count("\n") + 1
        result.append({"source": "research/" + name, "line": line, "anchor": anchor, "imported_contract": domain})
    return result


def prefix_checks(trans):
    observations = []
    expected = {
        "D": {("E", 0): ("empty", 0), ("N", 0): ("empty", 2)},
        "R": {("E", 0): ("S", 0), ("E", 1): ("D", 0), ("N", 0): ("empty", 4)},
        "C": {("E", 0): ("empty", 0), ("N", 0): ("D", 0), ("N", 1): ("S", 0)},
        "A": {("E", 0): ("S", 0), ("E", 1): ("C", 0), ("N", 0): ("R", 0), ("N", 1): ("S", 2)},
    }
    for name, seq in PREFIX.items():
        w = word(seq)
        reachable = {0}
        for i in range(len(w) + 1):
            if i in reachable:
                for tile in ("EE", "NN", "ENEN"):
                    if w.startswith(tile, i):
                        reachable.add(i + len(tile))
        need(len(w) in reachable, f"not OAE tile word: {name}")
        need(run_dfa(trans, 0, w + "EE") == 2, "prefix fails EE reset")
        if name not in expected:
            continue
        tokens, counts = [], {"E": 0, "N": 0}
        for ch in w:
            tokens.append((ch, counts[ch]))
            counts[ch] += 1
        for first in tokens:
            ch, number = first
            partner = (ch, number ^ 1)
            after = [x for x in tokens if x != first]
            while after and after[0][0] == "N":
                after.pop(0)
            need(partner in after, f"partner lost: {name} {first}")
            after.remove(partner)
            while after and after[0][0] == "N":
                after.pop(0)
            raw = "".join(x[0] for x in after)
            tail = len(raw) - len(raw.rstrip("E"))
            core = raw[:-tail] if tail else raw
            matches = [k for k, v in PREFIX.items() if word(v) == core]
            need(len(matches) == 1, "unrecognized prefix contraction")
            target = matches[0]
            need((target, tail) == expected[name][ch, number // 2], "contraction mismatch")
            need(RANK[target] < RANK[name], "outer induction does not descend")
            need(z_domain(Aff(5 + tail, (("h", 2),)), Aff(0, (("p", 1),)), Aff(0, (("q", 1),))), "spill leaves domain")
            observations.append({"prefix": name, "first_letter": f"{ch}{number + 1}", "second_letter": f"{ch}{partner[1] + 1}", "after_two_deletions_before_suffix": raw, "target_prefix": target, "d_spill": tail, "prefix_rank": [RANK[name], RANK[target]], "suffix_opaque": "any canonical word starting E and ending N; p,q unchanged", "single_reply_legal": True})
    need(len(observations) == 24, "all prefix letters must be covered")
    return observations


def suffix_schemata():
    """Generate every suffix move using syntax and arbitrary marked positions."""
    h, u, v = var("h", 2), var("u"), var("v")
    d = 5 + h
    observations = []
    regimes = []
    for ppos, qpos in ((False, False), (False, True), (True, False), (True, True)):
        p, q = (1 + u if ppos else Aff()), (1 + v if qpos else Aff())
        label = f"p={'positive' if ppos else 'zero'},q={'positive' if qpos else 'zero'}"
        if not ppos and not qpos:
            for prefix in ("D", "R", "C", "A"):
                need(f_domain(prefix, d, Aff(), 2), "base F2 domain")
                same(z(d, p, q), f(d, Aff(), 2), "L=0 base")
            regimes.append({"regime": label, "classification": "entire L=0 family imported as F_(d,2)(0), no old proof rerun"})
            continue
        parent = z(d, p, q)
        generated = []
        for i, x in enumerate(parent):
            if x.kind == "atom" and x.value.ge(1):
                generated.append(("decrement_" + x.tag, parent, dec_atom(parent, i), p, q, {"atom": x.tag}))
            if x.kind == "ones":
                a, b = var(x.tag + "_left"), var(x.tag + "_right")
                split = parent[:i] + [B(a), A(1, "selected"), B(b)] + parent[i + 1:]
                sp, sq = (a + b + 1, q) if x.tag == "p" else (p, a + b + 1)
                child = dec_atom(split, index_tag(split, "selected"))
                same(split, z(d, sp, sq), "arbitrary selected-one decomposition")
                generated.append(("decrement_run_" + x.tag, split, child, sp, sq, {"run": x.tag, "split_length": str(a + b + 1), "coverage": "any index j uses left=j,right=length-j-1"}))
                split2 = parent[:i] + [B(a), A(1), A(1)] + [B(b)] + parent[i + 1:]
                sp2, sq2 = (a + b + 2, q) if x.tag == "p" else (p, a + b + 2)
                child2 = merge_boundary(split2, i + 1)
                same(split2, z(d, sp2, sq2), "arbitrary adjacent-ones decomposition")
                generated.append(("merge_inside_" + x.tag, split2, child2, sp2, sq2, {"run": x.tag, "split_length": str(a + b + 2), "coverage": "any adjacent pair j,j+1 uses left=j,right=length-j-2"}))
        for i in range(len(parent) - 1):
            left, right = parent[i:i + 2]
            generated.append(("merge_boundary_" + left.tag + "_" + right.tag, parent, merge_boundary(parent, i), p, q, {"boundary_tags": [left.tag, right.tag]}))
        generated.append(("delete_final", parent, parent[:-1], p, q, {}))
        regimes.append({"regime": label, "move_schemata": len(generated), "coverage": "every positive explicit atom, arbitrary one inside each run, arbitrary internal adjacent pair, every nonempty-piece boundary, final deletion"})
        for kind, source, child, sp, sq, meta in generated:
            need(z_domain(d, sp, sq), "source domain")
            record = {"regime": label, "move": kind, "variables": "all displayed variables independently range over N0", "parameters": {"d": str(d), "p": str(sp), "q": str(sq)}, "source": show(source), "child": show(child), "coverage_data": meta}
            if kind in ("delete_final", "decrement_last"):
                expected = z(d, sp, sq)[:-1] if kind == "delete_final" else z(d, sp, sq)[:-1] + [A(0)]
                same(child, expected, "witness identity")
                length = d + sp + sp + sq + sq + (3 if kind == "delete_final" else 4)
                need(length.parity(0 if kind == "delete_final" else 1), "witness length parity")
                record.update({"classification": "SG0 via protected suffix + OAE prefix" if kind == "delete_final" else "SG1 via precisely the old finite-prefix protected-ends lift", "suffix_boundary_length": str(length), "initial_E_lower_bound": 5, "terminal_N_lower_bound": 2 if kind == "delete_final" else 3})
            else:
                target_kind = "Z"
                if kind == "decrement_d":
                    reply = merge_boundary(child, 0)
                    if sp == Aff():
                        target_kind = "F1"
                        target, tp, tq = f(d - 1, sq, 1), None, None
                        for prefix in ("D", "R", "C", "A"):
                            need(f_domain(prefix, d - 1, sq, 1), "external F domain")
                    else:
                        target, tp, tq = z(d, sp - 1, sq), sp - 1, sq
                    action = "merge central coordinate with following coordinate"
                elif kind.startswith("decrement_run_"):
                    reply = merge_zero_successor(child, index_tag(child, "selected"))
                    tp, tq = (sp - 1, sq) if meta["run"] == "p" else (sp, sq - 1)
                    target, action = z(d, tp, tq), "one merge: selected new zero with its successor (0+v=v)"
                elif kind.startswith("merge_inside_"):
                    reply = dec_atom(child, index_tag(child, "merged"))
                    tp, tq = (sp - 1, sq) if meta["run"] == "p" else (sp, sq - 1)
                    target, action = z(d, tp, tq), "decrement the merged 2"
                else:
                    tags = meta["boundary_tags"]
                    if tags == ["d", "p"]:
                        reply = dec_atom(child, index_tag(child, "merged"))
                        tp, tq = sp - 1, sq
                        target, action = z(d, tp, tq), "decrement merged d+1"
                    elif "z2" in tags and sq.ge(1):
                        compressed = [Piece(k, x) for k, x in norm(child)]
                        need(compressed[-1].kind == "ones", "tail block missing")
                        reply = dec_block_from_right(compressed, len(compressed) - 1, 2)
                        tp, tq = sp, sq - 1
                        target, action = z(d, tp, tq), "decrement penultimate tail one"
                    else:
                        compressed = [Piece(k, x) for k, x in norm(child)]
                        need(compressed[-2].kind == "atom" and compressed[-2].value == Aff(), "surviving old zero missing")
                        need(compressed[-3].kind == "ones", "preceding one block missing")
                        reply = dec_block_from_right(compressed, len(compressed) - 3, 1)
                        tp, tq = sp + sq - 1, Aff()
                        target, action = z(d, tp, tq), "decrement last one before surviving zero"
                same(reply, target, "single reply target")
                record.update({"reply_move": action, "reply": show(reply), "target_family": target_kind, "target_has_value_2_reason": "old same-prefix F1 input" if target_kind == "F1" else "same-prefix inner induction"})
                if target_kind == "Z":
                    need(z_domain(d, tp, tq), "induction target outside Z domain")
                    decrease = sp + sq - tp - tq
                    need(decrease == Aff(1), "L fails to decrease exactly one")
                    record["L_decrease"] = str(decrease)
                record["single_reply_legal"] = True
            observations.append(record)
    return regimes, observations


def dfa_checks(trans, accepting):
    observations = []
    for name, seq in PREFIX.items():
        state = run_dfa(trans, 0, word(seq) + "EEEEE")
        states, he = star_closure(trans, {state}, "EE")
        states = {run_dfa(trans, s, "N") for s in states}
        states, pe = star_closure(trans, states, "EN")
        states = {run_dfa(trans, s, "N") for s in states}
        states, qe = star_closure(trans, states, "EN")
        zero = {run_dfa(trans, s, "N") for s in states}
        one = {run_dfa(trans, s, "NN") for s in states}
        parent = {run_dfa(trans, s, "NEN") for s in states}
        need(zero <= accepting, "zero witness DFA rejected")
        need(not one & accepting, "one witness is P")
        need(not parent & accepting, "claimed SG2 parent is P")
        observations.append({"prefix": name, "language": "prefix E^5 (EE)^h N (EN)^p N (EN)^q", "quantifiers": "h,p,q are arbitrary nonnegative integers; closure computed to fixed point", "EE_star_edges": he, "p_EN_star_edges": pe, "q_EN_star_edges": qe, "drop_final_states": sorted(zero), "decrement_final_states": sorted(one), "Z_parent_states": sorted(parent), "limitation": "P/N only; SG1 and SG2 require the cited positive-value proof and mex"})
    return observations


def tuple_moves(t):
    moves = []
    for i, value in enumerate(t):
        if value:
            child = list(t)
            child[i] -= 1
            while child and not child[0]:
                child.pop(0)
            moves.append((f"dec_{i + 1}", tuple(child)))
    for i in range(len(t) - 1):
        moves.append((f"merge_{i + 1}_{i + 2}", t[:i] + (t[i] + t[i + 1],) + t[i + 2:]))
    moves.append(("delete_final", t[:-1]))
    return moves


def endpoint_checks(trans, accepting):
    source = (1, 1, 1, 1, 3, 1, 1)
    children = tuple_moves(source)
    expected = [
        (1,1,1,3,1,1), (1,0,1,1,3,1,1), (1,1,0,1,3,1,1), (1,1,1,0,3,1,1),
        (1,1,1,1,2,1,1), (1,1,1,1,3,0,1), (1,1,1,1,3,1,0), (2,1,1,3,1,1),
        (1,2,1,3,1,1), (1,1,2,3,1,1), (1,1,1,4,1,1), (1,1,1,1,4,1), (1,1,1,1,3,2), (1,1,1,1,3,1),
    ]
    need([t for _, t in children] == expected, "endpoint option list differs")
    need(len(set(expected)) == 14, "endpoint children not distinct")
    star = (1,1,1,1,2,0,1)
    replies = {
        2: ((1,0,1,1,3,1), "first-zero terminal theorem, odd d=3>=3"),
        3: ((1,1,0,1,3,1), "second-zero terminal theorem, odd d=3>=3"),
        4: ((1,1,1,0,3,0,1), "C reply theorem, odd d=3>=3"),
        5: (star, "fixed C_* only; no general c=2 F lift"),
        6: (star, "fixed C_* only; no general c=2 F lift"),
        9: ((1,2,1,3,2), "terminal-two theorem, odd d=3>=3"),
        10: ((1,1,2,3,1), "L_d theorem, odd d=3>=3"),
        13: ((1,2,1,3,2), "terminal-two theorem, odd d=3>=3"),
    }
    out = []
    for number, (move, child) in enumerate(children, 1):
        r = {"row": number, "move": move, "child": child}
        if number in (1, 14):
            state = run_dfa(trans, 0, word(child))
            need(state in accepting, "endpoint zero not P")
            r.update({"value": 0, "DFA_state": state, "contract": "odd d=3>=3; outer total 5 is odd"})
        elif number in (7, 8):
            r.update({"value": 1, "contract": "OAE prefix A, terminal-zero Y_3(1), d>=3 odd,n>=1 odd" if number == 7 else "first-left-merge theorem at odd d=3>=3"})
        elif number in (11, 12):
            r.update({"value_excluded": 2, "contract": "Interface c=4 even>=2" if number == 11 else "Closure c=4 even>=4,b=1>=1"})
        else:
            target, contract = replies[number]
            legal = [m for m, t in tuple_moves(child) if t == target]
            need(legal, f"endpoint reply illegal at row {number}")
            r.update({"value_excluded": 2, "SG2_reply": target, "reply_moves": legal, "contract": contract})
        out.append(r)
    need({r["value"] for r in out if "value" in r} == {0, 1}, "mex witnesses incomplete")
    return {"source": source, "positive_decrements": 7, "adjacent_merges": 6, "final_deletions": 1, "distinct_children": 14, "rows": out, "mex": 2, "unbounded_combination": "the new singleton d=3 plus old d>=5 odd theorem exhaust all odd d>=3"}


def consequences():
    h, p, k = var("h", 2), var("p"), var("k")
    d = 5 + h
    records = []
    # r=1, exact same-prefix F domain.
    source = [A(d), B(p), A(0), A(1)]
    target = dec_atom(source, 0)
    same(target, f(d - 1, p, 1), "right zero r=1")
    need(f_domain("A", d - 1, p, 1), "right zero r=1 F domain")
    records.append({"family": "A meld Y_(d,p,1)", "domain": "d=5+2h,p>=0", "reply": show(target), "reason": "same-prefix F1 at d-1 even>=4"})
    # r=2+k for arbitrary k>=0, not a finite r sample.
    source = [A(d), B(p), A(0), B(2 + k)]
    target = dec_block_from_right(source, 3, 2)
    same(target, z(d, p, k), "right zero r>=2")
    need(z_domain(d, p, k), "right zero Z domain")
    records.append({"family": "A meld Y_(d,p,2+k)", "domain": "h,p,k>=0 independently", "reply": show(target), "reason": "new Z at q=k>=0"})
    # c=2+2h, exactly all positive even centers.
    c = 2 + h
    source = [A(1)] * 5 + [A(c), A(1), A(1)]
    target = merge_boundary(source, 4)
    expected = [A(1)] * 4 + [A(c + 1), A(1), A(1)]
    same(target, expected, "new even-center exclusion")
    need((c + 1).ge(3) and (c + 1).parity(1), "new base domain")
    records.append({"family": "X_c(5,2)", "domain": "c=2+2h,h>=0", "reply": show(target), "reason": "new+old base X_(c+1)(4,2)=2, all odd c+1>=3"})
    d = 3 + h
    source = [A(1)] * 4 + [A(d), A(2), A(1)]
    target = dec_atom(source, 5)
    same(target, [A(1)] * 4 + [A(d), A(1), A(1)], "odd terminal-2,1 exclusion")
    records.append({"family": "(1^4,d,2,1)", "domain": "d=3+2h,h>=0", "reply": show(target), "reason": "new+old base X_d(4,2)=2"})
    return records


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--repo", type=Path, default=Path("."))
    parser.add_argument("--suffix", type=Path, default=None)
    parser.add_argument("--endpoint", type=Path, default=None)
    parser.add_argument("--out", type=Path, required=True)
    args = parser.parse_args()
    args.suffix = args.suffix or args.repo / "research/CRIM4_Q_FOUR_LEFT_TWO_GAPS.md"
    args.endpoint = args.endpoint or args.repo / "research/CRIM4_Q_FOUR_LEFT_BASE_D3.md"
    sources, hashes, deltas, trans, accepting = load_inputs(args)
    contracts = cite_contracts(sources)
    prefix = prefix_checks(trans)
    regimes, suffix = suffix_schemata()
    dfa = dfa_checks(trans, accepting)
    endpoint = endpoint_checks(trans, accepting)
    corollaries = consequences()
    negatives = {
        "general_A_F1_c2_arbitrary_q_rejected": not f_domain("A", Aff(2), var("q"), 1),
        "Z_d3_rejected": not z_domain(Aff(3), var("p"), var("q")),
        "old_Xbase_d3_rejected": not (Aff(3).ge(5) and Aff(3).parity(1)),
        "old_Closure_exclusion_c2_rejected": not (Aff(2).ge(4) and Aff(2).parity(0)),
    }
    need(all(negatives.values()), "domain gate silently enlarged an old theorem")
    result = {
        "verifier": "fresh independent symbolic verifier; no author/reviewer checker used",
        "checkpoint": CHECKPOINT,
        "input_hashes": hashes,
        "draft_to_final_deltas": deltas,
        "imported_contracts": contracts,
        "prefix_letter_deletions": prefix,
        "block_regime_coverage": regimes,
        "suffix_move_schemata": suffix,
        "DFA_fixed_point_observations": dfa,
        "endpoint": endpoint,
        "unbounded_consequences": corollaries,
        "domain_negative_controls": negatives,
        "proof_dependency_order": ["fixed checkpoint contracts", "finite prefix order empty/S < D < R,C < A", "within each prefix, all odd d>=5 simultaneously, induction on p+q", "right-zero exclusions", "independent endpoint C_* plus old 12 rows", "old base union d=3", "even c>=2 exclusion"],
        "verification_limits": ["old mathematical contracts are accepted inputs; their proofs are not rerun", "DFA supplies P/N only, never positive SG values", "arbitrary OAE positive-value preservation is not an input", "new Z remains odd d>=5; endpoint does not extend it to d=3", "no claim of the whole A strip, X_d(4,4), general Q!=2, exact Q=3, or staircase conclusion"],
        "prohibited_methods_used": {"SG_recursion": False, "parameter_grid": False, "old_test_execution": False, "author_checker": False, "reviewer_report": False},
        "findings": {"P0": [], "P1": [], "P2": []},
        "verdict": "PASS within exactly the stated domains, conditional on the fixed old mathematical inputs",
    }
    args.out.parent.mkdir(parents=True, exist_ok=True)
    args.out.write_text(json.dumps(result, indent=2, ensure_ascii=False) + "\n")
    print(json.dumps({"verdict": result["verdict"], "prefix_first_deletions": len(prefix), "nonbase_suffix_schemata": len(suffix), "DFA_family_closures": len(dfa), "endpoint_distinct_children": endpoint["distinct_children"], "negative_domain_controls": negatives, "observations_sha256": sha(args.out.read_bytes())}, ensure_ascii=False, indent=2))


if __name__ == "__main__":
    main()
