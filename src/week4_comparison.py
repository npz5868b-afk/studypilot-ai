"""Compare the Topic 3 handoff with two registered study-guide page samples."""

import io
import json
import re
from collections import Counter
from itertools import combinations

import pandas as pd
from pypdf import PdfReader

from src.week4_quality import (MAX_CHUNK_CHARACTERS, build_inventory, duplicate_review, inspect_raw,
                               normalize, read_jsonl, required_missing_counts, review_cases, sha256, validate)


GUIDE_PAGES = {
    "P01": {
        "source_filename": "data/ies_organizing_instruction.pdf",
        "source_sha256": "5e6a7602f80c3856875e5461aab1b1d20404dcf8dd761d34b9cd8698b9196154",
        "source_version": "2007, NCER 2007-2004", "page": 15, "printed_page": 4,
        "topic": "Study strategies and learning design",
        "publisher_url": "https://ies.ed.gov/ncee/wwc/practiceguide/1",
    },
    "P02": {
        "source_filename": "data/ies_postsecondary_learning.pdf",
        "source_sha256": "badee840f4d91ef135b67d3c692b29cb3bd66f7a440afd88c4e8453626765427",
        "source_version": "2019, WWC 20090001", "page": 43, "printed_page": 38,
        "topic": "Technology-supported feedback",
        "publisher_url": "https://ies.ed.gov/ncee/wwc/PracticeGuide/25",
    },
}
MIN_SHARED_TRIGRAMS = 3
NEAR_THRESHOLD = 0.8
OVERLAP = 24
BLOCK_BOUNDARY = re.compile(r"\n{2,}|\n(?=Section\s+\d+\s*:)", re.IGNORECASE)
COMPARISON_DATA = "data/week4_comparison_chunks.jsonl"
MANIFEST = "data/week4_manifest.json"
COMPARISON_DOCS = tuple(f"docs/week4_{name}" for name in (
    "near_duplicate_review.csv", "comparison_duplicate_review.csv", "comparison_validation.csv",
    "comparison_review.csv", "coverage_comparison.png",
))


def page_spans(text):
    """Use Topic 3 paragraph-aware boundaries and its 128/24 window contract."""
    intervals = []
    start = 0
    for match in BLOCK_BOUNDARY.finditer(text):
        intervals.append((start, match.start()))
        start = match.end()
    intervals.append((start, len(text)))
    for start, stop in intervals:
        while start < stop:
            end = min(start + MAX_CHUNK_CHARACTERS, stop)
            if text[start:end].strip():
                yield start, end
            if end == stop:
                break
            start = end - OVERLAP


def prepare_guide_pages(root):
    sources, units, rows = {}, {}, []
    for source_id, entry in GUIDE_PAGES.items():
        raw = (root / entry["source_filename"]).read_bytes()
        if sha256(raw) != entry["source_sha256"]:
            raise ValueError(f"Registered PDF fingerprint differs for {source_id}.")
        pdf = PdfReader(io.BytesIO(raw))
        notice = " ".join(pdf.pages[2].extract_text().split())
        if "This report is in the public domain." not in notice:
            raise ValueError(f"Publisher reuse notice missing for {source_id}.")
        extracted = pdf.pages[entry["page"] - 1].extract_text()
        text = normalize(extracted)
        if not text:
            raise ValueError(f"Selected page is blank for {source_id}.")
        document_id = f"doc-{entry['source_sha256'][:16]}"
        record = {**entry, "source_id": source_id, "document_id": document_id,
                  "source_size_bytes": len(raw), "pdf_pages": len(pdf.pages), "language": "English",
                  "access_rights": "Publisher-stated public-domain report, notice on PDF page 3.",
                  "extracted_characters": len(extracted), "normalized_characters": len(text), "chunk_ids": []}
        covered_until = 0
        word_boundary_splits = 0
        for index, (start, end) in enumerate(page_spans(text), start=1):
            if start > covered_until and text[covered_until:start].strip():
                raise ValueError(f"Chunking omitted content from {source_id}.")
            covered_until = end
            word_boundary_splits += int(end < len(text) and text[end-1].isalnum() and text[end].isalnum())
            chunk_id = f"{document_id}-{index:04d}"
            record["chunk_ids"].append(chunk_id)
            rows.append({"chunk_id": chunk_id, "text": text[start:end], "metadata": {
                "source_id": source_id, "source": entry["source_filename"], "document_id": document_id,
                "source_sha256": entry["source_sha256"], "page": entry["page"], "section": None,
                "char_start": start, "char_end": end, "processing": "paragraph-aware",
            }})
        if text[covered_until:].strip():
            raise ValueError(f"Chunking omitted the final text from {source_id}.")
        record["ends_inside_word"] = word_boundary_splits
        sources[source_id] = record
        units[source_id, "page", entry["page"]] = text
    return rows, sources, units


def word_trigrams(text):
    words = re.findall(r"[^\W_]+", text.casefold())
    return set(zip(words, words[1:], words[2:]))


def near_duplicate_review(rows, corpus):
    normalized = [" ".join(row["text"].split()) for row in rows]
    trigrams = [word_trigrams(value) for value in normalized]
    pairs, candidates = 0, []
    for left, right in combinations(range(len(rows)), 2):
        a, b = trigrams[left], trigrams[right]
        if normalized[left] == normalized[right] or min(len(a), len(b)) < MIN_SHARED_TRIGRAMS:
            continue
        pairs += 1
        shared = len(a & b)
        score = shared / len(a | b)
        if shared >= MIN_SHARED_TRIGRAMS and score >= NEAR_THRESHOLD:
            row_a, row_b = rows[left], rows[right]
            candidates.append({"corpus": corpus, "left_chunk": row_a["chunk_id"], "right_chunk": row_b["chunk_id"],
                               "left_source": row_a["metadata"]["source_id"],
                               "right_source": row_b["metadata"]["source_id"], "shared_trigrams": shared,
                               "jaccard": round(score, 4), "decision": "Retain pending source-aware review"})
    return candidates, pairs


def review_extraction_observation(rows):
    """Join the visual PDF spot check to its actual prepared record."""
    return [{"chunk_id": row["chunk_id"], "source_id": "P02", "rule": "visual_text_check",
             "original_value": "Specifcally", "detected_issue": "A letter is missing in the extracted text layer.",
             "severity": "manual observation", "classification": "Confirmed extraction defect",
             "corrective_action": "Keep the span for audit. Require verified re-extraction before indexing.",
             "final_decision": "Restrict to the comparison experiment",
             "evidence": "P02 PDF page 43 (printed page 38) displays 'Specifically'. The extracted span contains 'Specifcally'."}
            for row in rows if row["metadata"]["source_id"] == "P02" and "Specifcally" in row["text"]]


def coverage_comparison(root, baseline, expanded):
    from matplotlib import pyplot as plt

    fig, axes = plt.subplots(1, 2, figsize=(8, 3.6), sharex=True, sharey=True, layout="constrained")
    labels = list(expanded)
    for ax, title, counts in zip(axes, ["Topic 3 baseline", "Expanded comparison"], [baseline, expanded]):
        bars = ax.barh(labels, [counts.get(label, 0) for label in labels], edgecolor="black", color="white")
        ax.bar_label(bars, padding=4)
        ax.set(title=title, xlabel="Prepared chunks", xlim=(0, max(expanded.values()) * 1.15))
        ax.spines[["top", "right"]].set_visible(False)
    fig.savefig(root / COMPARISON_DOCS[-1], dpi=160)
    plt.close(fig)


def run_comparison(root, rows, sources, baseline, archive=None):
    additions, guides, guide_units = prepare_guide_pages(root)
    baseline_units, _ = inspect_raw(archive, sources)
    expanded = rows + additions
    combined_sources = {**sources, **guides}
    units = {**baseline_units, **guide_units}
    inventory = build_inventory(expanded, combined_sources, units)
    cases, rules = validate(inventory)
    cases.to_csv(root / COMPARISON_DOCS[2], index=False, lineterminator="\n")
    if (cases["severity"] == "error").any():
        raise ValueError("The comparison corpus has a hard validation error.")
    reviews = review_cases(cases, {row["chunk_id"]: row for row in expanded}, combined_sources, units)
    observations = review_extraction_observation(additions)
    if observations:
        reviews = pd.concat([reviews, pd.DataFrame(observations)], ignore_index=True)
    reviews.to_csv(root / COMPARISON_DOCS[3], index=False, lineterminator="\n")
    duplicates, _ = duplicate_review(expanded)
    duplicates.to_csv(root / COMPARISON_DOCS[1], index=False, lineterminator="\n")
    base_near, base_pairs = near_duplicate_review(rows, "baseline")
    expanded_near, expanded_pairs = near_duplicate_review(expanded, "expanded")
    pd.DataFrame(base_near + expanded_near, columns=["corpus", "left_chunk", "right_chunk", "left_source", "right_source",
        "shared_trigrams", "jaccard", "decision"]).to_csv(root / COMPARISON_DOCS[0], index=False, lineterminator="\n")

    target = root / COMPARISON_DATA
    target.write_text("".join(json.dumps(row, ensure_ascii=False, separators=(",", ":")) + "\n" for row in expanded),
                      encoding="utf-8", newline="\n")
    if read_jsonl(target) != expanded:
        raise ValueError("Comparison JSONL round trip failed.")
    counts = dict(sorted(Counter(row["metadata"]["source_id"] for row in expanded).items()))
    coverage_comparison(root, baseline["source_counts"], counts)
    manifest = {
        "schema_version": 1,
        "purpose": "Separate bounded-page comparison. Topic 7 uses the reviewed Topic 3 pair.",
        "configuration": {"normalization": "NFC", "chunking": "paragraph-aware", "max_characters": MAX_CHUNK_CHARACTERS,
                          "overlap_characters": OVERLAP, "offsets": "Zero-based half-open within normalized page/section",
                          "near_duplicate": {"tokenization": "Case-folded Unicode word trigrams",
                                             "minimum_shared_trigrams": MIN_SHARED_TRIGRAMS, "jaccard_threshold": NEAR_THRESHOLD}},
        "baseline": {"sources": len(sources), "chunks": len(rows), "locations": baseline["locations"],
                     "source_counts": baseline["source_counts"], "language_counts": {"English": len(rows)},
                     "raw_spans_verified": baseline["raw_spans_verified"], "exact_duplicate_rows": baseline["exact_duplicate_rows"],
                     "eligible_near_pairs": base_pairs, "near_candidates": len(base_near)},
        "expanded": {"sources": len(combined_sources), "chunks": len(expanded), "locations": int(inventory[
                         ["source_id", "page", "section"]].drop_duplicates().shape[0]),
                     "source_counts": counts, "language_counts": {"English": len(expanded)},
                     "raw_spans_verified": int(inventory["raw_span_agrees"].sum()),
                     "exact_duplicate_rows": len(duplicates), "eligible_near_pairs": expanded_pairs,
                     "near_candidates": len(expanded_near), "required_missing_counts": required_missing_counts(expanded, combined_sources),
                     "hard_failures": 0, "review_events": len(cases), "manual_extraction_defects": len(observations),
                     "rules": rules},
        "sources": combined_sources,
        "sha256": {**baseline["sha256"], **{path: sha256((root / path).read_bytes()) for path in (
            COMPARISON_DATA, *COMPARISON_DOCS, "docs/week4_quality_summary.json", "docs/week4_manual_review.csv",
            "docs/week4_validation_failures.csv", "docs/week4_quality_inventory.csv", "docs/week4_duplicate_review.csv",
            "docs/week4_coverage_by_source.png")}},
    }
    (root / MANIFEST).write_text(json.dumps(manifest, indent=2) + "\n", encoding="utf-8", newline="\n")
    return manifest
