"""Finite transcription guard for the symbolic Q-child P/N DFA reductions.

The proof is the published 17-state DFA plus its E-run period-two identity.
This script checks the copied transition table and the parameter-to-word
transcription on a bounded range; it is not the infinite proof.
"""
DELTA = (
    (1, 0), (2, 3), (4, 5), (6, 7), (2, 8), (8, 2),
    (9, 10), (8, 3), (5, 5), (11, 12), (1, 13),
    (9, 14), (15, 9), (15, 10), (16, 12), (12, 12), (14, 9),
)
ACCEPTING = {0, 1, 2, 4, 10, 14, 16}


def run(state, word):
    for letter in word:
        state = DELTA[state][0 if letter == "E" else 1]
    return state


def accepted(word):
    return run(0, word) in ACCEPTING


def word_zl4(p, q, r):
    return "EN" * p + "N" + "EN" * q + "EEEEN" + "EN" * r


def word_zr4(p, q, r):
    return "EN" * p + "EEEEN" + "EN" * q + "N" + "EN" * r


def word_d24(p, q, r):
    return "EN" * p + "EEN" + "EN" * q + "EEEEN" + "EN" * r


def word_d42(p, q, r):
    return "EN" * p + "EEEEN" + "EN" * q + "EEN" + "EN" * r


def main():
    # Exact state-transformation identities from the public DFA corollary.
    for state in range(17):
        assert run(state, "EEEE") == run(state, "EE")
        assert run(state, "EEEEE") == run(state, "EEE")

    for total in range(0, 25):
        for p in range(0, total + 1):
            for q in range(0, total - p + 1):
                r = total - p - q
                if p >= 1:
                    assert accepted(word_zl4(p, q, r)) == ((p - r) % 2 != 0), (
                        "ZL4", p, q, r, run(0, word_zl4(p, q, r))
                    )
                assert accepted(word_zr4(p, q, r)) == ((p - r) % 2 == 0), (
                    "ZR4", p, q, r, run(0, word_zr4(p, q, r))
                )
                assert accepted(word_d24(p, q, r)) == ((p - r) % 2 == 0), (
                    "D24", p, q, r, run(0, word_d24(p, q, r))
                )
                assert accepted(word_d42(p, q, r)) == ((p - r) % 2 == 0), (
                    "D42", p, q, r, run(0, word_d42(p, q, r))
                )

    print("Q-child 17-state DFA transcription PASS")
    print("Checked E^4=E^2 and E^5=E^3 transformations on all 17 states")
    print("Checked ZL4/ZR4/D24/D42 P/N fingerprints for all p+q+r<=24")
    print("Finite transcription guard only; the infinite proof is in the Q note.")


if __name__ == "__main__":
    main()
