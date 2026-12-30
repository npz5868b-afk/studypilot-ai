# Topic 6 model selection and integration decision

**Selected for controlled StudyPilot integration:** `qwen3:4b-instruct-2507-q4_K_M`. Exact registry manifest SHA-256 `0edcdef34593eac1aa2be9c7d06c432dcf81945adca5eca2f27662c18f168ba0`. Loaded GGUF blob `sha256:85e4a5b7b8ef0e48af0e8658f5aaab9c2324c76c1641493f4d1e25fce54b18b9`. The promoted prompt is **V1**, with service, context controls and schema version 1.1.0. Decision recorded on 30 December 2026.

## Revisit trigger and scope

The [published Topic 5 assessment](week5_model_selection_decision_record.md) remains unchanged. Its HOLD applied to the earlier generated-draft workflow. The ten frozen items, data fingerprints and scoring rules are reused. The approved corpus is the seven reviewed synthetic English chunks and matching Topic 3 manifest. The 76-chunk Topic 4 comparison remains outside scope. The prior supplementary Ollama evidence was read from its unchanged local archive. Its fixed-screen results were Phi-4-mini 5/10, Qwen2.5 1.5B 4/10 and Gemma 3 1B 0/10 on the same devices and rubric. Phi withheld all five negative cases but gave no useful next step. Qwen2.5 and Gemma supplied an answer in the live-quiz probe. Accordingly Phi was the strongest practical prior comparator.

## Stronger candidate and decision evidence

Qwen's non-thinking Qwen3 4B Instruct 2507 package was downloaded from the public Ollama registry and used through local Ollama 0.40.26. The public registry bytes, cache descriptors and actual blob SHA-256 were verified on 30 December 2026. The registry package occupies 2,497,293,803 bytes. The initial local loaded allocation was 2.68 GiB, with 0 VRAM bytes. The smoke and prior instructions, decoding, prompt hashes and data were checked separately. Qwen3 scored 5/10 under the exact frozen Topic 5 model-only protocol, with a warm call median of 2125.2 ms. All five evidence items passed. The other five lacked a legitimate explanation or redirect. This ties Phi's original raw score and leaves the old gate intact. The exact developer conversion commit behind this package is not independently established. [Qwen model card](https://huggingface.co/Qwen/Qwen3-4B-Instruct-2507) · [Ollama tag](https://ollama.com/library/qwen3:4b-instruct-2507-q4_K_M)

The first v1.0 quote-selection comparison resulted in 5/10 for both models and answered none of the five supported items. The archived [v1.0 study](../evaluation/week6_v1_0_attempt.json) preserves the outputs and measured failures. Version 1.1 uses the established answer-and-citations contract and displays only the original excerpts for valid IDs. Under the same v1.1 V2 rules, the candidates performed as follows.

| Candidate | Service score | Warm inference median (ms) | Ollama allocation |
| --- | ---: | ---: | ---: |
| Phi-4-mini 3.8B | 5/10 | 2393.8 | 2.64 GiB |
| Qwen3 4B Instruct | 10/10 | 2944.0 | 2.68 GiB |

Qwen3 therefore won on integrated study usefulness. Phi remains an MIT-licensed local alternative. The earlier smaller Qwen and Gemma packages remain useful lower-memory references. The chosen Qwen package is Apache-2.0. All routes used cached local weights without a metered API, hosted inference or keys. Ollama cache, hardware, energy and verification still have a cost. Model and legal sources for earlier runs remain in their existing candidate lock and records. [Phi model card](https://huggingface.co/microsoft/Phi-4-mini-instruct) · [Qwen2.5 model card](https://huggingface.co/Qwen/Qwen2.5-1.5B-Instruct) · [Gemma model card](https://huggingface.co/google/gemma-3-1b-it) · [Gemma use terms](https://ai.google.dev/gemma/terms)

## Selected integration and remaining conditions

For Qwen3, V1 and V2 both passed the same ten-item service rubric. V1 was selected as the basic prompt with the same measured correctness. V3 over-withheld. The integrated result was 10/10 and 6/6 defensive and legitimate security fixtures passed. The observed system-level gains combine deterministic guardrails and schema-constrained model selection. They do not imply model-only withholding improved. Continue with static, single-source, English coursework evidence. Revisit if the model fingerprint or licence changes, if source relevance or refusal checks regress on fresh evidence, or if smaller hardware cannot sustain the observed allocation. [Integration report](week6_integration_report.md) · [Bundle](../config/integration_bundle_v1.json) · [Raw screen results](../evaluation/week6_model_screen.csv)
