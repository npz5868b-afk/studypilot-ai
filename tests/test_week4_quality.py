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
                               duplicate_review, load_handoff, read_jsonl, read_pickle, validate)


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
