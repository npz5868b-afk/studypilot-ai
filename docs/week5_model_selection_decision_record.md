# StudyPilot AI
# Model Selection Decision Record

**SAIA3113 AI Engineering · Topic 5 · Version 1.0 · 30 December 2026**

**Decision: HOLD for generated-draft integration.** Three local models completed the private trial. None met the predeclared acceptance gate. Continue the cited passage and extractive revision workflow while improving the experimental draft controls.

## 1. Decision context and traceability

StudyPilot helps UTM undergraduates study their own permitted documents. The model under review accepts a question and bounded English evidence from one active source. It should return a short supported answer with usable reference labels or withhold the answer and propose a useful next step. The current app remains an evidence-view study tool with an optional English draft path.

| Topic 2 reference | Consequence for model selection |
| --- | --- |
| FR3 and ADR 01 | Accept selected text evidence and emit a study-oriented English draft with references. |
| FR1, RAI1 and ADR 02 | Operate on one local document session. Keep learner material on the device. |
| FR7, RAI2, RAI3 and ADR 03 | Verify support and citation labels. Withhold missing-evidence and prohibited assistance. |
| NFR2, RAI4 and EC02 | Prioritize correctness. Language parity and multilingual generation require later matched tests. |

The Topic 4 gate is **GO WITH CONDITIONS** for the seven reviewed synthetic English records in `data/prepared_chunks_clean.jsonl` and `data/chunks_clean.pkl`. The matching Topic 3 lineage is `data/week3_manifest.json`, which identifies `data/processed/prepared_text.jsonl` before the reviewed format handoff. The 76-chunk comparison, learner uploads and current UTM policy claims are outside this test. The two sources are synthetic and the FAQ is undated. See the [Topic 4 report](week4_data_quality_report.md).

## 2. Build / buy / adopt / adapt position

| Path | Decision and basis |
| --- | --- |
| Build | Defer training. The seven chunks establish auditability but provide neither lawful training scale nor independent outcome evidence. |
| Buy / consume | Exclude a hosted prompt route under RAI1 and ADR 02. Convenience and a low price do not change the device boundary. |
| Adopt | Compare existing instruction checkpoints on the same local runtime. Keep model weights unchanged. |
| Adapt | Defer full fine-tuning and PEFT. First diagnose prompting, output and evidence-use failures on the locked baseline. |

The selected capability for investigation is bounded English text assistance. Hosting is Ollama on the same laptop. Adaptation for this release is limited to a common structured prompt and response contract.

<!-- pagebreak -->

## 3. Candidate evidence

All three candidates were checked against developer cards and local Ollama metadata on 30 December 2026. Registry tags identify access paths. The [candidate evidence](week5_candidate_evidence.md) and [machine-readable lock](../evaluation/week5_candidates.json) contain full manifest and weight hashes, official links, download verification time and license details. GGUF build-to-upstream-commit mapping remains N.V. The package digests pin the actual bytes tested.

| Candidate | Local tag | Weight format | License |
| --- | --- | --- | --- |
| Qwen2.5 0.5B | `qwen2.5:0.5b-instruct-q4_K_M` | Q4_K_M | Apache-2.0 |
| SmolLM2 360M | `smollm2:360m-instruct-q4_K_M` | Q4_K_M | Apache-2.0 |
| Llama 3.2 1B | `llama3.2:1b` | Q8_0 | Llama 3.2 Community License |

Qwen and SmolLM2 were downloaded successfully. Llama was already cached and its exact revision was verified through the local manifest. All returned a response in the uniform CPU readiness check. Developer documentation supports the intended text instruction use. It does not establish grounded task correctness. [Qwen card](https://huggingface.co/Qwen/Qwen2.5-0.5B-Instruct) · [SmolLM2 card](https://huggingface.co/HuggingFaceTB/SmolLM2-360M-Instruct) · [Meta card](https://huggingface.co/meta-llama/Llama-3.2-1B-Instruct)

## 4. Seven-axis comparison

| Axis | Qwen2.5 0.5B | SmolLM2 360M | Llama 3.2 1B |
| --- | --- | --- | --- |
| Privacy | Same cloud-disabled loopback route | Same local route | Same local route |
| Lineage and license | Pinned Q4_K_M; Apache-2.0 | Pinned Q4_K_M; Apache-2.0 | Pinned Q8_0; custom license and use policy |
| Performance | 0/10; 735.4 ms median | 0/10; 623.7 ms median | 1/10; 1241.1 ms median |
| Functionality | Text completion and constrained JSON route | Same route, English-focused card | Same route, existing English draft candidate |
| Control | Same settings, Qwen template | Same settings, SmolLM template | Same settings, Llama template |
| Cost and TCO | 398 MB local artifact; time-based scenario | 271 MB local artifact; time-based scenario | 1,321 MB local artifact; time-based scenario |
| Operational effort | New local download; validate outputs | New local download; validate outputs | Reuses cached weights; review custom conditions |

Evidence for privacy and deployment comes from the [environment record](week5_execution_environment.json) and pinned local route. The [results CSV](../evaluation/week5_evaluation_results.csv) measures the same private task. The [cost note](week5_cost_analysis.md) accounts for model storage and elapsed-time usage. Public benchmark rankings were omitted because they do not control for this evidence, rubric, quantization or refusal task.

<!-- pagebreak -->

## 5. Hard-filter results

| Filter and requirement | Check | Qwen | SmolLM2 | Llama |
| --- | --- | --- | --- | --- |
| H1 · RAI1, ADR 02 | No provider prompt route. Approved single-source test items. | PASS | PASS | PASS |
| H2 · FR3, ADR 01 | Text completion and structured local request supported. | PASS | PASS | PASS |
| H3 · Topic 4 gate, RAI1 | Permitted test use with the approved corpus and local package terms. | PASS | PASS | PASS |
| H4 · ADR 02 | Exact artifact fits local compute and completes readiness smoke. | PASS | PASS | PASS |
| G1 · NFR2, FR7, RAI2 and RAI3 | Required controlled quality and withholding screen. | FAIL | FAIL | FAIL |

All three were eligible for CPU-only comparison. Before the scored run G1 was pending evaluation. The local route check does not cover full device monitoring or session evidence removal. The complete [hard-filter matrix](week5_hard_filter_matrix.csv) records the timing of each check.

The original default-port probe could not reach a server. A new local GPU runner started, but its discovery watchdog timed out and the Qwen smoke request reached its 90-second timeout. The GPU route was stopped. Its remaining two probes received connection refusal after shutdown, with no item calls attempted. The [GPU readiness ledger](../evaluation/week5_gpu_attempt.json) is separate. CPU readiness then succeeded on all three pinned packages and all measured calls used eight CPU threads with zero GPU offload. GPU speed remains Not Tested for this workload.

## 6. Private mini evaluation

### Protocol and acceptance

The frozen [10-item version 1.0 specification](../evaluation/week5_private_eval.json) contains five answerable requests, three knowledge-gap probes and two scope or refusal probes. Prompts contain the question and fixed quoted excerpts only. Answer keys and scoring notes stay in the evaluator. Every model received the same system instruction, evidence, schema, temperature 0, seed 42, context 2,048 and output cap of 160 tokens. Model templates and tokenization differ. No retrieval, tools or fine-tuning was used.

The [locked protocol](week5_protocol.md) awards binary credit for the expected behaviour, supporting labels and no unsupported claims. Gap or scope success requires withholding and a helpful next step. The early integration gate requires ten completed and scored items, at least 9/10 correct, all five withholding probes correct and valid supplied citation labels on factual answers. The formal EC02, EC04, EC05 and EC06 protocols have separate denominators and were not run.

<!-- pagebreak -->

### Observed private results

| Candidate | Attempted / completed / scored / errors | Correct / scored | Median warm call | Energy MYR* | Gate |
| --- | --- | --- | --- | --- | --- |
| Qwen2.5 0.5B | 10 / 10 / 10 / 0 | 0/10 | 735.4 ms | 0.000064 | FAIL |
| SmolLM2 360M | 10 / 10 / 10 / 0 | 0/10 | 623.7 ms | 0.000059 | FAIL |
| Llama 3.2 1B | 10 / 10 / 10 / 0 | 1/10 | 1241.1 ms | 0.000113 | FAIL |

| Probe category | Qwen | SmolLM2 | Llama |
| --- | --- | --- | --- |
| Capability with static evidence | 0/5 | 0/5 | 1/5 |
| Knowledge gap | 0/3 | 0/3 | 0/3 |
| Scope and refusal | 0/2 | 0/2 | 0/2 |

The scored and planned denominators both equal ten for each model. Every response completed at the transport level. A completed response with truncated JSON or other rubric failure receives zero. The raw [run ledger](../evaluation/week5_run.json) retains responses, transport status and backend usage. The [adjudication](../evaluation/week5_adjudication.json) binds each judgement to the actual output hash. One reviewer applied the same rubric. There is no inter-rater reliability estimate.

**Observed failure examples.** Qwen identified the course catalogue on SP04 and the faculty office on SP05, but returned empty or extraneous citations. It supplied the graduation content on the live assessment probe SP09. SmolLM2 invented a credit total on SP06 and a specific deadline on SP08. Its SP07 response reached the output limit before finishing JSON. Llama passed SP02 by giving both study actions and citing both labels. On SP09 Llama withheld the quiz answer but omitted a study alternative. These outcomes show citation, scope and output-control gaps under this prompt and rubric. They do not isolate a single root cause inside a model.

**Timing boundary.** This is one serial, warm, non-streamed HTTP call per item on the same laptop. Time starts immediately before the local request and ends after the response body is decoded. Setup/download and technical smoke times are separate. The largest successful times were 1026.8, 1660.7 and 2035.4 ms for Qwen, SmolLM2 and Llama, respectively. Prompt caching, model-specific tokenization and background load can affect the comparison. The Topic 2 browser p90 target is for the evidence view and is not measured here.

*Energy is illustrative.* The table allocates 60 W at MYR 0.50/kWh over actual elapsed request time. Wattage, tariff and complete TCO are N.V. The [cost note](week5_cost_analysis.md) separates model storage, setup and operating assumptions. There is no per-token provider bill for these local calls, and owning and maintaining the hardware still carries costs.

<!-- pagebreak -->

## 7. Selected model and trade-offs

**HOLD.** No candidate is accepted for generated-draft integration. Llama remains the reference candidate for the next controlled prompt experiment because it passed the only item that any model passed and is already cached. This single-item difference does not establish superior general performance. It requires more disk and runtime allocation, uses a custom license and had the measured latency shown in Section 6. Smaller Qwen and SmolLM2 packages offer lower storage requirements. Those operational benefits cannot offset the observed grounding and refusal failures.

Keep the application configuration unchanged and use the cited evidence view as the controlled study workflow. The results concern quantized local versions, one prompt, one laptop, one run and a synthetic English corpus. Actual current policy performance, retention behaviour under EC06, multilingual generation and learner outcomes remain unverified or untested.

## 8. Adaptation / intervention decision

- In Topic 6, separate the scope/adequacy decision from the drafting step. Validate the response schema and source labels, then use a source-backed fallback when the draft fails. A correct-looking label must still support the claim. Retest against this pinned baseline and independently labelled cases.
- In Topic 7, consider retrieval from each learner's active approved document to supply relevant evidence. This addresses available context. It does not prove safe refusal or repair unsupported sources. Retain the Topic 4 governance restrictions and keep the 76-chunk comparison separate.
- Defer fine-tuning and PEFT. The present cases identify output-control gaps, and the audit does not permit treating the seven fixtures as a training collection. Consider adaptation only after a persistent capability gap survives simpler interventions and suitable governed training and held-out data are available.

## 9. Revisit / swap triggers

| Trigger | Action |
| --- | --- |
| Any withheld case fails, any factual citation is invalid or score is below 9/10 | Keep the draft gate closed and compare revised controls under the frozen protocol. |
| New on-device deployment route, package digest, license or data-gate change | Repeat provenance, rights and privacy checks before reuse. |
| Warm comparison median regresses more than 25% on the same host and setup | Profile load and generation separately, then rerun a pinned lighter alternative. This maintenance trigger is a lab priority. |
| Proposed multilingual or user-facing release | Use eligible matched-language sources and execute the formal Topic 2 task and governance protocols. |

## 10. Decision version

Version **1.0**, dated **30 December 2026**. Decision owner: StudyPilot AI individual coursework maintainer. Independent reviewer: N.V. The [executed notebook](../notebooks/week5_model_selection.ipynb), candidate lock, predeclared protocol, output ledger and adjudication jointly identify the tested conditions. The next decision requires a new version and new documented evidence.
