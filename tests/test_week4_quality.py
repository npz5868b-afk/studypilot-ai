"""Regression tests for the Topic 4 corpus verification contracts."""

import copy
import importlib.util
import io
import pickle
import unittest
from pathlib import Path


if importlib.util.find_spec("pandera") is None or importlib.util.find_spec("pandas") is None:
    raise unittest.SkipTest("Install requirements-week4.txt for the corpus verification tests.")

from src.week4_quality import (CLEAN, CLEAN_PKL, HandoffUnpickler, build_inventory,
                               duplicate_review, load_handoff, read_jsonl, read_pickle, required_missing_counts,
                               review_cases, validate)
from src.week4_comparison import near_duplicate_review, page_spans, prepare_guide_pages


ROOT = Path(__file__).resolve().parents[1]


class Week4QualityTests(unittest.TestCase):
    @classmethod
    def setUpClass(cls):
        cls.rows, cls.sources = load_handoff(ROOT)

    def test_clean_pair_preserves_verified_handoff(self):
        self.assertEqual(len(self.rows), 7)
        self.assertEqual(read_jsonl(ROOT / CLEAN), self.rows)
        self.assertEqual(read_pickle(ROOT / CLEAN_PKL), self.rows)

    def test_pickle_rejects_unexpected_globals(self):
        with self.assertRaises(pickle.UnpicklingError):
            HandoffUnpickler(io.BytesIO(pickle.dumps(Path))).load()

    def test_two_source_handoff_retains_review_flags(self):
        failures, rules = validate(build_inventory(self.rows, self.sources, {}))
        self.assertEqual(len(failures), 4)
        self.assertEqual(failures["chunk_id"].nunique(), 3)
        self.assertEqual(set(failures["severity"]), {"manual review"})
        raw_rule = next(rule for rule in rules if rule["rule"] == "raw_span_agrees")
        self.assertEqual(raw_rule["evaluated"], 0)
        self.assertIsNone(raw_rule["flagged"])

    def test_structural_defect_is_a_hard_pandera_failure(self):
        rows = copy.deepcopy(self.rows)
        rows[0]["metadata"]["section"] = 1
        rows[0]["metadata"]["source_sha256"] = "0" * 64
        failures, _ = validate(build_inventory(rows, self.sources, {}))
        hard = failures[failures["severity"] == "error"]
        self.assertEqual(set(hard["rule"]), {"valid_locator", "source_link"})
        self.assertEqual(set(hard["chunk_id"]), {rows[0]["chunk_id"]})

    def test_duplicate_review_normalizes_whitespace_and_keeps_origins(self):
        rows = copy.deepcopy(self.rows[:2])
        rows[1]["text"] = "  " + rows[0]["text"].replace("\n", "  ") + "  "
        duplicate_rows, distinct = duplicate_review(rows)
        self.assertEqual(distinct, 1)
        self.assertEqual(list(duplicate_rows["chunk_id"]), [row["chunk_id"] for row in rows])
        self.assertEqual(duplicate_rows["normalized_sha256"].nunique(), 1)

    def test_review_keeps_both_events_for_same_chunk(self):
        failures, _ = validate(build_inventory(self.rows, self.sources, {}))
        decisions = review_cases(failures, {row["chunk_id"]: row for row in self.rows}, self.sources, {})
        self.assertEqual(len(decisions), 4)
        self.assertEqual(decisions["chunk_id"].nunique(), 3)
        undated = decisions[decisions["rule"] == "dated_edition"]
        self.assertEqual(set(undated["original_value"]), {"Undated course pack copy"})
        self.assertEqual(set(undated["final_decision"]), {"Retain for coursework only"})

    def test_missing_values_ignore_unused_locator_and_zero_offsets(self):
        rows = copy.deepcopy(self.rows)
        self.assertFalse(any(required_missing_counts(rows, self.sources).values()))
        rows[0]["metadata"]["page"] = None
        rows[1]["text"] = "  "
        profile = required_missing_counts(rows, self.sources)
        self.assertEqual(profile["applicable_locator"], 1)
        self.assertEqual(profile["text"], 1)
        self.assertEqual(sum(profile.values()), 2)

    def test_registered_pages_preserve_offsets_and_nullable_raw_evidence(self):
        additions, guides, units = prepare_guide_pages(ROOT)
        self.assertEqual({(row["metadata"]["source_id"], row["metadata"]["page"]) for row in additions},
                         {("P01", 15), ("P02", 43)})
        failures, rules = validate(build_inventory(self.rows + additions, {**self.sources, **guides}, units))
        raw_check = next(rule for rule in rules if rule["rule"] == "raw_span_agrees")
        self.assertEqual(raw_check["evaluated"], len(additions))
        self.assertEqual(raw_check["flagged"], 0)
        self.assertEqual(len(failures), 4)

    def test_long_page_windows_preserve_configured_overlap_and_last_character(self):
        self.assertEqual(list(page_spans("x" * 250)), [(0, 128), (104, 232), (208, 250)])

    def test_near_duplicate_screen_excludes_exact_pairs(self):
        rows = copy.deepcopy(self.rows[:3])
        clause = ("Good study plans include practice across multiple sessions and use timely feedback from a relevant source. "
                  "Students can then compare their answers, revisit difficult concepts, and check each explanation against the "
                  "uploaded learning material before planning the next session.")
        rows[0]["text"] = clause
        rows[1]["text"] = clause.replace("relevant", "credible")
        rows[2]["text"] = "  " + clause.replace(" ", "  ")
        candidates, pairs = near_duplicate_review(rows, "test")
        self.assertEqual(pairs, 2)
        self.assertEqual(len(candidates), 2)
        self.assertEqual({event["right_chunk"] for event in candidates}, {rows[1]["chunk_id"], rows[2]["chunk_id"]})
