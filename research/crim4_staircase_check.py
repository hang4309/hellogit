#!/usr/bin/env python3
"""Independent small-instance string recursion for CRIM staircase checks.

Unlike the C bit-mask dynamic program, this version memoizes canonical strings
and computes options by literal string deletion. It is deliberately limited
to n <= 8; it is a cross-implementation check, not an infinite proof.
"""
from functools import lru_cache
import sys


def canon(word: str) -> str:
    return word.lstrip("N").rstrip("E")


@lru_cache(maxsize=None)
def grundy(word: str) -> int:
    if not word:
        return 0
    options = {
        grundy(canon(word[:i] + word[i + 1:]))
        for i in range(len(word))
    }
    mex = 0
    while mex in options:
        mex += 1
    return mex


def staircase(n: int) -> str:
    return "EN" * n


def expected_staircase(n: int) -> int:
    return 0 if n % 2 == 0 else (1 if n in (1, 3, 5) else 2)


def expected_one_hole(n: int, top: int) -> int:
    if top == 1:
        return 0
    if n <= 5:
        return 3
    return 3 if top <= (n + 1) // 2 else 1



def one_domino_word(a: int, b: int) -> str:
    return "".join("E" * c + "N" for c in ([1] * a + [2] + [1] * b))


def composition_word(parts: tuple[int, ...]) -> str:
    return "".join("E" * value + "N" for value in parts)


def check_child_families(max_m: int = 8) -> tuple[int, int, tuple[int, ...]]:
    checked = 0
    t_one_witnesses = 0
    t_option_union: set[int] = set()
    t_checked = 0
    for m in range(6, max_m + 1, 2):
        for u in range(1, m + 1):
            for v in range(m - u + 1):
                w = m - u - v
                z_left = (1,) * u + (0,) + (1,) * v + (2,) + (1,) * w
                g = grundy(composition_word(z_left))
                expected = 2 if v % 2 == 0 else 0
                assert g == expected, ("ZL", u, v, w, g, expected)
                checked += 1

        for u in range(m + 1):
            for v in range(m - u + 1):
                w = m - u - v
                z_right = (1,) * u + (2,) + (1,) * v + (0,) + (1,) * w
                g = grundy(composition_word(z_right))
                expected = 0 if v % 2 == 0 else 2
                assert g == expected, ("ZR", u, v, w, g, expected)
                checked += 1

        for a in range(m + 1):
            b = m - a
            t_three = (1,) * a + (3,) + (1,) * b
            t_word = composition_word(t_three)
            g_t = grundy(t_word)
            assert g_t == 2, ("T", a, b, g_t)
            t_options = {
                grundy(canon(t_word[:i] + t_word[i + 1:]))
                for i in range(len(t_word))
            }
            assert 0 in t_options and 1 in t_options and 2 not in t_options, (
                "T-mex-mask", a, b, t_options
            )
            t_option_union.update(t_options)
            t_checked += 1

            # Candidate SG-1 option: remove the left 1 adjacent to 3 if a>b;
            # otherwise remove the second 1 to the right of 3.
            if a > b:
                t_witness = (1,) * (a - 1) + (0, 3) + (1,) * b
            else:
                t_witness = (1,) * a + (3, 1, 0) + (1,) * (b - 2)
            witness_word = composition_word(t_witness)
            witness_g = grundy(witness_word)
            witness_options = {
                grundy(canon(witness_word[:i] + witness_word[i + 1:]))
                for i in range(len(witness_word))
            }
            assert witness_g == 1 and 0 in witness_options and 1 not in witness_options, (
                "T-SG1-witness", a, b, t_witness, witness_g, witness_options
            )
            t_one_witnesses += 1

            g_p = grundy(one_domino_word(a, b))
            expected_p = 1 if a > b else (3 if a < b else (5 if m == 6 else 4))
            assert g_p == expected_p, ("even-P", a, b, g_p, expected_p)
            checked += 2

    for m in range(5, max_m + 1, 2):
        for a in range(m + 1):
            for b in range(m - a + 1):
                c = m - a - b
                two_domino = (1,) * a + (2,) + (1,) * b + (2,) + (1,) * c
                g = grundy(composition_word(two_domino))
                expected = 2 if b % 2 == 0 else 0
                assert g == expected, ("D", a, b, c, g, expected)
                checked += 1
    assert t_checked > 0
    return checked, t_one_witnesses, tuple(sorted(t_option_union))


def t_option_families(a: int, b: int) -> dict[str, list[tuple[int, ...]]]:
    """Exhaustive increment-level move taxonomy for T(a,b)."""
    families: dict[str, list[tuple[int, ...]]] = {}

    def add(name: str, child: tuple[int, ...]) -> None:
        families.setdefault(name, []).append(child)

    if a >= 1:
        add("end-T-left", (1,) * (a - 1) + (3,) + (1,) * b)
    for j in range(2, a + 1):
        add("U_L", (1,) * (j - 1) + (0,) + (1,) * (a - j) + (3,) + (1,) * b)
    add("P", (1,) * a + (2,) + (1,) * b)
    for j in range(1, b + 1):
        add("U_R", (1,) * a + (3,) + (1,) * (j - 1) + (0,) + (1,) * (b - j))
    for j in range(1, a):
        add("V_L", (1,) * (j - 1) + (2,) + (1,) * (a - j - 1) + (3,) + (1,) * b)
    if a:
        add("Q", (1,) * (a - 1) + (4,) + (1,) * b)
    if b:
        add("Q", (1,) * a + (4,) + (1,) * (b - 1))
    for j in range(1, b):
        add("V_R", (1,) * a + (3,) + (1,) * (j - 1) + (2,) + (1,) * (b - j - 1))
    if b:
        add("end-T-right", (1,) * a + (3,) + (1,) * (b - 1))
    else:
        add("end-stair", (1,) * a)
    return families

def check_t_family(max_total: int = 12) -> tuple[int, tuple[int, ...], tuple[str, ...]]:
    """Independent direct SG audit of T(a,b) and its candidate SG-1 witness."""
    checked = 0
    option_union: set[int] = set()
    category_values: dict[str, set[int]] = {}
    category_counts: dict[str, int] = {}
    for total in range(6, max_total + 1, 2):
        for a in range(total + 1):
            b = total - a
            t_word = composition_word((1,) * a + (3,) + (1,) * b)
            got = grundy(t_word)
            assert got == 2, ("T", a, b, got)
            option_values = {
                grundy(canon(t_word[:i] + t_word[i + 1:]))
                for i in range(len(t_word))
            }
            assert 0 in option_values and 1 in option_values and 2 not in option_values, (
                "T-mex-mask", a, b, option_values
            )
            option_union.update(option_values)

            # Cross-check the symbolic move taxonomy against literal letter deletion.
            classified = t_option_families(a, b)
            classified_words = {
                canon(composition_word(child))
                for children in classified.values()
                for child in children
            }
            literal_words = {
                canon(t_word[:i] + t_word[i + 1:])
                for i in range(len(t_word))
            }
            assert classified_words == literal_words, (
                "T-option-taxonomy", a, b, classified_words ^ literal_words
            )
            for family, children in classified.items():
                values = {grundy(composition_word(child)) for child in children}
                assert 2 not in values, ("T-option-family-has-2", a, b, family, values)
                category_values.setdefault(family, set()).update(values)
                category_counts[family] = category_counts.get(family, 0) + len(children)

            if a > b:
                witness = (1,) * (a - 1) + (0, 3) + (1,) * b
            else:
                # Since a<=b and a+b>=6 is even, b>=3.
                witness = (1,) * a + (3, 1, 0) + (1,) * (b - 2)
            witness_word = composition_word(witness)
            witness_g = grundy(witness_word)
            witness_options = {
                grundy(canon(witness_word[:i] + witness_word[i + 1:]))
                for i in range(len(witness_word))
            }
            assert witness_g == 1 and 0 in witness_options and 1 not in witness_options, (
                "T-SG1-witness", a, b, witness_g, witness_options
            )
            checked += 1
    summary = tuple(
        f"{name}:{category_counts[name]}:{tuple(sorted(category_values[name]))}"
        for name in sorted(category_values)
    )
    return checked, tuple(sorted(option_union)), summary


def check_one_domino_family(max_sum: int = 8) -> int:
    checked = 0
    for total in range(max_sum + 1):
        for a in range(total + 1):
            b = total - a
            word = one_domino_word(a, b)
            got = grundy(word)
            expected = None
            if total == 1:
                expected = 3
            elif total in (0, 2):
                expected = 2
            elif total == 4:
                expected = 2 if a > b else (4 if a == b else 5)
            elif total == 6 and a == b:
                expected = 5
            elif total >= 7:
                if a == b:
                    expected = 4
                else:
                    sign = 1 if total % 2 == 0 else -1
                    expected = 1 if (a - b) * sign > 0 else 3
            if expected is not None:
                assert got == expected, (a, b, got, expected)
                option_values = {
                    grundy(canon(word[:i] + word[i + 1:]))
                    for i in range(len(word))
                }
                if expected == 1:
                    assert 0 in option_values and 1 not in option_values, (a, b, option_values)
                if expected == 3:
                    assert {0, 1, 2}.issubset(option_values) and 3 not in option_values, (a, b, option_values)
                checked += 1
    return checked


def main() -> int:
    max_n = int(sys.argv[1]) if len(sys.argv) > 1 else 8
    if not 1 <= max_n <= 8:
        raise SystemExit("independent string check is intentionally capped at n<=8")

    checked = 0
    for n in range(1, max_n + 1):
        w = staircase(n)
        got = grundy(w)
        want = expected_staircase(n)
        assert got == want, (n, got, want)
        if n % 2 == 1:
            for top in range(1, n + 1):
                # Row order is top-to-bottom; boundary letters list rows bottom-up.
                n_from_bottom = n - top + 1
                pos = 2 * n_from_bottom - 1
                one_hole = canon(w[:pos] + w[pos + 1:])
                got = grundy(one_hole)
                want = expected_one_hole(n, top)
                assert got == want, (n, top, one_hole, got, want)
                checked += 1
    family_checked = check_one_domino_family(8)
    child_checked, t_one_witnesses, child_t_option_union = check_child_families(8)
    t_checked, t_option_union, t_category_summary = check_t_family(12)
    print(f"independent string recursion PASS; one-hole positions checked={checked}; "
          f"one-domino cases checked={family_checked}; "
          f"child-family positions checked={child_checked}; "
          f"T SG-1 witnesses checked={t_one_witnesses}; "
          f"T family mex splits checked={t_checked}; "
          f"T option SG union={t_option_union}; "
          f"T category audit={t_category_summary}; "
          f"memoized states={grundy.cache_info().currsize}")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
