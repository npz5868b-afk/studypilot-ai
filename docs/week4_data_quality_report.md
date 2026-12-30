# Data Quality, Bias, and Responsible Data Report — StudyPilot AI

SAIA3113 AI Engineering · Topic 4 · Pathway A — Documents

**Evidence basis.** The final Topic 3 Part A and Part B packages contain two course-supplied synthetic English documents: `student_handbook_demo.pdf` (S01) and `faq_demo.txt` (S02). The prepared JSONL contains 7 chunks; the original JSONL SHA-256 is `73c64f4979eb535b030dffa74a837e0702954ae154261af9424de954d8d27f62`. The Topic 3 manifest records 2 sources, 3 locations, 7 chunks, 0 repeated text rows and a maximum chunk length of 101 characters. This is a small classroom fixture, not a representative set of real student lecture materials.

## 1. Data Quality Scorecard

| Dimension | Rating | Evidence | Action / limitation |
|---|---:|---|---|
| Completeness | 4 | All 7 chunks contain text, source ID/path, source fingerprint, character offsets and one page/section locator. | Preserve required metadata and validate other file types separately. |
| Consistency | 4 | JSONL and PKL agree on all 7 IDs, text values and metadata; PDF uses page and TXT uses section. | Keep the conversion contract and pair check. |
| Accuracy | N.V. | Topic 3 manifests preserve hashes and span lineage, but the final ZIP lacks raw PDF/TXT bytes for independent re-extraction here. Traceability is not factual authority. | Re-check spans against authorised raw files; verify institutional claims independently. |
| Timeliness | N.V. | S01 is a “2026 Demo Edition”; S02 is undated. Neither is current authoritative university policy. | Keep version status visible; do not use the FAQ as current advice. |
| Uniqueness | 5 | Whitespace-normalised SHA-256 found 0 exact duplicate groups among 7 chunks. | Near-duplicates, paraphrases and contradictory versions remain out of scope. |

Ratings describe observable corpus properties, not system accuracy or fairness.

## 2. Validation and Data-Defect Findings

Seven records were checked. Five hard structural rules covered non-empty text, source provenance, exactly one valid page/section locator, valid 64-character source fingerprint and positive character span. Each had **0 failures / 7 records (0%)**. The corruption/noise scan found 0 NUL/replacement characters and 0 excessive repeated-whitespace cases.

| Rule | Records | Failures | Rate |
|---|---:|---:|---:|
| Non-empty text | 7 | 0 | 0% |
| Source provenance | 7 | 0 | 0% |
| Valid page/section locator | 7 | 0 | 0% |
| Valid SHA-256 | 7 | 0 | 0% |
| Valid character span | 7 | 0 | 0% |
| Corruption/noise scan | 7 | 0 | 0% |

Three manual warnings were retained: synthetic handbook content; an undated FAQ; and an FAQ answer whose institutional authority is not independently established. They are recorded in `week4_manual_review.csv`, not treated as structural failures. The notebook includes a Pandera schema and automatically installs Pandera in Colab. This offline build runtime could not access the package index, so the saved local execution used deterministic fallback checks. **Run the notebook in Colab to capture actual Pandera execution evidence before calling the lab fully verified.** No missing, corrupted or noisy text defect was observed in these seven records; that does not guarantee future uploads are defect-free.

## 3. Duplicate and Anomaly Findings

Whitespace-normalised exact-text hashing found 0 duplicate records and 7 unique chunks. The duplicate CSV contains its header and no data rows. This does not detect paraphrases, semantic duplicates, contradictory versions or overlapping passages. No chunk was removed; the clean JSONL and PKL preserve all 7 records and provenance.

## 4. Representation, Coverage, and Bias Assessment

| Required area | Expected evidence | Actual evidence | Potential gap |
|---|---|---|---|
| Traceability (FR2) | Source and page/section for every passage | 7/7 records have a source and locator | Raw source bytes are not in the final Part B ZIP for independent re-extraction. |
| Language coverage | English, simplified Chinese and Bahasa Melayu examples | English only; 2 synthetic sources | Chinese/Malay coverage and language parity cannot be assessed. |
| Study-topic coverage | Topics from active learner documents | Registration, attendance, graduation, academic support and FAQ examples | Cannot represent the breadth of real UTM lecture material. |
| Current applicability | Identifiable current sources for time-sensitive claims | Demo edition and undated synthetic FAQ | Not suitable evidence for current university policy. |

Source distribution is 5/7 (71.43%) for S01 and 2/7 (28.57%) for S02. Unequal counts are descriptive and do not prove unfairness or inadequate coverage.

**Risk 1 — Representation/source-selection.** Two synthetic English documents → English-only corpus → no tested Chinese/Malay source examples or real lecture-note diversity → learners using other languages or layouts may receive weaker evidence. Mitigation: add authorised matched-language and varied-layout fixtures; test matched retrieval under EC01/EC02.

**Risk 2 — Timeliness/historical context.** S02 has no date and S01 is a demo edition → currency is uncertain → retrieval may present a classroom example as current advice. Mitigation: require version/date and authority metadata; abstain on current-policy questions without verified sources; test RAI2/RAI3 and EC04/EC05.

**Risk 3 — Measurement/chunking proxy.** Paragraph-aware chunking and document length influence counts → chunk percentages may be mistaken for topic coverage → reviewers may draw misleading conclusions. Mitigation: inspect full sections and topic evidence; do not equate chunk share with fairness.

These are data-level risks, not measured downstream unfairness. System-level effects require later testing, including Topic 8.

## 5. Privacy, Consent, Rights/Access, and Governance

| Question | Evidence/status | Action |
|---|---|---|
| Owner/version/provenance | Course-supplied synthetic pack; S01 demo edition; S02 undated; hashes recorded | Student maintains source register; S02 date remains N.V. |
| Rights/access | Inventory records classroom practice and authorised local storage; broader redistribution rights are not established | Keep within coursework scope; verify before external redistribution. |
| Personal/sensitive data | No apparent personal identifiers in the 7 chunks | Re-check future user uploads; do not generalise this finding. |
| Consent | No participant data in this synthetic fixture; consent N/A | Obtain consent if later evaluation collects participant data. |
| Update/retention/removal | S02 lacks version date; coursework exports are retained in repo | Student maintains versions and defines replacement/expiry rules for future authoritative sources. |

“Course-supplied” is not treated as proof of public-domain redistribution rights. Rights beyond classroom use remain to be verified.

## 6. Mitigation Plan and Residual Risk

| Issue | Evidence | Action | Owner / timing | Residual risk |
|---|---|---|---|---|
| English-only synthetic corpus | 2 sources, 7 chunks | Add authorised matched-language and varied-document fixtures before multilingual claims | Student, before language evaluation | Small sample may remain unrepresentative |
| Undated FAQ | S02 version is undated | Keep N.V.; do not use as current policy | Student, before downstream policy use | Original date may remain unavailable |
| Independent span recheck | Raw source bytes absent from Part B ZIP | Re-run against authorised raw archive if available | Student, before accuracy claim | Manifest is not a substitute for reinspection |
| Chunk-count proxy | 5 vs 2 chunks | Pair counts with topic/source inspection | Student, during coverage work | Semantic coverage needs labelled review |
| Redistribution rights | Rights beyond classroom use unverified | Verify before external publication | Student, before redistribution | Permission may remain N.V. |

## 7. Impact on Topic 2 Requirements / Evaluation Criteria

- **FR2 / EC01:** Missing or incorrect locators prevent students reaching supporting material. Current records pass the structural locator check; relevance is not measured here.
- **RAI2 / EC04:** IDs, hashes and spans support provenance checks but do not prove factual entailment. FAQ authority remains N.V.
- **FR6 / EC02 / RAI4:** English-only data cannot demonstrate equivalent Chinese and Malay support.
- **FR7 / RAI3 / EC05:** Undated/non-authoritative content increases the need to abstain on current-policy questions.
- **NFR3 / EC08:** Invalid-upload recovery is a separate application test and is not measured by this corpus audit.

Topic 4 checks data readiness; it does not replace retrieval, correctness, usability, privacy or latency evaluation.

## 8. Topic 4 Quality Gate Decision

**GO WITH CONDITIONS — for local coursework pipeline development only.**

1. Preserve source IDs, hashes, versions and page/section locators downstream.
2. Treat S01/S02 as synthetic fixtures, not authoritative university guidance.
3. Keep S02 currency and institutional correctness as N.V.; abstain on current-policy claims without an authoritative source.
4. Do not claim multilingual coverage or fairness from this English-only two-source corpus.
5. Verify rights before redistributing raw sources and re-check spans when authorised raw files are available.

The corpus is structurally consistent enough for coursework development, but it is not evidence of real-world advising quality, multilingual quality or deployment readiness.
