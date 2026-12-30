"""Regression and release checks for Topic 5 model selection."""

import copy
import csv
import json
import re
import subprocess
import unittest
from pathlib import Path

from pypdf import PdfReader

from src import week5_eval as lab


ROOT = Path(__file__).resolve().parents[1]
BASELINE = "a2e82dc27451c4e91883f7a8a177ada9052a7d42"
TOPIC5_RELEASE = "0093c5e90cbf4b108132e720b209cd8d62636e0d"


class Week5EvaluationTests(unittest.TestCase):
    @classmethod
    def setUpClass(cls):
        cls.chunks, cls.items, cls.candidates = lab.load_inputs(ROOT)
        cls.run_data = lab.read_json(ROOT / lab.RUN)
        cls.reviews = lab.read_json(ROOT / lab.ADJUDICATION)
        cls.results = lab.score_run(cls.items, cls.run_data, cls.reviews)
        cls.summary = lab.summarize(cls.items, cls.results)

    def test_exact_items_required_fields_and_categories(self):
        self.assertEqual(len(self.items), 10)
        self.assertEqual(len({item["question"] for item in self.items}), 10)
        self.assertEqual({item["item_type"] for item in self.items}, lab.KINDS)
        self.assertTrue(all(lab.FIELDS <= item.keys() for item in self.items))

    def test_traceability_and_no_cross_document_inputs(self):
        requirements = (ROOT / "docs/week2_requirements.md").read_text(encoding="utf-8")
        for item in self.items:
            self.assertIn(f"| {item['requirement_id']} |", requirements)
            sources = {self.chunks[entry["chunk_id"]]["metadata"]["source_id"] for entry in item["evidence"]}
            self.assertEqual(len(sources), 1)

    def test_prompt_uses_only_question_and_whitelisted_excerpt_fields(self):
        for item in self.items:
            payload = lab.common_payload(item)
            original = lab.encoded(payload)
            edited = {**item, "ground_truth": "private sentinel", "scoring_note": "private sentinel"}
            self.assertEqual(original, lab.encoded(lab.common_payload(edited)))
            user = json.loads(payload["messages"][1]["content"])
            self.assertEqual(set(user), {"question", "evidence"})
            self.assertTrue(all(set(entry) == {"label", "excerpt"} for entry in user["evidence"]))

    def test_all_candidates_use_identical_item_requests_and_locked_rubric(self):
        for path, digest in self.run_data["locked_sha256"].items():
            self.assertEqual(lab.digest((ROOT / path).read_bytes()), digest)
        for item in self.items:
            calls = [row for row in self.results if row["item_id"] == item["id"]]
            self.assertEqual(len(calls), len(self.candidates))
            self.assertEqual({row["prompt_sha256"] for row in calls}, {lab.digest(lab.encoded(lab.common_payload(item)))})

    def test_scores_require_real_digest_bound_responses(self):
        reviewed = [row for row in self.results if row["scored"]]
        self.assertTrue(reviewed)
        self.assertTrue(all(row["completed"] and row["status"] == "OK" for row in reviewed))
        self.assertTrue(all(row["score"] in (0, 1) for row in reviewed))
        unreviewed = lab.score_run(self.items, self.run_data, [])
        self.assertTrue(all(row["score"] is None for row in unreviewed))
        tampered = copy.deepcopy(self.run_data)
        call = next(row for row in tampered["results"] if row["completed"])
        call["output"] += "modified"
        with self.assertRaisesRegex(ValueError, "Response hash changed"):
            lab.score_run(self.items, tampered, self.reviews)

    def test_denominators_and_failure_accounting(self):
        for tag, summary in self.summary.items():
            calls = [row for row in self.results if row["tag"] == tag]
            self.assertEqual(summary["planned"], 10)
            self.assertEqual(summary["attempted"], sum(row["attempted"] for row in calls))
            self.assertEqual(summary["completed"], sum(row["completed"] for row in calls))
            self.assertEqual(summary["scored"], sum(row["scored"] for row in calls))
            self.assertEqual(summary["errors"], sum(row["status"] == "ERROR" for row in calls))
        data = copy.deepcopy(self.run_data)
        row = next(row for row in data["results"] if row["status"] == "OK")
        tag = row["tag"]
        row.update(status="ERROR", completed=False, output=None, latency_ms=None, error="test fixture")
        result = lab.score_run(self.items, data, self.reviews)
        summary = lab.summarize(self.items, result)[tag]
        self.assertEqual(summary["errors"], self.summary[tag]["errors"] + 1)
        self.assertEqual(summary["scored"], self.summary[tag]["scored"] - 1)
        self.assertEqual(summary["planned"], 10)

    def test_latency_and_electricity_scenario(self):
        self.assertAlmostEqual(lab.cost_myr(3_600_000), .03)
        self.assertIsNone(lab.cost_myr(None))
        for tag, summary in self.summary.items():
            timings = sorted(row["latency_ms"] for row in self.results if row["tag"] == tag and row["completed"])
            if timings:
                mid = len(timings) // 2
                median = timings[mid] if len(timings) % 2 else (timings[mid - 1] + timings[mid]) / 2
                self.assertEqual(summary["median_ms"], median)
                self.assertAlmostEqual(summary["scenario_myr"], sum(timings) / 3_600_000 * .06 * .5)

    def test_csv_and_report_to_machine_summary(self):
        self.assertEqual(self.summary, lab.read_json(ROOT / lab.SUMMARY))
        with (ROOT / lab.RESULTS).open(encoding="utf-8", newline="") as file:
            rows = list(csv.DictReader(file))
        self.assertEqual(len(rows), len(self.results))
        report = (ROOT / "docs/week5_model_selection_decision_record.md").read_text(encoding="utf-8")
        for candidate in self.candidates:
            tag = candidate["tag"]
            reported = self.summary[tag]
            group = [row for row in rows if row["tag"] == tag]
            self.assertEqual(reported["correct"], sum(row["score"] == "1" for row in group))
            self.assertEqual(reported["scored"], sum(bool(row["score"]) for row in group))
            expected = (f"| {candidate['name']} | {reported['attempted']} / {reported['completed']} / "
                        f"{reported['scored']} / {reported['errors']} | {reported['correct']}/{reported['scored']} |")
            self.assertIn(expected, report)

    def test_saved_notebook_and_pdf(self):
        notebook = lab.read_json(ROOT / "notebooks/week5_model_selection.ipynb")
        self.assertEqual(notebook["nbformat"], 4)
        cells = [cell for cell in notebook["cells"] if cell["cell_type"] == "code"]
        self.assertEqual([cell["execution_count"] for cell in cells], list(range(1, len(cells) + 1)))
        self.assertTrue(all(cell["outputs"] and all(out["output_type"] != "error" for out in cell["outputs"]) for cell in cells))
        pdf = PdfReader(ROOT / "docs/week5_model_selection_decision_record.pdf")
        self.assertTrue(4 <= len(pdf.pages) <= 6)
        text = " ".join(" ".join(page.extract_text().split()) for page in pdf.pages)
        self.assertIn("Decision context and traceability", text)
        self.assertIn("Decision version", text)
        self.assertIn("Private mini evaluation", text)

    def test_no_credentials_or_private_paths_in_release_text(self):
        patterns = re.compile(rb"(?:gh[pousr]_[A-Za-z0-9]{30,}|github_pat_[A-Za-z0-9_]{30,}|sk-[A-Za-z0-9_-]{24,}|"
                              rb"-----BEGIN [A-Z ]*PRIVATE KEY-----|[A-Z]:[/\\]+Users[/\\]+)", re.IGNORECASE)
        for folder in ("docs", "evaluation", "notebooks"):
            for path in (ROOT / folder).glob("week5_*"):
                if path.suffix in {".md", ".ipynb", ".json", ".csv"}:
                    self.assertIsNone(patterns.search(path.read_bytes()), path.name)

    def test_previous_labs_unchanged(self):
        if not (ROOT / ".git").exists():
            self.skipTest("Baseline Git tree is checked in the complete checkout")
        changed = subprocess.check_output(["git", "diff", "--name-only", BASELINE, TOPIC5_RELEASE, "--"], cwd=ROOT).decode().splitlines()
        self.assertTrue(all(path in {"README.md", ".gitattributes"} or
                            Path(path).name.startswith(("week5_", "test_week5_")) for path in changed))
        old_rules = subprocess.check_output(["git", "show", f"{BASELINE}:.gitattributes"], cwd=ROOT)
        new_rules = subprocess.check_output(["git", "show", f"{TOPIC5_RELEASE}:.gitattributes"], cwd=ROOT)
        self.assertTrue(new_rules.startswith(old_rules))
        self.assertTrue(all("week5_" in line for line in new_rules[len(old_rules):].decode().splitlines()
                            if line.startswith("/")))
