# StudyPilot AI Topic 3 Pipeline Decisions

SAIA3113 AI Engineering · Parts B and C · Pathway A — Documents

## 1. Source and architecture traceability

The pipeline expands A07 Active material, A08 Document processing and A09 Source passages. S01 is the course-supplied synthetic handbook PDF, and S02 is its companion UTF-8 FAQ. The inspection found one selectable PDF page and two TXT sections. The PDF uses `Section n:` headings without blank lines. The FAQ uses a blank line between its two question–answer blocks. Both inputs yielded readable text with zero replacement characters. [Topic 2 architecture](https://github.com/npz5868b-afk/studypilot-ai/blob/ec38bb8bd54d3146f80c4f558f19ebea33eebd1f/docs/week2_architecture_v1.png) · [Architecture decisions](https://github.com/npz5868b-afk/studypilot-ai/blob/ec38bb8bd54d3146f80c4f558f19ebea33eebd1f/docs/week2_architecture_decisions.md)

| Topic 2 ID | Pipeline decision | Later evaluation connection |
| --- | --- | --- |
| FR1 | Ingest only the explicit, fingerprinted PDF and TXT sources and fail with a reason on unsupported or unreadable input. | Supports input recovery cases in EC08. |
| FR2 | Keep one-based PDF page or TXT section locators with the document ID, chunk ID and normalized character span. | Supports location verification in EC01. |
| RAI2 | Verify that chunk text matches the referenced source span. Record source and output SHA-256 and each source's chunk IDs. | Supports citation inspection in EC04. |

[Topic 2 requirements](https://github.com/npz5868b-afk/studypilot-ai/blob/ec38bb8bd54d3146f80c4f558f19ebea33eebd1f/docs/week2_requirements.md) · [Evaluation criteria](https://github.com/npz5868b-afk/studypilot-ai/blob/ec38bb8bd54d3146f80c4f558f19ebea33eebd1f/docs/week2_evaluation_criteria.md)

## 2. Part B preparation and comparison

The two methods used identical normalized text, page and section boundaries, a 128-character limit and a 24-character overlap parameter. A chunk end inside a block is an exclusive end offset strictly between that block's start and end. A word cut occurs when the characters immediately before and after an internal end offset are both alphanumeric.

| Method | S01 chunks | S02 chunks | Total | Chunk ends inside a block | Chunk ends inside a word |
| --- | --- | --- | --- | --- | --- |
| Fixed character windows | 4 | 2 | 6 | 3 | 2 |
| Paragraph-aware chunks | 5 | 2 | 7 | 0 | 0 |

The fixed PDF window at offsets 104–232 begins at the end of the registration heading and ends inside the word `guidelines`. The paragraph-aware chunk at 82–170 keeps the entire registration heading and sentence together. Both methods keep the two short FAQ sections intact. The selected method produces one extra chunk and gives each handbook section a self-contained context. This comparison supports the preparation choice for these fixtures. Retrieval quality needs a separate evaluation.

The chosen pipeline applies NFC, normalizes line endings and trims or collapses spacing. It retains headings, teaching notices, questions and answers. PDF chunks follow page and section headings. TXT sections follow blank lines. Fixed windows with 24 characters of overlap apply inside a block longer than 128 characters. The actual selected blocks are at most 101 characters, so their overlaps are zero. Character spans have a zero-based inclusive start and exclusive end inside the normalized page or TXT section. The method is a simple layout heuristic whose boundaries may be less reliable on slides, tables or multilingual material with different heading conventions.

## 3. Part C batch ETL and stage contracts

Batch ETL fits a bounded, user-selected document. The pipeline normalizes and chunks text before writing a prepared file, then reads it back before recording lineage. Batch processing makes the source version and output easy to reproduce. It processes the selected set again when inputs change. StudyPilot's existing application retains session-local document handling. The lab writes its synthetic artefacts for coursework evidence.

![StudyPilot AI Topic 3 pipeline with the source, preparation, checks and lineage stages](week3_pipeline_diagram.png)

| Stage | Contract | Failure response |
| --- | --- | --- |
| Source and ingest | Two explicitly named course inputs. Relative paths, allowed formats, size and source hashes identify the selected bytes. | Stop on an absent, oversized, unsupported or changed input. |
| Inspect and extract | Read PDF metadata and selectable page text. Inspect TXT byte properties and decode as UTF-8. | Reject an unreadable or empty source and report its identifier. An unlocked PDF with selectable text is required. |
| Normalize and chunk | Preserve wording and meaningful boundaries. Attach the source identity, locator and normalized span to every chunk. | Reject invalid text or a size and overlap configuration that cannot form windows. |
| Validate | Verify non-empty chunks, coverage of non-whitespace text, valid span and source references, and unique chunk IDs and source spans. Count any repeated text at distinct locations. | Stop before export on bad metadata, duplicate IDs or source spans, or loss of source content. |
| Store | Write UTF-8 JSONL with LF line endings and read back the same records in order. | Reject missing, empty or changed output. |
| Record lineage | Link every source to its chunk IDs and the precise JSONL path. Verify source and output sizes and SHA-256. | Reject changed mappings, hashes, configuration or validation results. |

## 4. Observed outputs and limits

The separate Local Jupyter run completed nine code cells. The Part B export and the Part C V1 export each contain seven chunks from two sources and three locations. Both files are 3,145 bytes and byte-identical. The manifests verify the same sources and configuration and reference their respective output paths. A second Part C run in a separate output folder reproduced the input and output fingerprints, byte counts, records and source mapping. Each execution has its own UTC timestamp.

Classroom evidence uses synthetic English data. The raw course archive is held separately in authorised storage. This lab establishes the preparation and citation-location mechanics for these two files. Complex page layouts, OCR, multilingual retrieval quality and student learning outcomes require independent evaluation.

- [Executed notebook](../notebooks/week3_pipeline.ipynb)
- [Part B prepared JSONL](../data/processed/prepared_text.jsonl) and [lineage manifest](../data/week3_manifest.json)
- [Part C prepared JSONL](../data/pipeline_v1/documents/prepared_text.jsonl) and [pipeline manifest](../data/pipeline_v1/documents/pipeline_manifest.json)
