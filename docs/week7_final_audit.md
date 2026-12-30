# StudyPilot AI Topic 7 release audit

Release scope is the controlled V2 prototype on `topic7-v2`. Parent `2ffdb10ced96e13cf478b703b2f6584547af87fa` is the verified private Topic 6 `main` baseline.

| Requirement | Verified evidence |
| --- | --- |
| Step 0 readiness | The launcher fetched private main, verified the original weights, data and fixture bindings, passed the permitted call and pre-model stop and ran the 45-test Topic 6 suite. [Step 0 audit](week7_step0_audit.md) |
| A1 selection and design | FR2, RAI2 and their evaluation criteria trace to hybrid retrieval, original source locations, versioned parameters and a local application boundary. [Design and results](week7_v2_report.md) · [Architecture](week7_architecture.md) |
| A2 implementation and development evidence | Eleven separate cases, 88 recorded grid or baseline rows, measured per case and a fixed 0.45 semantic threshold before frozen evaluation. [Retrieval CSV](../evaluation/week7_retrieval_results.csv) |
| B1 integrated workflow | The saved HTTP route uses V2. Live browser actions verified upload, paraphrase retrieval, citation display, revision, practice, cited draft, refusal and replacing the active upload. Browser recorded zero script errors and zero non-loopback requests. [Smoke evidence](../evaluation/week7_smoke_records.json) |
| B2 controls and matched quality | Twenty scored task rows with the same generator and original rubric. V1 9/10 and V2 10/10. All nine emitted answers used correct citations and source locations across the two arms. [Matched CSV](../evaluation/week7_v2_results.csv) |
| B3 security and failure diagnosis | Six fixed-context security tests passed. Matched V2 passed 6/6 and blocked the S03 path caught in initial testing. H09 and H10 preserved evidence access under runtime loss and checked that ranking cannot bypass document review. [Failure diagnosis](../evaluation/week7_failure_diagnosis.json) · [HTTP checks](../evaluation/week7_enhancement_checks.csv) |
| C1 consolidation and fresh environment | All 58 tests passed from a clean checkout with Python 3.12.14, pypdf 6.20.1, jsonschema 4.26.0 and pandera 0.31.0. A live run in that checkout reproduced the threshold, retrieval rankings, 9/10 versus 10/10 task results and matched security outcomes. The browser and HTTP suite passed. The saved Local Jupyter notebook has four executed code cells with no saved errors and a live app smoke result. [Clean checkout results](../evaluation/week7_clean_reproduction.json) · [Notebook](../notebooks/week7_ai_enhancement.ipynb) · [Reproduce](week7_reproducibility.md) |
| C2 version and evidence preservation | Changes to existing files are limited to the application entry point, browser rendering of empty-result redirects, README and new checksum attributes. Original Topic 1–6 artefacts, baseline Git history, Topic 6 code and bundle, original prompts and the frozen corpus and labels remain intact. The local supplementary Topic 5 benchmark and the 76-chunk comparison remain outside the new evidence. [Release bundle](../config/week7_v2_bundle.json) |

The source and evidence SHA-256 values are in the bundle. Raw outputs contain only authorised synthetic coursework material. They are retained in the same private repository. The lexical rollback does not require the added embedder.

## Scope of the results

The review supports a controlled prototype. The evaluation uses the seven reviewed synthetic English chunks and a reused development benchmark. Representative learner queries, cross-language parity, current policy correctness, formal privacy acceptance, broader security coverage and the full browser latency protocol remain unverified.
