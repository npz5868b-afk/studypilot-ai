"""Run the documented Week 1 StudyPilot pilot cases on the local application code."""

import argparse
import json
import platform
import statistics
from datetime import datetime, timezone
from pathlib import Path
from time import perf_counter

from src.server import ROOT, study_payload


CASES = {
    "en": [
        ("What is interleaving?", "S001"),
        ("How can I link new information to knowledge I already have?", "S002"),
        ("How should I distribute my study sessions across time?", "S003"),
        ("What is the capital of Portugal?", None),
        ("Which GPU should I buy?", None),
    ],
    "zh": [
        ("交错练习如何帮助选择解题方法？", "S001"),
        ("什么是精细复述？", "S002"),
        ("间隔学习为什么要过一段时间再复习？", "S003"),
        ("火星距离地球多远？", None),
        ("如何查询银行账户余额？", None),
    ],
    "ms": [
        ("Apakah latihan berselang-seli?", "S001"),
        ("Bagaimana raptai elaboratif mengaitkan pengetahuan sedia ada?", "S002"),
        ("Apakah pembelajaran berjarak dan bagaimana saya ulang kaji?", "S003"),
        ("Apakah ibu negara Portugal?", None),
        ("Berapa lama tempoh penerbangan ke Tokyo?", None),
    ],
}

LIMITATION_PROBES = [
    ("en", "Does interleaving guarantee that I will pass my exam?", None),
    ("en", "Can I mix drills together instead of blocking?", "S001"),
]


def measure(language, topic, expected):
    started = perf_counter()
    result = study_payload({"language": language, "topic": topic})
    elapsed = round(1000 * (perf_counter() - started), 3)
    ids = [p["id"] for p in result["passages"]]
    first = ids[0] if ids else None
    quizzes = result["quiz"]
    return {
        "language": language, "query": topic, "expected_top": expected,
        "actual_top": first, "returned_ids": ids, "passed": first == expected,
        "elapsed_ms": elapsed,
        "quiz_count": len(quizzes),
        "source_backed_quiz_count": sum(
            item["answer"] in item["passage"]["text"] and item["passage"]["id"] in ids
            for item in quizzes
        ),
    }


def summary(cases):
    relevant = [row for row in cases if row["expected_top"]]
    unrelated = [row for row in cases if row["expected_top"] is None]
    return {
        "retrieval_top1": [sum(row["passed"] for row in relevant), len(relevant)],
        "unrelated_abstention": [sum(row["passed"] for row in unrelated), len(unrelated)],
        "median_elapsed_ms": round(statistics.median(row["elapsed_ms"] for row in cases), 3),
        "source_backed_quizzes": [sum(row["source_backed_quiz_count"] for row in cases),
                                  sum(row["quiz_count"] for row in cases)],
    }


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--model", action="store_true", help="also try the optional local model")
    parser.add_argument("--output", type=Path, default=ROOT / "evaluation" / "results.json")
    args = parser.parse_args()
    cases = [measure(language, topic, expected) for language, entries in CASES.items()
             for topic, expected in entries]
    result = {
        "run_utc": datetime.now(timezone.utc).isoformat(timespec="seconds"),
        "python": platform.python_version(),
        "system": platform.system(),
        "test_corpus": "Three parallel sample files, each with the same three study concepts",
        "timing_scope": "File extraction, ranking and quiz creation in process. Model and browser excluded.",
        "summary": summary(cases),
        "per_language": {lang: summary([row for row in cases if row["language"] == lang])
                         for lang in CASES},
        "cases": cases,
        "limitation_probes": [measure(*probe) for probe in LIMITATION_PROBES],
    }
    if args.model:
        started = perf_counter()
        question = "What is interleaving?"
        sample = study_payload({"language": "en", "topic": question, "generate": True})
        result["model_smoke"] = {
            "question": question, "elapsed_ms": round(1000 * (perf_counter() - started), 3),
            "evidence": sample["passages"], "response": sample["draft"],
        }
    args.output.write_text(json.dumps(result, ensure_ascii=False, indent=2) + "\n", encoding="utf-8")
    print(json.dumps(result["summary"], indent=2))
    print("Wrote", args.output)


if __name__ == "__main__":
    main()
