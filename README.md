# StudyPilot AI

StudyPilot AI is a local, document-grounded study companion for Universiti Teknologi Malaysia undergraduates. It helps learners find cited passages, prepare revision cards and practise from one active learning document. It is a SAIA3113 AI Engineering coursework prototype.

## Objectives

1. Make uploaded learning material searchable with traceable file, page or section references.
2. Support source-backed learning, revision and recall practice in English, Simplified Chinese and Bahasa Melayu.
3. Evaluate retrieval relevance, citation correctness, withholding and latency with reproducible records. Optional AI drafts currently support English. [Approved project scope](docs/week1_project_scope.md) · [Evaluation criteria](docs/week2_evaluation_criteria.md)

## Application and architecture

Open a selectable-text PDF, UTF-8 TXT or Markdown file. **Learn** displays ranked excerpts and citations. **Revise** shows extractive revision cards. **Practise** checks short recall answers against the source. The included sample notes work without an upload. An empty query gives a document overview. Limits are 4 MB per upload, 50 PDF pages, 70,000 extracted characters and 180 passages.

~~~mermaid
flowchart LR
    A[Active document and learner question] --> B[Validate and extract source passages]
    B --> C[Rank and select within the active document]
    C --> D[Cited evidence and study activities]
    C --> E[Optional guarded English draft]
    E --> F[Validate citation labels and display exact excerpts]
~~~

Topic 6 V1 uses lexical TF-IDF cosine retrieval. Topic 7 V2 adds a separate local embedding model and combines cosine similarity with the existing lexical ranker through reciprocal rank fusion. V2 validates source metadata, deduplicates equivalent passages, gives exact course-code matches priority and falls back to keyword retrieval when the embedder is unavailable. The application builds the index per request. [V2 architecture](docs/week7_architecture.md)

| Purpose | Pinned Ollama tag | Evidence |
| --- | --- | --- |
| English draft in V1 and V2 | `qwen3:4b-instruct-2507-q4_K_M` | [Topic 6 integration bundle](config/integration_bundle_v1.json) |
| Semantic retrieval in V2 | `qwen3-embedding:0.6b` | [Topic 7 retrieval settings](config/week7_retrieval_config.json) |

The draft service checks input scope before generation, validates structured output against a JSON Schema and verifies returned labels against the active passages. The display reconstructs exact source text for valid citations. V2 also checks for recognised instruction conflicts and contact details before embedding and routes flagged documents through the existing draft review gate. An unsupported question can receive a study redirect. These controls were checked on the documented fixtures. [Guardrail policy](config/week6_context_policy_v1.json) · [Data source register](data/README.md)

## Install and run

The release was verified with Python 3.12. Run from the repository root. The evidence view and lexical fallback work without Ollama.

~~~powershell
python -m venv .venv
$py = './.venv/Scripts/python.exe'
& $py -m pip install --upgrade pip==26.2
& $py -m pip install -r requirements-maintained.txt
& $py -m src.server --port 8765
~~~

On macOS or Linux, use `.venv/bin/python` in place of the Windows executable. Open [the local interface](http://127.0.0.1:8765).

### Enable local Ollama

Start [Ollama](https://docs.ollama.com/quickstart) on loopback with cloud disabled. The following example uses a dedicated port so it can coexist with an existing local instance.

~~~powershell
$env:OLLAMA_NO_CLOUD = '1'
$env:OLLAMA_HOST = '127.0.0.1:11497'
ollama serve
~~~

In a second terminal from the repository root, use the same port for the CLI and application.

~~~powershell
$env:OLLAMA_HOST = '127.0.0.1:11497'
$env:STUDYPILOT_OLLAMA_PORT = '11497'
ollama pull qwen3:4b-instruct-2507-q4_K_M
ollama pull qwen3-embedding:0.6b
& './.venv/Scripts/python.exe' -m src.server --port 8765
~~~

On `main`, set `STUDYPILOT_RETRIEVAL=v1` in the application terminal and restart to use the original keyword workflow. The complete original Topic 6 V1 snapshot is available at `archive/topic6-v1`. [Detailed V2 reproduction instructions](docs/week7_reproducibility.md)

## Tests and evidence

Use a Git checkout for the full suite, which includes historical coursework assertions.

~~~powershell
$py = './.venv/Scripts/python.exe'
& $py -m pip install -r requirements-dev.txt
& $py -m unittest discover -s tests -v
& $py scripts/verify_release.py
~~~

The checksum command reads the V1 and V2 bundles without invoking models. Use a separate output directory for new experiments. The [historical app](requirements.txt) and [Topic 4](requirements-week4.txt) dependencies retain their original PDF parser versions for archived coursework. Use those environments only with trusted fixtures. The maintained application profile uses a newer parser. [Dependency audit](docs/maintenance/Security_and_Privacy_Audit.md)

The seven approved synthetic English chunks form the controlled corpus. Topic 7 selected its retrieval settings on separate labelled cases. The ten frozen evaluation questions were then replayed with the same generator, active sources and rubric. Topic 6's prior 10/10 used supplied passages. The matched Topic 7 comparison uses retrieval in both arms.

| Saved comparison | Lexical V1 | Hybrid V2 |
| --- | ---: | ---: |
| Matched ten-item task score | 9/10 | 10/10 |
| Hit@3 on positive development queries | 4/8 | 8/8 |
| Matched security checks passed | 5/6 | 6/6 |
| Median retrieval on the matched cases | 0.30 ms | 807.52 ms |

[Evaluation report](docs/week7_v2_report.md) · [Matched rows](evaluation/week7_v2_results.csv) · [Retrieval rows](evaluation/week7_retrieval_results.csv) · [Repository regression audit](docs/maintenance/Regression_Test_Report.md)

## Coursework history

| Topic | Deliverables and outcome |
| --- | --- |
| 1 | [Original group work and final report](docs/lab1/) and [individual project scope](docs/week1_project_scope.md) |
| 2 | [Requirements](docs/week2_requirements.md), [evaluation criteria](docs/week2_evaluation_criteria.md) and [architecture decisions](docs/week2_architecture_decisions.md) |
| 3 | [Executed document pipeline](notebooks/week3_pipeline.ipynb), [data inventory](docs/week3_data_inventory.md) and [source lineage](data/week3_manifest.json) |
| 4 | [Data quality and bias report](docs/week4_data_quality_report.md) and [approved prepared corpus](data/prepared_chunks_clean.jsonl). The separate 76-chunk comparison remains outside the controlled evaluation. |
| 5 | [Model selection decision](docs/week5_model_selection_decision_record.md) and [frozen evaluation protocol](docs/week5_protocol.md). The original generated-draft assessment recorded a HOLD. |
| 6 | [Integrated local AI service report](docs/week6_integration_report.md) and [verified integration baseline](config/integration_bundle_v1.json). The controlled workflow selected the pinned Qwen3 generator. |
| 7 | [Hybrid retrieval report](docs/week7_v2_report.md), [executed notebook](notebooks/week7_ai_enhancement.ipynb) and [versioned bundle](config/week7_v2_bundle.json) |

## Repository guide

| Directory | Contents |
| --- | --- |
| [src](src/) | Local HTTP app, web assets, extraction, retrieval, generation and historical processing modules |
| [config](config/), [prompts](prompts/) | Versioned model, retrieval and guardrail specifications |
| [data](data/) | Source register, sample text, authorised source files, prepared data and lineage |
| [notebooks](notebooks/), [evaluation](evaluation/) | Executed notebooks, runners, frozen cases and measured results |
| [tests](tests/), [scripts](scripts/) | Regression tests and a read-only release checksum command |
| [docs](docs/), [releases](releases/) | Coursework, architecture, audit records and release references |

## Release branches and limitations

| Reference | Status |
| --- | --- |
| [main](https://github.com/npz5868b-afk/studypilot-ai/tree/main) | Canonical StudyPilot AI V2 with the maintained setup, repository audit and complete coursework index |
| [archive/topic6-v1](https://github.com/npz5868b-afk/studypilot-ai/tree/2ffdb10ced96e13cf478b703b2f6584547af87fa) | Original Topic 6 V1 baseline |
| [topic7-v2](https://github.com/npz5868b-afk/studypilot-ai/tree/241469a1d1fcc5d044fce05db687bb7bf9ec36fe) | Original Topic 7 V2 submission |
| [maintenance/repository-audit](https://github.com/npz5868b-afk/studypilot-ai/tree/49cb0700736acae72ad3aa36680d23edd7e88b02) | Repository audit snapshot before the promotion to `main` |

The evidence supports controlled coursework use. Independent learning outcomes, multilingual generation, broad security behaviour, long-document performance and formal privacy acceptance remain unverified. Use authorised documents on a private local session. See the [release index](releases/README.md), [repository audit](docs/maintenance/Repository_Audit_Report.md) and [security and privacy audit](docs/maintenance/Security_and_Privacy_Audit.md).
