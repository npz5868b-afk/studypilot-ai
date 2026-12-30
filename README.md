# StudyPilot AI

**SAIA3113 — AI Engineering | Individual Semester Project**

StudyPilot AI is a multilingual, document-grounded study companion for Universiti Teknologi Malaysia (UTM) students. The local prototype helps students understand permitted learning materials, prepare revision notes and practise questions using traceable source passages.

## Current status

- **Topic 1.** The project plan, original group submissions and final report are archived under [Lab 1](docs/lab1/). The [current prototype scope](docs/week1_project_scope.md) and [pilot evaluation](evaluation/results.json) describe the subsequent local implementation and checks.
- **Topic 2.** The requirements, acceptance criteria and conceptual architecture specify the intended V1. The evaluation plan includes EC09 for first-time usability and separates the three-language evidence baseline from the proposed evaluation of multilingual model generation. Optional model drafting currently produces English explanations only. The thresholds are targets for later evaluation. The two [IES domain PDFs](data/README.md#topic-2-domain-pdfs) prepare the extraction and evaluation work, with reuse status recorded from each publisher notice.
- **Topic 3.** The Pathway A lab uses two synthetic classroom documents to verify page and section attribution, compare chunking methods and produce repeatable prepared exports. The final notebook records the Google Colab run. Its saved output checksum matches the prepared files and manifests retained from Local Jupyter.

## Problem statement

Students often need to turn lecture notes into usable revision and recall practice. StudyPilot AI links relevant source excerpts, short revision cards and interactive questions to the original file and location.

## Evidence of the problem

- A broad review found that common study techniques such as rereading and highlighting were of limited utility overall, while practice testing and spaced study had stronger support. [Dunlosky et al. (2013)](https://doi.org/10.1177/1529100612453266)
- A foreign-language vocabulary experiment found improved delayed recall from repeated retrieval practice after initial learning. [Karpicke and Roediger (2008)](https://doi.org/10.1126/science.1152408)

## Initial related work

- Google NotebookLM demonstrates source-grounded chat and study aids. StudyPilot's coursework evaluation requires a locally inspectable pipeline. [Google documentation](https://support.google.com/gemininotebook/answer/16179559)
- Quizlet supports AI-generated practice tests from uploaded notes. This project also exposes the source excerpt and location during learning and practice. [Quizlet documentation](https://help.quizlet.com/hc/en-ca/articles/25946589648013-Studying-with-Practice-Tests)
- OpenStax publishes structured learning strategies for college students. Although suitable as a seed source, the textbook itself cannot tailor practice to a student's uploaded notes. [OpenStax College Success](https://openstax.org/books/college-success/pages/6-2-studying)

## Engineering gap and project objectives

The project asks whether a small, transparent local workflow can support multiple study activities from the same evidence in three languages. The objectives are to design traceable ingestion and retrieval, develop source-backed explanations and revision practice, and measure relevance, abstention, citation consistency and latency by language. The primary users are UTM undergraduates.

## Data sources

- [OpenStax College Success §6.2](https://openstax.org/books/college-success/pages/6-2-studying)
- [OpenStax Psychology 2e §8.4](https://openstax.org/books/psychology-2e/pages/8-4-ways-to-enhance-memory)
- [IES practice guide on organising instruction and study](https://ies.ed.gov/ncee/wwc/practiceguide/1)

See the [source register](data/README.md) for provenance and sample-note details.

## Run locally

With Python 3.11 or newer, run these commands from the project directory.

```powershell
python -m venv .venv
.\.venv\Scripts\python.exe -m pip install -r requirements.txt
.\.venv\Scripts\python.exe -m src.server
```

On macOS or Linux, use `.venv/bin/python` for the last two commands. Open [StudyPilot AI](http://127.0.0.1:8765). Switch between English, Chinese and Malay, then use an included sample or upload a selectable-text PDF, UTF-8 TXT or Markdown file. Uploads support 4 MB, 50 PDF pages and up to 70,000 characters of extracted text per active file. Use the same language as the source for best retrieval. The app retains the source language in excerpts and practice questions.

Enter a topic or question to rank relevant passages, or leave it blank for a short overview. **Learn** shows the source map and passages. **Revise** shows key-idea cards. **Practise** lets you check short recall answers and reveal the source answer.

### Optional English AI explanation

The core application works offline after installing its Python dependencies. For the optional English study draft, install [Ollama](https://docs.ollama.com/quickstart) and run `ollama pull qwen3:4b-instruct-2507-q4_K_M`. Run Ollama on loopback with `OLLAMA_NO_CLOUD=1`. StudyPilot uses port 11434 by default or the local port in `STUDYPILOT_OLLAMA_PORT`. The draft service checks the installed model manifest against the [integration bundle](config/integration_bundle_v1.json), verifies citation labels, and displays the original selected excerpts. Refused or unsupported requests receive a study-oriented redirect. The source view remains available if the model service is unavailable.

### Reproduce checks

```powershell
python -m unittest discover -s tests -v
python -m evaluation.run --output evaluation/reproduced_results.json
```

Add `--model` to the evaluation command while Ollama is available to test the optional English draft. The separate output path preserves the [pilot results cited in the report](evaluation/results.json). The final audit includes the [test log](evaluation/release_unit_tests.txt), [browser checks](evaluation/release_browser_checks.json), and [evaluation rerun](evaluation/release_results.json).

## Lab 1 deliverables

| Part | Work | Files |
| --- | --- | --- |
| A | Original group observation of ChatGPT | [Part A](docs/lab1/part-a/) · [Observation sheet](docs/lab1/part-a/week1_observation_sheet.md) |
| B | Original group conceptual AI system map | [Part B](docs/lab1/part-b/) · [PNG](docs/lab1/part-b/week1_system_map.png) · [Editable Draw.io](docs/lab1/part-b/week1_system_map.drawio) · [Notes](docs/lab1/part-b/week1_system_map_notes.md) |
| C | Individual StudyPilot AI Week 1 proposal | [Part C](docs/lab1/part-c/) · [Markdown scope](docs/lab1/part-c/week1_project_scope.md) · [Word scope](docs/lab1/part-c/StudyPilot_AI_Week1_Project_Scope.docx) |

The combined academic report is available in [Word](docs/lab1/StudyPilot_AI_Lab1_Report_Final.docx) and [PDF](docs/lab1/StudyPilot_AI_Lab1_Report_Final.pdf).

## Lab 2 deliverables

| Part | Work | Files |
| --- | --- | --- |
| A | V1 scope, functional and quality requirements, and Responsible AI | [Requirements specification](docs/week2_requirements.md) |
| B | Measurable outcomes, including first-time usability, and evaluation protocols | [Evaluation criteria](docs/week2_evaluation_criteria.md) |
| C | Conceptual architecture, decisions and requirements traceability | [Architecture PNG](docs/week2_architecture_v1.png) · [Editable Draw.io](docs/week2_architecture_v1.drawio) · [Architecture decisions](docs/week2_architecture_decisions.md) |

## Lab 3 deliverables

| Part | Work | Files |
| --- | --- | --- |
| A | Source selection, access and inspection | [Data inventory](docs/week3_data_inventory.md) · [Inspection evidence](data/week3_source_inspection.json) |
| B | Preparation, comparison and verified lineage | [Executed notebook](notebooks/week3_pipeline.ipynb) · [Prepared JSONL](data/processed/prepared_text.jsonl) · [Common lineage manifest](data/week3_manifest.json) |
| C | Executable V1 pipeline, diagram and repeatability | [Pipeline diagram](docs/week3_pipeline_diagram.png) · [Pipeline decisions](docs/week3_pipeline_decisions.md) · [V1 JSONL](data/pipeline_v1/documents/prepared_text.jsonl) · [Run manifest](data/pipeline_v1/documents/pipeline_manifest.json) |

The two private submission packages follow the Moodle entries for Parts A and B. Part B includes the Part C pipeline evidence. The raw classroom archive is held separately in authorised storage. The notebook documents the synthetic source configuration and provides an export of the verified data artefacts.

## Lab 4 deliverables

| Part | Work | Files |
| --- | --- | --- |
| A | Paired handoff, source re-extraction, quality inventory and Pandera validation | [Executed notebook](notebooks/week4_quality.ipynb) · [Input JSONL](data/prepared_chunks.jsonl) · [Input PKL](data/chunks.pkl) · [Inventory](docs/week4_quality_inventory.csv) · [Pandera cases](docs/week4_validation_failures.csv) · [Case triage](docs/week4_manual_review.csv) |
| B | Exact and near-duplicate screening, source coverage, bias and governance | [Exact review](docs/week4_duplicate_review.csv) · [Near-duplicate review](docs/week4_near_duplicate_review.csv) · [Baseline coverage](docs/week4_coverage_by_source.png) · [Coverage comparison](docs/week4_coverage_comparison.png) |
| C | Quality gate, verified exports and lineage | [Final quality report](docs/week4_data_quality_report.md) · [Baseline run summary](docs/week4_quality_summary.json) · [Lab 4 manifest](data/week4_manifest.json) · [Clean JSONL](data/prepared_chunks_clean.jsonl) · [Clean PKL](data/chunks_clean.pkl) |

The Topic 7 (Week 9) input remains the seven-chunk reviewed Topic 4 JSONL or its matching PKL. The [76-chunk comparison](data/week4_comparison_chunks.jsonl) adds one page from each of the two [registered IES guides](data/README.md#topic-2-domain-pdfs). It is held separately for quality analysis. See the [comparison validation](docs/week4_comparison_validation.csv) and [case review](docs/week4_comparison_review.csv) for the distinction between schema flags and the observed PDF extraction defect.

### Reproduce Lab 4

Use a dedicated Python environment for the [Lab 4 dependencies](requirements-week4.txt). The saved notebook ran in Local Jupyter with Python 3.12.14 and Pandera 0.31.0.

```powershell
python -m pip install -r requirements-week4.txt jupyterlab
python -m unittest discover -s tests -v
python -m jupyter lab notebooks/week4_quality.ipynb
```

Run from the repository root or open the notebook in Colab with the Part A or combined ZIP as its input. Both contain the registered guide PDFs so their full-file fingerprints and original pages can be verified. For independent verification of S01 and S02, set `STUDYPILOT_WEEK4_RAW_ARCHIVE` to the authorised `Topic_3_Dummy_Datasets.zip` locally, or provide that archive alongside the coursework ZIP in Colab if authorised to do so. Without it, the notebook still checks the prepared handoff and both Topic 3 manifests, marks independent verification of S01 and S02 N.V., and verifies the spans for the two guides. The notebook writes the evidence, the reviewed pair, the separate comparison JSONL and a `week4_quality_outputs.zip` archive.


## Lab 5 model selection

Topic 5 compares three pinned local instruction models on ten English static-evidence cases from the seven approved Topic 4 chunks. The decision is **HOLD for generated-draft integration**. Qwen2.5 0.5B and SmolLM2 360M scored 0/10 each, and Llama 3.2 1B scored 1/10. All 30 CPU calls completed and were scored. The existing app configuration and evidence-view workflow are unchanged. Topic 6 should retest explicit scope handling and source validation before accepting a draft model. The synthetic trial leaves formal privacy, policy and multilingual acceptance unverified.

| Part | Evidence |
| --- | --- |
| A | [Candidate evidence](docs/week5_candidate_evidence.md) · [Hard filters](docs/week5_hard_filter_matrix.csv) |
| B | [Locked protocol](docs/week5_protocol.md) · [Ten-item specification](evaluation/week5_private_eval.json) · [Evaluated notebook](notebooks/week5_model_selection.ipynb) · [Results CSV](evaluation/week5_evaluation_results.csv) · [Raw run](evaluation/week5_run.json) · [GPU readiness attempt](evaluation/week5_gpu_attempt.json) · [Cost analysis](docs/week5_cost_analysis.md) |
| C | [Model Selection Decision Record PDF](docs/week5_model_selection_decision_record.pdf) · [Markdown](docs/week5_model_selection_decision_record.md) |

The notebook defaults to replaying the archived local evidence. Run it in Jupyter from the repository or the extracted Part B ZIP. The runner uses the standard library. Install `jupyterlab` for the notebook and `psutil` for optional RAM profiling. To run live, use a separate checkout or extracted copy and start Ollama with `OLLAMA_NO_CLOUD=1` and `OLLAMA_HOST=127.0.0.1:11490`. Install the three tags in the [candidate lock](evaluation/week5_candidates.json) and compare the local manifest hashes. Set `STUDYPILOT_WEEK5_LIVE=1` and `STUDYPILOT_WEEK5_PORT` to that port in the notebook environment. Re-adjudicate novel responses before interpreting them. The evidence record reports the actual CPU-only run and initial GPU timeout separately.

All 36 regression and release tests passed (25 existing and 11 Topic 5 tests). Run `python -m unittest discover -s tests -v` with the existing application and Lab 4 dependencies installed.

## Lab 6 AI integration

StudyPilot uses `qwen3:4b-instruct-2507-q4_K_M` with the promoted V1 prompt in bundle 1.1.0. The saved service scored 10/10 on the frozen synthetic items and passed all six integrated security and normal-use cases. This controlled result leaves formal multilingual, privacy and broader relevance testing for later work.

| Part | Evidence |
| --- | --- |
| A | [Prompts and configurations](config/integration_configs_v1.json) · [Comparison CSV](evaluation/week6_prompt_context_comparison.csv) · [Model decision](docs/week6_model_selection_decision_record.md) |
| B | [Context policy](config/week6_context_policy_v1.json) · [Output schema](config/week6_output_schema_v1.json) · [Security checks](evaluation/week6_security_tests.csv) |
| C | [Saved service](src/ai_service.py) · [Executed notebook](notebooks/week6_ai_integration.ipynb) · [Integrated checks](evaluation/week6_integration_results.csv) · [Report](docs/week6_integration_report.md) · [PDF](docs/week6_integration_report.pdf) |

The [experiment runner](evaluation/week6_run.py) uses the same module as the app. Live runs write experiment outputs, so use a separate checkout or extracted Part C package. Install the main dependencies. Start Ollama with `OLLAMA_HOST=127.0.0.1:11493` and `OLLAMA_NO_CLOUD=1`, and pull the two exact tags in the [matched comparison](evaluation/week6_model_comparison.json). Run `python evaluation/week6_run.py head`, then repeat the command with `compare` and `finish`. Install Jupyter to replay the archived notebook and set `STUDYPILOT_WEEK6_NOTEBOOK_LIVE=1`, `STUDYPILOT_OLLAMA_PORT=11493` to include the optional live demonstration. All 45 regression tests passed with the application and Lab 4 dependencies installed.

## Lab 7 hybrid retrieval

On `topic7-v2`, the application combines the original TF-IDF search with the pinned local `qwen3-embedding:0.6b` model. It preserves the original passage locations and uses the same Topic 6 Qwen3 generator and draft checks. The evidence-view fallback uses lexical retrieval if the embedder is unavailable. Set `STUDYPILOT_RETRIEVAL=v1` to restore the original path.

On the seven approved synthetic English chunks, the matched ten-item score improved from 9/10 to 10/10. On eight separate positive development queries, Hit@3 improved from 4/8 to 8/8. The added embedding step increased latency. These are controlled coursework results.

[Step 0 audit](docs/week7_step0_audit.md) · [V2 report](docs/week7_v2_report.md) · [Architecture](docs/week7_architecture.md) · [Reproducibility](docs/week7_reproducibility.md) · [Executed notebook](notebooks/week7_ai_enhancement.ipynb) · [Retrieval evidence](evaluation/week7_retrieval_results.csv) · [Matched evaluation](evaluation/week7_v2_results.csv) · [Final audit](docs/week7_final_audit.md)

## Repository structure

```text
docs/lab1/   Original submissions and final academic report
docs/        Prototype scope and Topics 2–4 deliverables
data/        Source register, sample notes, domain PDFs and Topic 3 handoff and reviewed Topic 4 corpus
src/         Local application
notebooks/   Executed Topic 3 and Topic 4 notebooks
prompts/     Versioned local model prompt
evaluation/  Pilot results, reproduction script and evidence
tests/       Automated checks
```

## Responsible data use

Only upload and process learning materials that the user is permitted to use. Keep private student uploads, credentials and lecturer-only materials out of the repository. Record the source, licence, version or date, and permitted use for any redistributed sample data.

The official private GitHub destination is [StudyPilot AI](https://github.com/npz5868b-afk/studypilot-ai).
