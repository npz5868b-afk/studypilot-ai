"""Validate the immutable StudyPilot Topic 3 document handoff for Topic 4."""

import hashlib
import io
import json
import pickle
import re
import unicodedata
from collections import Counter, defaultdict
from pathlib import Path
from types import SimpleNamespace
from zipfile import ZipFile

import pandas as pd
import pandera.pandas as pa
from pypdf import PdfReader


HANDOFF = "data/prepared_chunks.jsonl"
HANDOFF_PKL = "data/chunks.pkl"
CLEAN = "data/prepared_chunks_clean.jsonl"
CLEAN_PKL = "data/chunks_clean.pkl"
MAX_CHUNK_CHARACTERS = 128
LINEAGE = (
    ("data/week3_manifest.json", "data/processed/prepared_text.jsonl"),
    ("data/pipeline_v1/documents/pipeline_manifest.json", "data/pipeline_v1/documents/prepared_text.jsonl"),
)
RULES = {
    "nonempty_text": ("Completeness", "error", "A retrievable record needs nonblank text."),
    "complete_metadata": ("Completeness", "error", "All required metadata keys and a chunk ID must exist."),
    "source_link": ("Accuracy", "error", "ID, path, document ID, method and source digest must agree with lineage."),
    "valid_locator": ("Consistency", "error", "PDF rows need a positive page only and TXT rows a positive section only."),
    "valid_span": ("Accuracy", "error", "Offsets must be nonnegative and match the length of the prepared text."),
    "chunk_length": ("Consistency", "error", "Prepared chunks cannot exceed the Topic 3 limit of 128 characters."),
    "valid_encoding": ("Accuracy", "error", "The text must be NFC and free of replacement and control characters, except line feeds and tabs."),
    "unique_id": ("Uniqueness", "error", "Chunk IDs must identify just one record."),
    "raw_span_agrees": ("Accuracy", "error", "The text must agree exactly with the re-extracted normalized source span when the archive is available."),
    "regular_whitespace": ("Consistency", "warning", "Unexpected internal spacing merits inspection for extraction noise. Window edge whitespace is allowed."),
    "no_demo_heading": ("Accuracy", "manual review", "A synthetic heading can be legitimate but should be distinguished from study content."),
    "dated_edition": ("Timeliness", "manual review", "An undated source needs a decision about currency and permitted use."),
}
METADATA = {
    "char_end", "char_start", "document_id", "page", "processing", "section",
    "source", "source_id", "source_sha256",
}


class HandoffUnpickler(pickle.Unpickler):
    def find_class(self, module, name):
        if (module, name) == ("types", "SimpleNamespace"):
            return SimpleNamespace
        raise pickle.UnpicklingError(f"Unexpected pickle class {module}.{name}")


def sha256(content):
    return hashlib.sha256(content).hexdigest()


def read_jsonl(path):
    return [json.loads(line) for line in path.read_text(encoding="utf-8").splitlines() if line.strip()]


def write_pickle(path, rows):
    chunks = [SimpleNamespace(chunk_id=row["chunk_id"], page_content=row["text"],
                              metadata=row["metadata"]) for row in rows]
    path.write_bytes(pickle.dumps(chunks, protocol=4))


def read_pickle(path):
    with path.open("rb") as stream:
        chunks = HandoffUnpickler(stream).load()
    return [{"chunk_id": chunk.chunk_id, "text": chunk.page_content,
             "metadata": chunk.metadata} for chunk in chunks]


def load_handoff(root):
    """Require both Topic 3 manifests and both handoff formats to agree."""
    flat_rows = read_jsonl(root / LINEAGE[0][1])
    bridge = [{"chunk_id": row["chunk_id"], "text": row["text"],
               "metadata": {key: value for key, value in row.items() if key not in {"chunk_id", "text"}}}
              for row in flat_rows]
    rows = read_jsonl(root / HANDOFF)
    if not rows or rows != bridge or rows != read_pickle(root / HANDOFF_PKL):
        raise ValueError("Topic 3 bridge, JSONL and PKL must contain identical records in order.")

    sources = {}
    previous_output = None
    for manifest_path, output_path in LINEAGE:
        manifest = json.loads((root / manifest_path).read_text(encoding="utf-8"))
        output = (root / output_path).read_bytes()
        if previous_output is not None and previous_output != output:
            raise ValueError("Topic 3 prepared exports differ.")
        previous_output = output
        digest = sha256(output)
        by_source = defaultdict(list)
        for row in rows:
            by_source[row["metadata"]["source_id"]].append(row["chunk_id"])
        mappings = {}
        for record in manifest["records"]:
            source_id = record["source_id"]
            if (record["prepared_output"] != output_path or record["prepared_sha256"] != digest
                    or record["prepared_size_bytes"] != len(output)
                    or record["chunk_ids"] != by_source.get(source_id) or source_id in mappings):
                raise ValueError(f"Lineage mismatch in {manifest_path} for {source_id}.")
            mappings[source_id] = {key: value for key, value in record.items() if not key.startswith("prepared_")}
        if mappings.keys() != by_source.keys() or (sources and sources != mappings):
            raise ValueError(f"Source mappings disagree in {manifest_path}.")
        sources = mappings
    return rows, sources


def normalize(text):
    text = unicodedata.normalize("NFC", text).replace("\r\n", "\n").replace("\r", "\n")
    lines = [re.sub(r"[ \t]+", " ", line).strip() for line in text.split("\n")]
    return re.sub(r"\n{3,}", "\n\n", "\n".join(lines).strip())


def inspect_raw(archive, sources):
    """Independently extract the two authorized archive members without writing them."""
    units, profiles = {}, []
    if archive is None:
        return units, profiles
    with ZipFile(archive) as pack:
        for source_id, source in sources.items():
            member = source["source_filename"]
            raw = pack.read(member)
            if len(raw) != source["source_size_bytes"] or sha256(raw) != source["source_sha256"]:
                raise ValueError(f"Raw source fingerprint mismatch for {source_id}.")
            if member.endswith(".pdf"):
                pages = [page.extract_text() or "" for page in PdfReader(io.BytesIO(raw)).pages]
                extracted = "".join(pages)
                locations = [normalize(page) for page in pages]
                locator, encoding = "page", "PDF text layer"
                normalized_length = sum(map(len, locations))
            else:
                extracted = raw.decode("utf-8", errors="strict")
                normalized = normalize(extracted)
                locations = normalized.split("\n\n")
                locator, encoding = "section", "UTF-8 (strict)"
                normalized_length = len(normalized)
            for number, location_text in enumerate(locations, start=1):
                units[source_id, locator, number] = location_text
            profiles.append({"source_id": source_id, "raw_bytes": len(raw), "raw_sha256": sha256(raw),
                             "encoding": encoding, "extracted_characters": len(extracted),
                             "normalized_characters": normalized_length, "locator": locator,
                             "locations": len(locations), "blank_locations": sum(not item for item in locations)})
    return units, profiles


def build_inventory(rows, sources, units):
    ids = Counter(row.get("chunk_id") for row in rows)
    verified_sources = {key[0] for key in units}
    records = []
    for row in rows:
        text = row.get("text")
        text = text if isinstance(text, str) else ""
        meta = row.get("metadata") or {}
        source_id = meta.get("source_id")
        source = sources.get(source_id, {})
        page, section = meta.get("page"), meta.get("section")
        start, end = meta.get("char_start"), meta.get("char_end")
        locator = "page" if source.get("source_filename", "").endswith(".pdf") else "section"
        number, other = (page, section) if locator == "page" else (section, page)
        valid_span = type(start) is int and type(end) is int and 0 <= start < end and end - start == len(text)
        version = source.get("source_version", "")
        chunk_id = row.get("chunk_id")
        synthetic_heading = "synthetic" in (text.splitlines() or [""])[0].casefold()
        if source_id == "S01":
            group = "Handbook front matter" if synthetic_heading else "Handbook sections"
        elif source_id == "S02":
            group = "FAQ entries"
        else:
            group = source.get("topic", "Unknown source")
        records.append({
            "chunk_id": chunk_id, "source_id": source_id, "source_path": meta.get("source"),
            "document_id": meta.get("document_id"), "source_sha256": meta.get("source_sha256"),
            "page": page, "section": section, "char_start": start, "char_end": end,
            "characters": len(text), "version": version, "coverage_proxy": group,
            "nonempty_text": bool(text.strip()),
            "complete_metadata": bool(chunk_id) and METADATA <= meta.keys() and all(
                meta.get(key) not in (None, "") for key in METADATA - {"page", "section"}),
            "source_link": bool(source) and meta.get("source") == source.get("source_filename")
            and meta.get("document_id") == source.get("document_id")
            and meta.get("source_sha256") == source.get("source_sha256")
            and chunk_id in source.get("chunk_ids", []) and meta.get("processing") == "paragraph-aware",
            "valid_locator": type(number) is int and number >= 1 and other is None,
            "valid_span": valid_span,
            "chunk_length": len(text) <= MAX_CHUNK_CHARACTERS,
            "valid_encoding": unicodedata.is_normalized("NFC", text) and "\ufffd" not in text and all(
                unicodedata.category(char) != "Cc" or char in "\n\t" for char in text),
            "unique_id": ids[chunk_id] == 1,
            "raw_span_agrees": (valid_span and units.get((source_id, locator, number), "")[start:end] == text)
            if source_id in verified_sources else None,
            "regular_whitespace": bool(text.strip()) and normalize(text) == text.strip(),
            "no_demo_heading": not synthetic_heading,
            "dated_edition": bool(re.search(r"\b(?:19|20)\d{2}\b", version)),
        })
    return pd.DataFrame(records).astype({"page": "Int64", "section": "Int64", "raw_span_agrees": "boolean"})


def validate(inventory):
    active = [rule for rule in RULES if not inventory[rule].isna().all()]
    schema = pa.DataFrameSchema({
        name: pa.Column("boolean", pa.Check.eq(True), nullable=True) if name == "raw_span_agrees"
        else pa.Column(bool, pa.Check.eq(True)) for name in active
    }, strict=True)
    cases = []
    try:
        schema.validate(inventory[active], lazy=True)
    except pa.errors.SchemaErrors as error:
        for failure in error.failure_cases.itertuples(index=False):
            if failure.column not in RULES or failure.index is None:
                raise
            index = int(failure.index)
            _, severity, reason = RULES[failure.column]
            cases.append({"chunk_id": inventory.at[index, "chunk_id"],
                          "source_id": inventory.at[index, "source_id"], "rule": failure.column,
                          "severity": severity, "pandera_check": failure.check,
                          "observed": str(failure.failure_case), "rationale": reason})
    failures = pd.DataFrame(cases, columns=["chunk_id", "source_id", "rule", "severity",
                                           "pandera_check", "observed", "rationale"])
    counts = Counter(failures["rule"])
    details = [{"rule": name, "dimension": dimension, "severity": severity,
                "condition": "Diagnostic is True", "rationale": reason,
                "evaluated": int(inventory[name].count()),
                "flagged": counts[name] if name in active else None}
               for name, (dimension, severity, reason) in RULES.items()]
    return failures, details


def review_cases(failures, by_id, sources, units):
    records = []
    for event in failures.itertuples(index=False):
        row = by_id[event.chunk_id]
        meta = row.get("metadata") or {}
        locator = "page" if meta.get("page") is not None else "section"
        location = meta.get(locator)
        source_text = units.get((event.source_id, locator, location))
        locator_evidence = f"{event.source_id} {locator} {location}"
        line = ((row.get("text") or "").splitlines() or [""])[0]
        if event.severity == "error":
            original = json.dumps(row, ensure_ascii=False)
            issue = "The record failed a required validation check."
            classification = "Defect"
            action, decision = "Reconcile source or preparation before export.", "Hold"
            evidence = f"{locator_evidence}. Pandera {event.rule} reported {event.observed}."
        elif event.rule == "dated_edition":
            original = sources[event.source_id]["source_version"]
            issue = "The source version has no recorded year."
            classification = "Genuine metadata gap / warning"
            action, decision = "Leave edition unchanged. Require dated authority for policy use.", "Retain for coursework only"
            evidence = f"{locator_evidence}. Topic 3 records an undated copy."
            if source_text is not None:
                evidence += " The inspected FAQ section supplies no date."
        elif event.rule == "no_demo_heading":
            original = line
            issue = "A synthetic heading might be mistaken for study content."
            classification = "Valid exception / warning"
            action, decision = "Preserve the marker so synthetic provenance remains visible.", "Retain unchanged"
            confirmed = "Re-extracted source confirms the heading." if source_text and line in source_text else (
                "Prepared text carries the heading. Raw confirmation is unavailable for this run.")
            evidence = f"{locator_evidence}. {confirmed}"
        else:
            original = row.get("text")
            issue = event.rationale
            classification = "Uncertain extraction warning"
            action, decision = "Compare with the normalized source before altering content.", "Retain pending review"
            evidence = f"{locator_evidence}. Pandera {event.rule} reported {event.observed}."
        records.append({"chunk_id": event.chunk_id, "source_id": event.source_id, "rule": event.rule,
                        "original_value": original, "detected_issue": issue, "severity": event.severity,
                        "classification": classification, "corrective_action": action,
                        "final_decision": decision, "evidence": evidence})
    return pd.DataFrame(records, columns=["chunk_id", "source_id", "rule", "original_value", "detected_issue",
                                          "severity", "classification", "corrective_action", "final_decision", "evidence"])


def required_missing_counts(rows, sources):
    """Count missing required values separately from the unused PDF or TXT locator."""
    counts = dict.fromkeys(["text", "chunk_id", *sorted(METADATA - {"page", "section"}), "applicable_locator"], 0)
    for row in rows:
        meta = row.get("metadata") or {}
        values = {**meta, "text": row.get("text"), "chunk_id": row.get("chunk_id")}
        path = sources.get(meta.get("source_id"), {}).get("source_filename", "")
        values["applicable_locator"] = meta.get("page" if path.endswith(".pdf") else "section")
        for key in counts:
            value = values.get(key)
            counts[key] += value is None or (isinstance(value, str) and not value.strip())
    return counts


def duplicate_review(rows):
    """Group exact fingerprints after whitespace normalization without losing provenance."""
    groups = defaultdict(list)
    for row in rows:
        normalized = re.sub(r"\s+", " ", row["text"]).strip()
        groups[sha256(normalized.encode("utf-8"))].append(row)
    duplicate_rows = []
    for digest, group in groups.items():
        if len(group) < 2:
            continue
        for row in group:
            meta = row["metadata"]
            duplicate_rows.append({"normalized_sha256": digest, "chunk_id": row["chunk_id"],
                                   "source_id": meta["source_id"], "source": meta["source"],
                                   "page": meta["page"], "section": meta["section"],
                                   "disposition": "Retain pending source-aware review"})
    return pd.DataFrame(duplicate_rows, columns=["normalized_sha256", "chunk_id", "source_id", "source",
                                                   "page", "section", "disposition"]), len(groups)


def run_quality(root, archive=None):
    import matplotlib

    matplotlib.use("Agg")
    from matplotlib import pyplot as plt

    rows, sources = load_handoff(root)
    units, source_profile = inspect_raw(archive, sources)
    inventory = build_inventory(rows, sources, units)
    failures, rules = validate(inventory)
    reviews = review_cases(failures, {row["chunk_id"]: row for row in rows}, sources, units)
    duplicates, fingerprints = duplicate_review(rows)
    coverage = inventory["source_id"].value_counts().sort_index()
    proxy_counts = inventory["coverage_proxy"].value_counts().sort_index()
    tables = {"quality_inventory": inventory, "validation_failures": failures,
              "manual_review": reviews, "duplicate_review": duplicates}
    for name, frame in tables.items():
        frame.to_csv(root / f"docs/week4_{name}.csv", index=False, lineterminator="\n")
    if (failures["severity"] == "error").any():
        raise ValueError("Hard validation errors detected. Review the CSV before producing clean exports.")

    # The supplied fixture has no confirmed defects requiring a content edit.
    payload = b"".join((json.dumps(row, ensure_ascii=False, separators=(",", ":")) + "\n").encode("utf-8")
                       for row in rows)
    (root / CLEAN).write_bytes(payload)
    write_pickle(root / CLEAN_PKL, rows)
    clean = read_jsonl(root / CLEAN)
    if clean != rows or read_pickle(root / CLEAN_PKL) != clean:
        raise ValueError("Clean exports disagree with the reviewed corpus.")
    clean_failures, _ = validate(build_inventory(clean, sources, units))
    if not clean_failures.equals(failures):
        raise ValueError("Validation changed on the clean round trip.")

    fig, ax = plt.subplots(figsize=(6.4, 3.6), layout="constrained")
    labels = [f"{key}\n{Path(sources[key]['source_filename']).name}" for key in coverage.index]
    columns = ax.bar(labels, coverage.values, color="white", edgecolor="black", width=0.55)
    ax.bar_label(columns, [f"{count} of {len(rows)} ({count / len(rows):.1%})" for count in coverage], padding=4)
    ax.set(title="Coverage by source", ylabel="Prepared chunks", ylim=(0, max(coverage) + 2))
    ax.set_yticks(range(max(coverage) + 2))
    ax.spines[["top", "right"]].set_visible(False)
    fig.savefig(root / "docs/week4_coverage_by_source.png", dpi=160)
    plt.close(fig)
    hashed = [HANDOFF, HANDOFF_PKL, CLEAN, CLEAN_PKL, *(path for pair in LINEAGE for path in pair)]
    summary = {
        "records_before": len(rows), "records_after": len(clean), "changed_records": 0,
        "source_counts": coverage.to_dict(), "coverage_proxy_counts": proxy_counts.to_dict(),
        "locations": len({(row["metadata"]["source_id"], row["metadata"]["page"], row["metadata"]["section"])
                          for row in rows}),
        "min_characters": int(inventory["characters"].min()), "max_characters": int(inventory["characters"].max()),
        "distinct_normalized_fingerprints": fingerprints, "exact_duplicate_rows": len(duplicates),
        "hard_failures": int((failures["severity"] == "error").sum()),
        "soft_flag_events": len(failures), "flagged_records": int(failures["chunk_id"].nunique()), "rules": rules,
        "required_missing_counts": required_missing_counts(rows, sources),
        "raw_profiles": source_profile,
        "raw_spans_verified": int(inventory["raw_span_agrees"].sum()) if units else None,
        "source_archive_sha256": sha256(archive.read_bytes()) if archive else None,
        "sha256": {path: sha256((root / path).read_bytes()) for path in hashed},
        "source_to_chunk_ids": {source_id: source["chunk_ids"] for source_id, source in sources.items()},
        "quality_gate": "GO WITH CONDITIONS",
    }
    (root / "docs/week4_quality_summary.json").write_text(json.dumps(summary, indent=2) + "\n", encoding="utf-8", newline="\n")
    return summary, tables
