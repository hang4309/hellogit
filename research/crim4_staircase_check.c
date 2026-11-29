/*
 * Exact finite verifier for CRIM Conjecture 4 on ordinary staircases.
 *
 * Positions are canonical boundary words over E=1, N=0: first bit E,
 * last bit N. A move deletes one letter and trims leading N / trailing E.
 * The dynamic program enumerates every canonical word by length, so every
 * follower value is obtained from a strictly shorter table.
 *
 * This is a finite check only. It does not prove the conjecture for all n.
 */
#include <inttypes.h>
#include <stdint.h>
#include <stdio.h>
#include <stdlib.h>

#define MAX_LENGTH 30
static uint8_t *grundy[MAX_LENGTH + 1];

static uint64_t delete_at(uint64_t word, int len, int at) {
    (void)len;
    const uint64_t low = word & ((UINT64_C(1) << at) - 1);
    const uint64_t high = word >> (at + 1);
    return low | (high << at);
}

static void canonicalize(uint64_t *word, int *len) {
    while (*len > 0 && (*word & 1U) == 0) {
        *word >>= 1;
        --*len;
    }
    while (*len > 0 && ((*word >> (*len - 1)) & 1U) != 0) {
        --*len;
    }
}

static int value_of(uint64_t word, int len) {
    while (len > 0 && (word & 1U) == 0) {
        word >>= 1;
        --len;
    }
    while (len > 0 && ((word >> (len - 1)) & 1U) != 0) {
        --len;
    }
    if (len == 0) return 0;
    if (len < 2 || len > MAX_LENGTH) {
        fprintf(stderr, "invalid canonical length %d\n", len);
        exit(EXIT_FAILURE);
    }
    const uint64_t middle = (word >> 1) & ((UINT64_C(1) << (len - 2)) - 1);
    return grundy[len][middle];
}

static void build_table(int max_length) {
    for (int len = 2; len <= max_length; ++len) {
        const uint64_t count = UINT64_C(1) << (len - 2);
        grundy[len] = calloc((size_t)count, sizeof(uint8_t));
        if (!grundy[len]) {
            fprintf(stderr, "allocation failed at length %d\n", len);
            exit(EXIT_FAILURE);
        }

        int maximum = 0;
        for (uint64_t middle = 0; middle < count; ++middle) {
            const uint64_t word = 1U | (middle << 1); /* E ... N */
            uint32_t options = 0;

            for (int at = 0; at < len; ++at) {
                /* Deleting two letters in the same run gives the same option. */
                if (at > 0 &&
                    (((word >> at) & 1U) == ((word >> (at - 1)) & 1U))) {
                    continue;
                }
                const int child = value_of(delete_at(word, len, at), len - 1);
                if (child >= 32) {
                    fprintf(stderr, "nimber %d exceeds certificate mask\n", child);
                    exit(EXIT_FAILURE);
                }
                options |= UINT32_C(1) << child;
            }

            int mex = 0;
            while ((options & (UINT32_C(1) << mex)) != 0) ++mex;
            grundy[len][middle] = (uint8_t)mex;
            if (mex > maximum) maximum = mex;
        }
        fprintf(stderr, "length=%d states=%" PRIu64 " maxSG=%d\n",
                len, count, maximum);
    }
}


static uint64_t one_domino_word(int a, int b, int *len) {
    uint64_t word = 0;
    int pos = 0;
    for (int i = 0; i < a; ++i) {
        word |= UINT64_C(1) << pos++;
        ++pos;
    }
    word |= UINT64_C(1) << pos++;
    word |= UINT64_C(1) << pos++;
    ++pos;
    for (int i = 0; i < b; ++i) {
        word |= UINT64_C(1) << pos++;
        ++pos;
    }
    *len = pos;
    return word;
}

static uint64_t composition_word(const int *parts, int count, int *len) {
    uint64_t word = 0;
    int pos = 0;
    for (int i = 0; i < count; ++i) {
        if (parts[i] < 0) {
            fprintf(stderr, "negative increment in test composition\\n");
            exit(EXIT_FAILURE);
        }
        for (int j = 0; j < parts[i]; ++j) {
            word |= UINT64_C(1) << pos;
            ++pos;
        }
        ++pos; /* the row-ending N */
    }
    *len = pos;
    if (pos > MAX_LENGTH) {
        fprintf(stderr, "test composition exceeds boundary-word table\\n");
        exit(EXIT_FAILURE);
    }
    return word;
}

static int composition_value(const int *parts, int count) {
    int len = 0;
    const uint64_t word = composition_word(parts, count, &len);
    return value_of(word, len);
}

static uint64_t staircase_word(int n) {
    uint64_t word = 0;
    for (int j = 0; j < n; ++j) word |= UINT64_C(1) << (2 * j);
    return word;
}

static uint32_t follower_values(uint64_t word, int len) {
    uint32_t values = 0;
    for (int at = 0; at < len; ++at) {
        if (at > 0 &&
            (((word >> at) & 1U) == ((word >> (at - 1)) & 1U))) {
            continue;
        }
        const int child = value_of(delete_at(word, len, at), len - 1);
        values |= UINT32_C(1) << child;
    }
    return values;
}

static int has(uint32_t mask, int value) {
    return (mask & (UINT32_C(1) << value)) != 0;
}

static int check_child_families(void) {
    int ok = 1;
    int parts[32];
    int t_checked = 0;
    uint32_t t_option_union = 0;

    /* Even one-count: one-zero and one-three families, and even P(a,b). */
    for (int m = 6; m <= 12; m += 2) {
        for (int u = 1; u <= m; ++u) {
            for (int v = 0; v <= m - u; ++v) {
                const int w = m - u - v;
                int k = 0;
                for (int i = 0; i < u; ++i) parts[k++] = 1;
                parts[k++] = 0;
                for (int i = 0; i < v; ++i) parts[k++] = 1;
                parts[k++] = 2;
                for (int i = 0; i < w; ++i) parts[k++] = 1;
                const int g = composition_value(parts, k);
                const int expected = (v % 2 == 0) ? 2 : 0;
                if (g != expected) {
                    printf("FAIL ZL(%d,%d,%d)=%d expected=%d\\n", u, v, w, g, expected);
                    ok = 0;
                }
            }
        }

        for (int u = 0; u <= m; ++u) {
            for (int v = 0; v <= m - u; ++v) {
                const int w = m - u - v;
                int k = 0;
                for (int i = 0; i < u; ++i) parts[k++] = 1;
                parts[k++] = 2;
                for (int i = 0; i < v; ++i) parts[k++] = 1;
                parts[k++] = 0;
                for (int i = 0; i < w; ++i) parts[k++] = 1;
                const int g = composition_value(parts, k);
                const int expected = (v % 2 == 0) ? 0 : 2;
                if (g != expected) {
                    printf("FAIL ZR(%d,%d,%d)=%d expected=%d\\n", u, v, w, g, expected);
                    ok = 0;
                }
            }
        }

        for (int a = 0; a <= m; ++a) {
            const int b = m - a;
            int k = 0;
            for (int i = 0; i < a; ++i) parts[k++] = 1;
            parts[k++] = 3;
            for (int i = 0; i < b; ++i) parts[k++] = 1;
            const int g = composition_value(parts, k);
            if (g != 2) {
                printf("FAIL T(%d,%d)=%d\\n", a, b, g);
                ok = 0;
            }

            int t_len = 0;
            const uint64_t t_word = composition_word(parts, k, &t_len);
            const uint32_t t_options = follower_values(t_word, t_len);
            t_option_union |= t_options;
            ++t_checked;
            if (!has(t_options, 0) || !has(t_options, 1) || has(t_options, 2)) {
                printf("FAIL T mex mask (%d,%d): %u\\n", a, b, t_options);
                ok = 0;
            }

            /* Candidate SG-1 option for T(a,b), checked on every tested split:
             * if a>b, decrement the left 1 adjacent to 3;
             * otherwise decrement the second 1 to the right of 3.
             */
            int witness[32];
            int witness_count = 0;
            if (a > b) {
                for (int i = 0; i < a - 1; ++i) witness[witness_count++] = 1;
                witness[witness_count++] = 0;
                witness[witness_count++] = 3;
                for (int i = 0; i < b; ++i) witness[witness_count++] = 1;
            } else {
                for (int i = 0; i < a; ++i) witness[witness_count++] = 1;
                witness[witness_count++] = 3;
                witness[witness_count++] = 1;
                witness[witness_count++] = 0;
                for (int i = 0; i < b - 2; ++i) witness[witness_count++] = 1;
            }
            const int witness_g = composition_value(witness, witness_count);
            int witness_len = 0;
            const uint64_t witness_word =
                composition_word(witness, witness_count, &witness_len);
            const uint32_t witness_options =
                follower_values(witness_word, witness_len);
            if (witness_g != 1 || !has(witness_options, 0) ||
                has(witness_options, 1)) {
                printf("FAIL T SG-1 witness (%d,%d): G=%d options=%u\\n",
                       a, b, witness_g, witness_options);
                ok = 0;
            }

            int len = 0;
            const uint64_t pword = one_domino_word(a, b, &len);
            const int pg = value_of(pword, len);
            const int pexpected = (a > b) ? 1 : ((a < b) ? 3 : ((m == 6) ? 5 : 4));
            if (pg != pexpected) {
                printf("FAIL even-P(%d,%d)=%d expected=%d\\n", a, b, pg, pexpected);
                ok = 0;
            }
        }
    }

    /* Odd one-count: two-domino family. */
    for (int m = 5; m <= 11; m += 2) {
        for (int a = 0; a <= m; ++a) {
            for (int b = 0; b <= m - a; ++b) {
                const int d = m - a - b;
                int k = 0;
                for (int i = 0; i < a; ++i) parts[k++] = 1;
                parts[k++] = 2;
                for (int i = 0; i < b; ++i) parts[k++] = 1;
                parts[k++] = 2;
                for (int i = 0; i < d; ++i) parts[k++] = 1;
                const int g = composition_value(parts, k);
                const int expected = (b % 2 == 0) ? 2 : 0;
                if (g != expected) {
                    printf("FAIL D(%d,%d,%d)=%d expected=%d\\n", a, b, d, g, expected);
                    ok = 0;
                }
            }
        }
    }

    printf("T mex audit: %d splits; option SG union={", t_checked);
    int first_t = 1;
    for (int value = 0; value < 32; ++value) {
        if (has(t_option_union, value)) {
            printf("%s%d", first_t ? "" : ",", value);
            first_t = 0;
        }
    }
    puts("}");
    puts(ok ? "CHILD-FAMILY PATTERNS PASS (finite data only)" :
              "CHILD-FAMILY PATTERNS FAIL");
    return ok;
}

static int check(int max_n) {
    int ok = 1;
    for (int n = 1; n <= max_n; ++n) {
        const uint64_t stair = staircase_word(n);
        const int stair_value = value_of(stair, 2 * n);
        const int expected = (n % 2 == 0) ? 0 :
            ((n == 1 || n == 3 || n == 5) ? 1 : 2);
        if (stair_value != expected) {
            printf("FAIL staircase n=%d observed=%d expected=%d\n",
                   n, stair_value, expected);
            ok = 0;
        }

        if (n % 2 == 0) continue;
        printf("n=%d staircaseSG=%d one-hole:", n, stair_value);
        for (int top = 1; top <= n; ++top) {
            const int n_index_from_bottom = n - top + 1;
            const int deleted_n_position = 2 * n_index_from_bottom - 1;
            uint64_t one_hole =
                delete_at(stair, 2 * n, deleted_n_position);
            int one_hole_len = 2 * n - 1;
            canonicalize(&one_hole, &one_hole_len);
            const int observed = value_of(one_hole, one_hole_len);
            uint32_t options = follower_values(one_hole, one_hole_len);
            int wanted;

            if (top == 1) {
                wanted = 0;
            } else if (n <= 5) {
                wanted = 3;
            } else if (top <= (n + 1) / 2) {
                wanted = 3;
            } else {
                wanted = 1;
            }

            printf(" %d:%d[", top, observed);
            int first = 1;
            for (int v = 0; v < 16; ++v) {
                if (has(options, v)) {
                    printf("%s%d", first ? "" : ",", v);
                    first = 0;
                }
            }
            printf("]");

            if (observed != wanted) {
                printf("{expected:%d}", wanted);
                ok = 0;
            }
            if (wanted == 1 && (!has(options, 0) || has(options, 1))) ok = 0;
            if (wanted == 3 &&
                (!has(options, 0) || !has(options, 1) ||
                 !has(options, 2) || has(options, 3))) ok = 0;
        }
        printf("\n");
    }
    /*
     * Check the stronger empirical formula for every one-domino composition
     * P(a,b)=(1^a,2,1^b) whose boundary word fits in the computed table.
     */
    const int max_sum = max_n - 2;
    for (int sum = 0; sum <= max_sum; ++sum) {
        printf("P(a,b), a+b=%d:", sum);
        for (int a = 0; a <= sum; ++a) {
            const int b = sum - a;
            int len = 0;
            const uint64_t word = one_domino_word(a, b, &len);
            const int observed = value_of(word, len);
            printf(" (%d,%d)=%d", a, b, observed);

            int expected = -1;
            if (sum == 1) {
                expected = 3;
            } else if (sum == 0 || sum == 2) {
                expected = 2;
            } else if (sum == 4) {
                expected = (a > b) ? 2 : ((a == b) ? 4 : 5);
            } else if (sum == 6 && a == b) {
                expected = 5;
            } else if (sum >= 7) {
                if (a == b) {
                    expected = 4;
                } else {
                    const int sign = (sum % 2 == 0) ? 1 : -1;
                    expected = ((a - b) * sign > 0) ? 1 : 3;
                }
            }
            if (expected >= 0 && observed != expected) {
                printf("{expected:%d}", expected);
                ok = 0;
            }
            const uint32_t option_mask = follower_values(word, len);
            if (expected == 1 &&
                (!has(option_mask, 0) || has(option_mask, 1))) {
                printf("{bad-SG1-mex}");
                ok = 0;
            }
            if (expected == 3 &&
                (!has(option_mask, 0) || !has(option_mask, 1) ||
                 !has(option_mask, 2) || has(option_mask, 3))) {
                printf("{bad-SG3-mex}");
                ok = 0;
            }
        }
        printf("\n");
    }
    if (!check_child_families()) ok = 0;
    return ok;
}

int main(int argc, char **argv) {
    const int max_n = (argc > 1) ? atoi(argv[1]) : 10;
    if (max_n < 1 || 2 * max_n > MAX_LENGTH) {
        fprintf(stderr, "max n must be in [1,%d]\n", MAX_LENGTH / 2);
        return EXIT_FAILURE;
    }
    build_table(2 * max_n);
    const int ok = check(max_n);
    for (int len = 2; len <= 2 * max_n; ++len) free(grundy[len]);
    puts(ok ? "FINITE CHECK PASS (not an infinite proof)" :
              "FINITE CHECK FAIL");
    return ok ? EXIT_SUCCESS : EXIT_FAILURE;
}
