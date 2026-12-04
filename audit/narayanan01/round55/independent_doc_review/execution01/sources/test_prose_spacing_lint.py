#!/usr/bin/env python3
"""Repair-author public regression tests, including legitimate near matches."""
import json
from pathlib import Path
import unittest
import prose_spacing_lint as lint


class ProseSpacingTests(unittest.TestCase):
    def test_every_reported_baseline_occurrence_is_detected(self):
        report = lint.exact_gate()
        self.assertEqual(report["listed_baseline_detected"], 53)
        self.assertEqual(report["additional_baseline_detected"], 3)
        self.assertEqual(report["unresolved"], [])
        self.assertEqual(report["stale_exceptions"], [])

    def test_generic_number_word_need_not_be_in_dictionary(self):
        hits = lint.scan_text("unanticipated123 Root10 minus67")
        self.assertEqual([r["token"] for r in hits], ["unanticipated123", "Root10", "minus67"])
        self.assertEqual(hits[0]["classification"], "unclassified-candidate")
        self.assertEqual(hits[1]["classification"], "prose-candidate")

    def test_reviewed_variable_suffixes(self):
        hits = lint.scan_text("lengthN indexz indexj mostc sizeN weightw")
        self.assertEqual([r["token"] for r in hits], ["lengthN", "indexz", "indexj", "mostc", "sizeN", "weightw"])
        self.assertTrue(all(r["rule"] == "word-variable" for r in hits))

    def test_legitimate_identifiers_not_classed_as_prose(self):
        text = "round48 sha256 hang4309 attempt01 beta4 alpha5 gamma5 Narayanan54SharedCoreC4 python3 Fin11"
        hits = lint.scan_text(text)
        self.assertEqual(len(hits), 10)
        self.assertTrue(all(r["classification"] == "recognized-identifier" for r in hits))

    def test_normal_indices_and_math_symbols_untouched(self):
        self.assertEqual(lint.scan_text(r"C4 K4 C_q Q2 a0 u0 h0 r_Q D_i x_1 \\alpha_4 \\beta4"), [])

    def test_normal_words_do_not_become_variable_joins(self):
        self.assertEqual(lint.scan_text("index most metric generic science size length evening lengthNew sizeNothing"), [])

    def test_digest_is_not_a_prose_number(self):
        hits = lint.scan_text("abcdef0123456789abcdef0123456789abcdef01 dead123")
        self.assertEqual(hits[0]["classification"], "recognized-identifier")
        self.assertEqual(hits[1]["classification"], "unclassified-candidate")

    def test_url_masks_only_its_own_token(self):
        hits = lint.scan_text("https://example.org/root10/report.md Root10")
        roots = [r for r in hits if r["token"] in ("root10", "Root10")]
        self.assertEqual([r["classification"] for r in roots], ["identifier-context", "prose-candidate"])

    def test_code_is_review_candidate_not_prose_verdict(self):
        hits = lint.scan_text("```lean\nlet root10 := 3\n```\nRoot10")
        self.assertEqual([r["classification"] for r in hits], ["code-context-candidate", "prose-candidate"])

    def test_quoted_bad_token_stays_visible_without_false_prose_verdict(self):
        hits = lint.scan_text("Historical example `Root10` and current Root10")
        self.assertEqual([r["classification"] for r in hits], ["code-context-candidate", "prose-candidate"])

    def test_scanner_has_no_rewrite_side_effects(self):
        line = "Root10 indexz beta4"
        copy = line[:]
        lint.scan_text(line)
        self.assertEqual(line, copy)

    def test_frozen_exception_exactly_bound(self):
        data = json.loads((lint.HERE/"issue28_exact_before_after.json").read_text())
        frozen = [x for x in data["occurrences"] if x["disposition"] == "frozen-erratum"]
        self.assertEqual(len(frozen), 3)
        self.assertEqual({x["baseline_line"] for x in frozen}, {40})
        self.assertEqual({x["file_before_sha256"] for x in frozen}, {"a27350d4100e6ee9b63c1251cb37e216b23819ed4e3835d618cf664667bf3d49"})
        for x in frozen:
            self.assertNotEqual(x["read_as_line"], x["before_line"])
            self.assertEqual(x["before_line"], x["current_line"])

    def test_frozen_exception_rejects_repaired_or_padded_bytes(self):
        data = json.loads((lint.HERE/"issue28_exact_before_after.json").read_text())
        row = next(x for x in data["occurrences"] if x["disposition"] == "frozen-erratum")
        raw = (lint.ROOT/row["path"]).read_bytes()
        self.assertTrue(lint.frozen_exception_valid(raw,row))
        self.assertFalse(lint.frozen_exception_valid(raw+b" ",row))
        self.assertFalse(lint.frozen_exception_valid(raw.replace(b"versus57",b"versus 57"),row))


if __name__ == "__main__":
    unittest.main(verbosity=2)
