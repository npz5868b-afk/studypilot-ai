# Data Quality, Bias, and Responsible Data Report — StudyPilot AI

SAIA3113 AI Engineering · Topic 4 · Pathway A — Documents

The corpus consists of two synthetic English classroom documents from the SAIA3113 Topic 3 dummy dataset pack. S01 is `student_handbook_demo.pdf`, a one-page 2026 demo edition. S02 is `faq_demo.txt`, an undated UTF-8 FAQ with two sections. The original Part B and V1 prepared exports are byte-identical. Both manifests and the JSONL and PKL handoff were verified before validation. No student-uploaded materials or learning outcomes were used.

## 1. Data Quality Scorecard

| Dimension | Rating (1–5 / N.V.) | Evidence | Action or limitation |
|---|---:|---|---|
| Completeness | 5 | All 7 records contain text, an ID, required source metadata, offsets and a locator. | Keep these fields mandatory for later uploads. |
| Consistency | 5 | All 7 JSONL and PKL records match. All locators follow the PDF page or TXT section convention, and the whitespace check found no anomalies. | Maintain the same pairing and location contract. |
| Accuracy | 5 for source fidelity | Both original source hashes matched and 7/7 chunks matched their re-extracted normalized spans. | Institutional correctness is N.V. and would require independent authoritative evidence. |
| Timeliness | N.V. | S01 is the 2026 demo edition and S02 has no verified date. | Record the version and check the responsible authority before relying on current policy. |
| Uniqueness | 5 for exact matching | All 7 IDs and all 7 whitespace-normalized text fingerprints are distinct. | Semantic duplication, overlap and contradictory versions require separate review. |

A rating of 5 means every record met the stated fixture check. N.V. means Not Verified. These ratings describe this corpus and the named checks.

## 2. Validation and Data-Defect Findings

The saved Local Jupyter run used Python 3.12.14 and Pandera 0.31.0 with lazy validation. The denominator is seven records for each rule. `week4_quality_inventory.csv` records per-chunk metadata and diagnostic values. `week4_validation_failures.csv` contains the individual Pandera events, `week4_manual_review.csv` records their case decisions, and `week4_quality_summary.json` holds denominators and hashes.

| Quality concern | Pass condition and rationale | Flagged | Disposition |
|---|---|---:|---|
| Completeness | Each chunk has nonblank text to retrieve. | 0/7 (0%) | Hard fail |
| Completeness | The chunk ID and required metadata are present for citations and review. | 0/7 (0%) | Hard fail |
| Accuracy | Source ID, document ID, file, digest, preparation method and chunk mapping agree with lineage. | 0/7 (0%) | Hard fail |
| Consistency | PDF has a positive page and TXT a positive section. Only the applicable locator is set. | 0/7 (0%) | Hard fail |
| Accuracy | Start and end are nonnegative ordered offsets and their difference is the length of the chunk. | 0/7 (0%) | Hard fail |
| Accuracy | Text is NFC and free of replacement characters and unexpected controls. | 0/7 (0%) | Hard fail |
| Uniqueness | Every ID occurs once, preserving citation identity. | 0/7 (0%) | Hard fail |
| Accuracy | Each chunk equals its normalized raw span after source SHA-256 and size verification. | 0/7 (0%) | Hard fail when raw archive is available |
| Consistency | Spacing agrees with the Topic 3 normalizer. Unexpected whitespace can indicate extraction noise. | 0/7 (0%) | Warning |
| Accuracy and context | The first line has no synthetic marker. A marker may be legitimate context requiring review. | 2/7 (28.57%) | Manual review |
| Timeliness | A year is present in the recorded edition label. This screens for missing date evidence. | 2/7 (28.57%) | Manual review |

The run found no missing required values, corruption, whitespace noise or inconsistent locators. Two rows carry an undated source label. Their currency is uncertain, with no basis to classify them as stale. Four review events cover three unique chunks. The S01 front matter is a valid exception and was retained. S02 section 1 is labelled synthetic and undated, while S02 section 2 contains a complete short answer from the same undated source. Both were retained for a synthetic trial only. The PDF yielded 426 extracted characters and 425 after normalization. Strict UTF-8 decoding yielded 171 TXT characters and 170 after normalization. No blank source location was found.

## 3. Duplicate and Anomaly Findings

SHA-256 on text with collapsed whitespace found seven distinct fingerprints and zero exact duplicate rows. The duplicate review CSV has a header and no cases. If identical passages arise later, each source and locator will be reviewed before any removal so valid citations are retained. The prepared spans contain 67–101 characters. The 67-character FAQ excerpt contains a question and its answer. No arbitrary minimum length was used. No contradiction was apparent within these two classroom texts. Neither semantic similarity nor contradictions were tested exhaustively.

There were seven chunks before and after review, zero records changed and zero records removed. The clean JSONL and PKL were read back, aligned in order and revalidated. Source IDs, hashes and all three distinct locations remain available. Both Topic 3 manifests still point to their original exports. The two clean files and the handoff files have individual SHA-256 values in `week4_quality_summary.json`.

## 4. Representation, Coverage, and Bias Assessment

For controlled development the corpus should exercise a traceable passage from each available format. For actual StudyPilot use it needs relevant authorised learning materials across the learner’s topics and the three supported retrieval languages. Policy-sensitive queries also need a current authoritative source.

| Required area | Expected evidence | Actual evidence and gap |
|---|---|---|
| Source and location | PDF page and TXT section traceable to the source | 7/7 verified, across one PDF page and two TXT sections. |
| Language coverage | English, Simplified Chinese and Bahasa Melayu learning materials | Two synthetic English sources. Chinese and Malay have no examples in this corpus. |
| Learning-topic coverage | Varied topics and structures from authorised student materials | Handbook and FAQ examples about registration, attendance, graduation and academic support. These are fixture topics. |
| Current applicability | Identifiable and current sources for time-sensitive claims | One demo edition and one undated FAQ. Current applicability is N.V. |

S01 contributes 5/7 chunks (71.43%) and S02 contributes 2/7 (28.57%), as shown in `week4_coverage_by_source.png`. A structural proxy yields one handbook front-matter chunk, four handbook section chunks and two FAQ entry chunks. Different document lengths and paragraph boundaries affect these counts. Chinese and Malay materials, and actual lecture layouts and topics, are the least supported parts of the scope.

**Representation risk.** Selecting two English synthetic sources gives the prepared corpus no Chinese or Malay passages and few real layouts. Retrieval could produce fewer relevant excerpts for affected learners, and generation could withhold more often or make weaker claims. The project maintainer should add authorised, matched-language sources and evaluate per-language retrieval and evidence-view correctness in Topic 8 using EC01/EC02.

**Timeliness risk.** The demo edition and undated FAQ retain their status through preparation. High ranking could put uncertain graduation material in a response, which could be repeated as current advice. The project maintainer should gate current-policy queries on verified dated authority. Topic 8 should check abstention and citation support on labelled unsupported and policy-sensitive cases under EC04/EC05.

**Measurement risk.** Paragraph-based segmentation produces more S01 chunks. A ranking with more candidate passages from the PDF may overrepresent that source, and a generation stage might repeat it. The project maintainer should track distinct locations and reviewed topics alongside chunk share. Topic 8 should compare ranked source variety and correct citations against labelled queries. These are possible effects, with no measured user or generation outcomes in Topic 4.

## 5. Privacy, Consent, Rights/Access, and Data Governance

| Question | Evidence and status | Required action and owner |
|---|---|---|
| Source ownership, edition and provenance | Course-supplied classroom fixtures. S01 identifies a teaching team and demo edition. S02 has no recorded owner or date. Source hashes and paths are recorded. Exact rights holder for wider redistribution is N.V. | Project maintainer records source and approval details before changing access. |
| Rights and access | Classroom practice is the recorded purpose. Wider sharing permission remains to be verified. | Keep the raw archive in authorised storage. Restrict derived evidence to private coursework and verify rights before broader distribution. |
| Personal or sensitive data | The reviewed synthetic records contain no apparent participant or student identifiers. | For real uploads, restrict access, check data minimisation and exclude disallowed identifiers before indexing. |
| Collection and consent | Consent is N/A for synthetic material without participants. | Confirm permission to process real learning materials and document voluntary participant consent if later evaluation collects participant data. |
| Updates, retention and removal | Demo and undated versions remain visible. Current artefacts preserve previous lineage. | Maintainer records new hashes and editions, marks superseded records, and removes withdrawn input and derived index entries when permission ends. Keep coursework evidence only for its authorised retention period. |
| External handling | This audit performs local extraction without a model API. | Maintainer keeps private uploads local under RAI1 and evaluates transfer and deletion separately under EC06. |

## 6. Mitigation Plan and Residual Risk

| Issue | Evidence | Action | Owner and timing | Residual risk |
|---|---|---|---|---|
| English-only synthetic corpus | Two sources and seven chunks | Add authorised multilingual and varied-layout fixtures. | Project maintainer, before Topic 8 language evaluation | A small evaluation set may still underrepresent learners. |
| Undated FAQ and demo policy content | Two S02 chunks flagged for an undated edition | Keep version visible and withhold policy advice without verified current evidence. | Project maintainer, before any policy use | The original FAQ date may remain unknown. |
| Chunk-count proxy | Five PDF chunks and two FAQ chunks | Add labelled topic and location coverage checks. | Project maintainer, before interpreting retrieval coverage | Labels may omit emerging student topics. |
| Private or unauthorised material | Only restricted classroom provenance is recorded | Check rights and permission before new use. Verify local handling and deletion. | Project maintainer, before bringing in real materials or changing distribution | Permissions can change. |

## 7. Impact on Topic 2 Requirements / Evaluation Criteria

- **FR2 / EC01:** Verified locators make source checking possible. The ≥90% top-three location hit target requires labelled retrieval tests.
- **RAI2 / EC04:** Verified spans help check citations. The targets of 100% citation presence and ≥95% full claim support still require reviewing emitted outputs.
- **FR6 / EC02 / RAI4:** The corpus is English only. It cannot test the ≥85% correctness or ≤20 percentage-point language-gap targets. Evidence-view and future multilingual generation are distinct evaluation stages. The current optional draft is English only.
- **FR7 / RAI3 / EC05:** Demo and undated content motivate testing the ≥95% withholding and redirection target on unsupported questions.
- **RAI1 / EC06:** Synthetic data and a local audit do not establish application compliance with the zero-transfer and zero-retention-failure targets.

## 8. Topic 4 Quality Gate Decision

**GO WITH CONDITIONS** for controlled coursework development with the reviewed pair `data/prepared_chunks_clean.jsonl` and `data/chunks_clean.pkl`. All seven records passed the structural and source-fidelity checks. The project maintainer retains provenance and the synthetic label, restricts access, keeps FAQ currency and institutional authority as N.V., and adds authorised broader evidence before evaluating that scope. Topic 8 coverage, retrieval, grounding, abstention and privacy evidence is required before making claims about those outcomes.
