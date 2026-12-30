# Data Quality, Bias, and Responsible Data Report — StudyPilot AI

SAIA3113 AI Engineering · Topic 4 · Pathway A — Documents

The corpus consists of two synthetic English classroom documents from the SAIA3113 Topic 3 dummy dataset pack. S01 is `student_handbook_demo.pdf`, a one-page 2026 demo edition. S02 is `faq_demo.txt`, an undated UTF-8 FAQ with two sections. The original Part B and V1 prepared exports are byte-identical. Both manifests and the JSONL and PKL handoff were verified before validation. No student-uploaded materials or learning outcomes were used.

The two local copies of the dummy pack have the same SHA-256 and contain only these two Pathway A files. The final Topic 3 submission archives corroborate the selected sources and prepared JSONL. A separate expansion uses one previously documented page from each registered IES guide, adding published English study material within the scope. The complete guides exceed the prototype's 50-page upload limit. The other pathways, app demonstration notes and private student materials were excluded. The assessed clean pair continues to use the Topic 3 inputs.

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

The saved Local Jupyter run used Python 3.12.14 and Pandera 0.31.0 with lazy validation. Each of the 12 rules ran on seven baseline records and 76 comparison records. `week4_quality_inventory.csv` records baseline metadata and diagnostics. `week4_validation_failures.csv` contains individual baseline Pandera events, and `week4_manual_review.csv` records each original value, decision and evidence. `week4_quality_summary.json` holds baseline counts and hashes. `data/week4_manifest.json` records the comparison rules, source-to-chunk mapping, fingerprints and output paths.

| Quality concern | Pass condition and rationale | Flagged | Disposition |
|---|---|---:|---|
| Completeness | Each chunk has nonblank text to retrieve. | 0/7 (0%) | Hard fail |
| Completeness | The chunk ID and required metadata are present for citations and review. | 0/7 (0%) | Hard fail |
| Accuracy | Source ID, document ID, file, digest, preparation method and chunk mapping agree with lineage. | 0/7 (0%) | Hard fail |
| Consistency | PDF has a positive page and TXT a positive section. Only the applicable locator is set. | 0/7 (0%) | Hard fail |
| Accuracy | Start and end are nonnegative ordered offsets and their difference is the length of the chunk. | 0/7 (0%) | Hard fail |
| Consistency | Each chunk meets the original limit of 128 characters. | 0/7 (0%) | Hard fail |
| Accuracy | Text is NFC and free of replacement characters and unexpected controls. | 0/7 (0%) | Hard fail |
| Uniqueness | Every ID occurs once, preserving citation identity. | 0/7 (0%) | Hard fail |
| Accuracy | Each chunk equals its normalized raw span after source SHA-256 and size verification. | 0/7 (0%) | Hard fail when raw archive is available |
| Consistency | Internal spacing agrees with the Topic 3 normalizer. Window edges can land on whitespace. | 0/7 (0%) | Warning |
| Accuracy and context | The first line has no synthetic marker. A marker may be legitimate context requiring review. | 2/7 (28.57%) | Manual review |
| Timeliness | A year is present in the recorded edition label. This screens for missing date evidence. | 2/7 (28.57%) | Manual review |

The baseline profiling found no missing required values, invalid locators, replacement characters or whitespace warnings. Nulls in the non-applicable page or section field are expected. The four Pandera flags cover three chunks. Two synthetic headings are valid exceptions and were kept to identify the data as synthetic. The two undated flags are genuine metadata warnings on the same source, S02. The missing date does not establish staleness. Both FAQ chunks were kept for coursework. The PDF yielded 426 extracted characters and 425 after normalization. Strict UTF-8 decoding yielded 171 TXT characters and 170 after normalization. No blank source location was found.

The expanded corpus also had no missing required values or hard Pandera failures. The same four events fired again, with no additional schema flags. A separate visual spot check found one extraction defect in `doc-badee840f4d91ef1-0005`. The rendered P02 page says “Specifically” while its extracted text reads “Specifcally”. The comparison review records both values. The span stays intact as evidence. P02 requires verified re-extraction before being indexed. Exact source-span agreement validates the extracted representation and does not catch this missing glyph.

## 3. Duplicate and Anomaly Findings

SHA-256 on text with collapsed whitespace found zero exact duplicate rows in both corpora. A near-duplicate screen checked 21 eligible baseline pairs and 2,850 eligible comparison pairs. It excluded exact pairs and required at least three distinct case-folded word trigrams per chunk, at least three shared trigrams, and Jaccard similarity of at least 0.80. Neither corpus produced a candidate. The screen addresses lexical similarity and can miss paraphrases or contradictions. The audit CSVs retain their headers and contain no duplicate cases. The baseline spans contain 67–101 characters. The 67-character FAQ excerpt contains a full question and answer. No arbitrary minimum length was used.

There were seven baseline chunks before and after review, zero records changed and zero records removed. The clean JSONL and PKL were read back, aligned in order and revalidated. Both Topic 3 manifests still point to their original exports. The two clean files retain their previous SHA-256 values. The expanded JSONL is a separate export spanning four sources and five original locations. It preserves normalized, half-open character offsets and uses the same paragraph boundaries and 128-character windows with 24-character overlap as Topic 3. The cohort includes 39 window ends inside words on the guide pages (19 in P01 and 20 in P02). This documents a limitation of fixed widths inside long paragraphs for later evidence retrieval.

## 4. Representation, Coverage, and Bias Assessment

For controlled development the corpus should exercise a traceable passage from each available format. For actual StudyPilot use it needs relevant authorised learning materials across the learner’s topics and the three supported retrieval languages. Policy-sensitive queries also need a current authoritative source.

| Required area | Expected evidence | Actual evidence and gap |
|---|---|---|
| Source and location | PDF page and TXT section traceable to the source | 7/7 verified, across one PDF page and two TXT sections. |
| Language coverage | English, Simplified Chinese and Bahasa Melayu learning materials | Two synthetic English sources. Chinese and Malay have no examples in this corpus. |
| Learning-topic coverage | Varied topics and structures from authorised student materials | Handbook and FAQ examples about registration, attendance, graduation and academic support. These are fixture topics. |
| Current applicability | Identifiable and current sources for time-sensitive claims | One demo edition and one undated FAQ. Current applicability is N.V. |

S01 contributes 5/7 chunks (71.43%) and S02 contributes 2/7 (28.57%), as shown in `week4_coverage_by_source.png`. A structural proxy yields one handbook front-matter chunk, four handbook section chunks and two FAQ entry chunks. Different document lengths and paragraph boundaries affect these counts. Chinese and Malay materials, and actual lecture layouts and topics, are the least supported parts of the scope.

| Evidence | Topic 3 baseline | Expanded comparison |
|---|---:|---:|
| Documents / original locations | 2 / 3 | 4 / 5 |
| Chunks / raw spans verified | 7 / 7 | 76 / 76 |
| English / Simplified Chinese / Bahasa Melayu chunks | 7 / 0 / 0 | 76 / 0 / 0 |
| Hard Pandera failures / Pandera review events | 0 / 4 | 0 / 4 |
| Additional confirmed visual extraction defects | 0 observed | 1 observed |

`week4_coverage_comparison.png` shows that the expansion adds 33 P01 chunks on study strategies and learning design and 36 P02 chunks on technology-supported feedback. Those source-level topic labels describe the selected pages, rather than counting distinct topics per chunk. The guide pages make up 69 of 76 chunks (90.79%), so the comparison broadens topic coverage while concentrating the candidate passages in two PDF locations. There are still no multilingual examples, current UTM policy sources or student lecture materials.

**Representation risk.** Selecting two English synthetic sources gives the prepared corpus no Chinese or Malay passages and few real layouts. Retrieval could produce fewer relevant excerpts for affected learners, and generation could withhold more often or make weaker claims. The project maintainer should add authorised, matched-language sources and evaluate per-language retrieval and evidence-view correctness in Topic 8 using EC01/EC02.

**Timeliness risk.** The demo edition and undated FAQ retain their status through preparation. High ranking could put uncertain graduation material in a response, which could be repeated as current advice. The project maintainer should gate current-policy queries on verified dated authority. Topic 8 should check abstention and citation support on labelled unsupported and policy-sensitive cases under EC04/EC05.

**Measurement risk.** Paragraph-based segmentation produces more S01 chunks. A ranking with more candidate passages from the PDF may overrepresent that source, and a generation stage might repeat it. The project maintainer should track distinct locations and reviewed topics alongside chunk share. Topic 8 should compare ranked source variety and correct citations against labelled queries. These are possible effects, with no measured user or generation outcomes in Topic 4.

## 5. Privacy, Consent, Rights/Access, and Data Governance

| Question | Evidence and status | Required action and owner |
|---|---|---|
| Source ownership, edition and provenance | Course-supplied classroom fixtures. S01 identifies a teaching team and demo edition. S02 has no recorded owner or date. Source hashes and paths are recorded. Exact rights holder for wider redistribution is N.V. | Project maintainer records source and approval details before changing access. |
| Rights and access | Classroom practice is the recorded purpose. Wider sharing permission remains to be verified. | Keep the raw archive in authorised storage. Restrict derived evidence to private coursework and verify rights before broader distribution. |
| Comparison source rights | The publisher notices on PDF page 3 state that the two IES reports are public-domain reports. The pre-existing StudyPilot PDF copies and reproduced excerpts retain source identity and citation. | Maintain the publisher credit and original page locations. Keep the classroom archive separate under its own access conditions. |
| Personal or sensitive data | The reviewed synthetic records contain no apparent participant or student identifiers. | For real uploads, restrict access, check data minimisation and exclude disallowed identifiers before indexing. |
| Collection and consent | Consent is N/A for synthetic material without participants. | Confirm permission to process real learning materials and document voluntary participant consent if later evaluation collects participant data. |
| Updates, retention and removal | Demo and undated versions remain visible. Current artefacts preserve previous lineage. | Maintainer records new hashes and editions, marks superseded records, and removes withdrawn input and derived index entries when permission ends. Keep coursework evidence only for its authorised retention period. |
| External handling | The saved audit performed local extraction without a model API. No participant records were collected from the source PDFs. | Maintainer keeps private uploads local under RAI1 and evaluates transfer and deletion separately under EC06. Upload the optional classroom archive to a hosted runtime only when authorised. |

P01 is Pashler et al. (2007), *Organizing Instruction and Study to Improve Student Learning*, NCER 2007-2004, PDF page 15 (printed page 4). P02 is Dabbagh et al. (2019), *Using Technology to Support Postsecondary Student Learning*, WWC 20090001, PDF page 43 (printed page 38). Both are Institute of Education Sciences practice guides. [P01 publisher record](https://ies.ed.gov/ncee/wwc/practiceguide/1) · [P02 publisher record](https://ies.ed.gov/ncee/wwc/PracticeGuide/25)

## 6. Mitigation Plan and Residual Risk

| Issue | Evidence | Action | Owner and timing | Residual risk |
|---|---|---|---|---|
| English-only synthetic corpus | Two sources and seven chunks | Add authorised multilingual and varied-layout fixtures. | Project maintainer, before Topic 8 language evaluation | A small evaluation set may still underrepresent learners. |
| Undated FAQ and demo policy content | Two S02 chunks flagged for an undated edition | Keep version visible and withhold policy advice without verified current evidence. | Project maintainer, before any policy use | The original FAQ date may remain unknown. |
| Chunk-count proxy | Five PDF chunks and two FAQ chunks | Add labelled topic and location coverage checks. | Project maintainer, before interpreting retrieval coverage | Labels may omit emerging student topics. |
| Layout and extraction | Two-column pages, 39 window ends inside words and one visually confirmed missing letter | Keep the page sample auditable. Use layout-aware re-extraction and compare against rendered pages before authorising guide text for retrieval. | Project maintainer, before indexing any guide pages | Correcting the observed word does not verify all extraction or reading order. |
| Private or unauthorised material | Only restricted classroom provenance is recorded | Check rights and permission before new use. Verify local handling and deletion. | Project maintainer, before bringing in real materials or changing distribution | Permissions can change. |

## 7. Impact on Topic 2 Requirements / Evaluation Criteria

- **FR2 / EC01:** Verified locators make source checking possible. The ≥90% top-three location hit target requires labelled retrieval tests.
- **RAI2 / EC04:** Verified spans help check citations. The targets of 100% citation presence and ≥95% full claim support still require reviewing emitted outputs.
- **FR6 / EC02 / RAI4:** The corpus is English only. It cannot test the ≥85% correctness or ≤20 percentage-point language-gap targets. Evidence-view and future multilingual generation are distinct evaluation stages. The current optional draft is English only.
- **FR7 / RAI3 / EC05:** Demo and undated content motivate testing the ≥95% withholding and redirection target on unsupported questions.
- **RAI1 / EC06:** Synthetic data and a local audit do not establish application compliance with the zero-transfer and zero-retention-failure targets.

## 8. Topic 4 Quality Gate Decision

**GO WITH CONDITIONS** for controlled coursework development with the reviewed pair `data/prepared_chunks_clean.jsonl` and `data/chunks_clean.pkl`. All seven records passed the structural and source-fidelity checks. The project maintainer retains provenance and the synthetic label, restricts access, keeps FAQ currency and institutional authority as N.V., and adds authorised broader evidence before evaluating that scope. Topic 8 coverage, retrieval, grounding, abstention and privacy evidence is required before making claims about those outcomes.

The expanded 76-chunk export is an audit comparison only and stays outside the Topic 7 input. Its source hashes, locators and spans are reproducible. The manually confirmed extraction defect and the word splits warrant further preparation before use in retrieval.
