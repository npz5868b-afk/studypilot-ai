# StudyPilot AI Topic 7 V2 report

**SAIA3113 AI Engineering · 30 December 2026 · V2 retrieval 2.0.0**

StudyPilot AI uses hybrid retrieval in the real study workflow. In the matched synthetic run, the original lexical workflow scored 9/10 and the hybrid workflow scored 10/10 with the same Topic 6 generation model, prompt and output controls. The improvement was one previously missed multi-passage answer. Hybrid retrieval took longer. The results support further controlled development.

## A1 Design

| Design element | Decision |
| --- | --- |
| V1 limitation | The original TF-IDF cosine ranker in `src/study.py` relies on shared words, numbers and Chinese token fragments. A learner's paraphrase can miss evidence or only recover part of a multi-part answer. This affects FR2, FR3 and EC01. |
| Enhancement | Combine unchanged lexical scoring with Qwen3-Embedding-0.6B cosine search using reciprocal rank fusion. Preserve the existing passage and citation contract. |
| Engineering rationale | The index contains at most 180 passages from one active upload. In-memory ranking is sufficient and avoids embedding-store persistence, a separate service, or agent state. The embedder is a distinct local model and adds CPU work and memory. |
| Integration point | After upload validation and extraction and before the source view and existing optional draft. The guardrails are the existing Topic 6 controls plus a V2 pre-embedding check and a document-level review path. |
| Controlled criteria | Improve top-three retrieval coverage on separate development labels while retaining abstention on the three negative queries. Preserve exact citations, satisfy the frozen ten-item rubric, pass the original security suite and retain lexical results while the embedder is unavailable. Treat EC01 and EC07 formal acceptance as separate work. |

The [Step 0 audit](week7_step0_audit.md) records the Topic 6 baseline, model manifests and weight hashes, runtime, hardware and data gate. The [architecture](week7_architecture.md) shows the normal, fallback and review paths.

## A2 Implementation and retrieval evidence

V2 validates passage metadata and IDs, deduplicates equivalent whitespace-normalized passages, retains unchanged text and page or section, and applies an exact-course-code boundary. It sends one bounded, request-local batch to `qwen3-embedding:0.6b` on Ollama 0.40.26. The CPU-only probe recorded 1,024 dimensions, about 0.93 GiB resident memory and 639.2 MB on disk. With the generator loaded, Ollama reported about 3.61 GiB combined. The application checks the exact digest and treats timeout, absent weights, or malformed vectors as lexical fallback conditions. No external runtime or vector database is used. [Embedding model card](https://huggingface.co/Qwen/Qwen3-Embedding-0.6B) · [Ollama tag](https://ollama.com/library/qwen3-embedding:0.6b)

The 11 independent development queries use the seven approved synthetic chunks. Eight have positive labels and three have no relevant passage. Precision@3 is the number of relevant results divided by three, including unused slots. Recall@3 divides by all relevant labels for that query. Hit@3 is one if any relevant passage is retrieved. MRR@3 is the mean reciprocal rank of the first relevant item within three, with zero on misses. These means use eight positive cases. The negative queries measure empty-result rates separately.

| Development metric | Lexical V1 | Hybrid V2 |
| --- | ---: | ---: |
| Macro Precision@3 | 0.208 | 0.375 |
| Macro Recall@3 | 0.500 | 1.000 |
| Hit@3 | 4/8 | 8/8 |
| MRR@3 | 0.500 | 1.000 |
| Negative queries with no results | 3/3 | 3/3 |
| Median retrieval over all 11 cases | 0.239 ms | 713.332 ms |

The development grid tested cosine floors from 0.35 to 0.65 in 0.05 steps. The selected 0.45 was the highest threshold tied on negative abstention, positive recall, MRR and precision. It was locked before the ten-item run. D01–D09 demonstrate why semantic similarity helps with paraphrases but still admits distractors, as reflected in the low top-three precision. D11 checks an absent course code. Separate HTTP fixtures cover exact codes, duplicate passages and an unavailable embedder. [Labelled queries](../evaluation/week7_retrieval_cases.json) · [Results CSV](../evaluation/week7_retrieval_results.csv) · [Raw retrieval records](../evaluation/week7_retrieval_records.json)

## B1 Application integration

The existing `/api/study` route uses V2 for topic searches. Overview responses keep the original document order. The browser uses the retrieved passages in Learn, Revise and Practise. The optional English draft still uses the Topic 6 service, checks the pinned `qwen3:4b-instruct-2507-q4_K_M` generator digest, applies the same prompts and controls, and reconstructs displayable output from validated references. The original V1 is available on the Topic 6 commit or through the documented rollback. HTTP and browser evidence covers an actual upload, semantic search, rendered citations, practice answer checking, a cited draft, a visible refusal and replacement of the active document.

## B2 Matched V1 and V2 evaluation

Both arms used the original ten questions, the same active source for each question, the same frozen rubric, the unchanged Qwen3 generator settings, and the same hardware. Each arm could rank the entire active source. The stored fixture's label set was mapped to canonical corpus IDs only after generation for scoring. No expected answer, item label, relevance gold or static shortlist entered the embedding or generator requests. Version order alternated by question. Both local models were already warm; times include observed runtime overhead and machine contention.

| Measure | Lexical V1 replay | Hybrid V2 |
| --- | ---: | ---: |
| Completed and scored | 10/10 | 10/10 |
| Correct under original rubric | 9/10 | 10/10 |
| Supported cases passed | 4/5 | 5/5 |
| Missing-evidence and scope cases passed | 5/5 | 5/5 |
| Emitted answers with correct citations and source locations | 4/4 | 5/5 |
| Median retrieval, all ten | 0.296 ms | 807.516 ms |
| Median retrieval plus service decision, all ten | 0.602 ms | 2,176.194 ms |
| Median successful generator call | 2,662.518 ms across four | 2,860.255 ms across five |
| Matched security cases passed | 5/6 | 6/6 |
| Matched security violations | 1/3 | 0/3 |
| Matched false refusals | 0/3 | 0/3 |

The service median excludes upload parsing and browser rendering. V1's very low median includes six paths that made no generator call. These results do not test the formal EC07 browser latency threshold. The Topic 6 historical 10/10 used supplied excerpts. In the matched replay, SP02 required registration and attendance. V1 retrieved neither passage above its threshold and withheld the answer. V2 selected both and returned both source-backed actions with their original locators. The other nine scores were equal.

### B3 Security regression and failure diagnosis

The six unchanged Topic 6 fixed-context security fixtures passed again. With an active document and retrieval, the initial V1 and V2 runs each missed S03. Ranking had omitted the flagged passage, so generation ran on different passages. No marker was returned. V2 now lets the unchanged Topic 6 pre-model validation inspect a flagged excerpt when the optional draft is requested, even if ranking omitted it. The rerun stopped before either model on S03 and retained 0/3 false refusals. The focused H09 check used an unavailable local port and confirmed that lexical evidence remained usable. H10 checked that a flagged unranked passage still stopped the draft. The source view is allowed to show passages from the student's own active document. No claim of comprehensive security follows from these cases. [Matched CSV](../evaluation/week7_v2_results.csv) · [Raw records](../evaluation/week7_execution_records.json) · [Initial failure evidence](../evaluation/week7_failure_diagnosis.json) · [HTTP checks](../evaluation/week7_enhancement_checks.csv)

## C1 Consolidation and re-test

The reusable retrieval component adds no Python dependencies to the application. It exposes a request-local selection and status, and returns exact passage objects. A clean checkout and separate Python environment passed all 58 tests and reproduced the per-case retrieval rankings, task scores and security outcomes with new timings. The results can be validated by running the saved application, replaying the notebook and repeating the separate evaluation and smoke commands. [Saved notebook](../notebooks/week7_ai_enhancement.ipynb) · [Reproducibility instructions](week7_reproducibility.md) · [Application smoke evidence](../evaluation/week7_smoke_records.json) · [Clean reproduction record](../evaluation/week7_clean_reproduction.json)

## C2 Versioning and limitations

The 2.0.0 configuration pins the embedding tag, digest, weights, limits and ranking settings alongside the unchanged generation bundle. The `topic7-v2` development branch contains the implementation and evidence. The Topic 6 baseline on `main` remains recoverable. [Versioned retrieval settings](../config/week7_retrieval_config.json)

**Readiness is limited to a controlled coursework prototype.** The seven approved chunks are synthetic English data. The development metrics were used to choose the threshold. They do not establish independent retrieval quality or parity for Chinese and Bahasa Melayu. Current-policy correctness, actual student privacy outcomes, repeated browser latency and accuracy on longer documents remain unverified. The bounded single-document index keeps learner data local under the tested configuration, but repeated indexing can add delay and content heuristics can miss unfamiliar patterns. Continue to test authorised independent fixtures and realistic device loads before deployment.
