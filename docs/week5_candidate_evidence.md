# Topic 5 Part A | Candidate evidence

Checked on 30 December 2026. Applicant route is a local Ollama 0.40.26 process using quantized GGUF files, single active document evidence and unchanged model weights. The full package and model-blob digests are the version identifiers for reproducibility. Upstream developer cards describe intended capability but do not establish performance on this private task. The HTTPS upstream metadata API connection reset with WinError 10054. Official cards and histories were reviewed through their public interfaces. No unsupported upstream-to-GGUF conversion claim is made.

The host is a Windows laptop with an Intel Core i7-14700HX (28 logical processors), 15.71 GiB usable RAM and an RTX 4050 Laptop GPU (6,141 MiB). The run snapshot recorded 1.96 GiB available RAM immediately before the CPU trial. All three packages ran sequentially with eight CPU threads, one loaded model and zero GPU offload. Storage and resident model allocations below are measured for this configuration. Runtime, operating system and context overhead make these observations unsuitable as minimum machine requirements.

Apache-2.0 models permit the study use; redistribution has notice and license obligations. Meta's local package supplies a custom Llama 3.2 Community License and Acceptable Use Policy. This English local coursework comparison uses the model as an assistant and redistributes no weights or model services. Reassess attribution, usage restrictions and applicable terms before distributing integrated software or serving the model. Public downloads use no learner prompts. The worksheet sends prompts directly to a cloud-disabled loopback server and does not exercise an external service. The route check is narrower than the full EC06 traffic and retention protocol. [Ollama FAQ](https://docs.ollama.com/faq) · [Chat API](https://docs.ollama.com/api/chat)

## Qwen2.5 0.5B

Qwen team (Alibaba Cloud). The developer card describes instruction following and text generation. The upstream main history showed `7ae5576` during review. The exact upstream commit used to create the Ollama GGUF was not established by that history.

- Developer model ID `Qwen/Qwen2.5-0.5B-Instruct`. [Developer model card](https://huggingface.co/Qwen/Qwen2.5-0.5B-Instruct)
- Local package `qwen2.5:0.5b-instruct-q4_K_M` (GGUF Q4_K_M). [Ollama registry](https://ollama.com/library/qwen2.5:0.5b-instruct-q4_K_M)
- Exact package SHA-256 `a8b0c51577010a279d933d14c2a8ab4b268079d44c5c8830c0a93900f1827c67`.
- Exact weight blob `sha256:c5396e06af294bd101b30dce59131a76d2b773e76950acc870eda801d3ab0515`. Package size 397,821,319 bytes.
- License Apache-2.0. The corresponding text was present in `ollama show`. [License source](https://huggingface.co/Qwen/Qwen2.5-0.5B-Instruct/blob/main/LICENSE)
- CPU runtime readiness verified by a successful smoke response. Ollama reported 437.5 MiB resident and zero VRAM bytes. This is the observed allocation at context 2,048 and does not include peak process or total system memory.
- Acquisition 27.068 s. Package/model/runtime check UTC `2026-12-30T07:51:12.665828+00:00`. Smoke call 3232.4 ms, separate from evaluation latency.

## SmolLM2 360M

Hugging Face Smol Models Research. The developer card describes a compact English-focused instruction model with factuality limitations. Its upstream history was checked. The exact upstream commit used for this quantized package was not established.

- Developer model ID `HuggingFaceTB/SmolLM2-360M-Instruct`. [Developer model card](https://huggingface.co/HuggingFaceTB/SmolLM2-360M-Instruct)
- Local package `smollm2:360m-instruct-q4_K_M` (GGUF Q4_K_M). [Ollama registry](https://ollama.com/library/smollm2:360m-instruct-q4_K_M)
- Exact package SHA-256 `4ca41655e80ee494d564982eb1480e01af4ca817575c149b54f4c2aa0d225cc8`.
- Exact weight blob `sha256:9ab1ce2cb2faca2f83ec775648ae5bb5493184469d1efd3efdd8191ff78b4d8e`. Package size 270,603,315 bytes.
- License Apache-2.0. The corresponding text was present in `ollama show`. [License source](https://huggingface.co/HuggingFaceTB/SmolLM2-360M-Instruct/blob/main/LICENSE)
- CPU runtime readiness verified by a successful smoke response. Ollama reported 362.9 MiB resident and zero VRAM bytes. This is the observed allocation at context 2,048 and does not include peak process or total system memory.
- Acquisition 25.339 s. Package/model/runtime check UTC `2026-12-30T07:51:12.789836+00:00`. Smoke call 2745.3 ms, separate from evaluation latency.

## Llama 3.2 1B

Meta. The developer model card covers text assistant and summarization use, including English. The upstream history endpoint was not accessible without model access. The local Ollama package and weight hashes identify the actual tested version without the gated raw checkpoint.

- Developer model ID `meta-llama/Llama-3.2-1B-Instruct`. [Developer model card](https://huggingface.co/meta-llama/Llama-3.2-1B-Instruct)
- Local package `llama3.2:1b` (GGUF Q8_0). [Ollama registry](https://ollama.com/library/llama3.2:1b)
- Exact package SHA-256 `baf6a787fdffd633537aa2eb51cfd54cb93ff08e28040095462bb63daf552878`.
- Exact weight blob `sha256:74701a8c35f6c8d9a4b91f3f3497643001d63e0c7a84e085bed452548fa88d45`. Package size 1,321,098,329 bytes.
- License Llama 3.2 Community License. The corresponding text was present in `ollama show`. [License source](https://ollama.com/library/llama3.2:1b/blobs/fcc5a6bec9da)
- CPU runtime readiness verified by a successful smoke response. Ollama reported 1386.9 MiB resident and zero VRAM bytes. This is the observed allocation at context 2,048 and does not include peak process or total system memory.
- Acquisition Cached; original download time N.V.. Package/model/runtime check UTC `2026-12-30T07:51:12.923268+00:00`. Smoke call 6894.8 ms, separate from evaluation latency.

## Selection axes and filters

- **Privacy.** All candidates use the same local endpoint without proxy forwarding, embedding calls or connected tools. Full device traffic and evidence removal remain untested under EC06.
- **Lineage and license.** Each local artifact has a pinned manifest and weight hash. Qwen and SmolLM2 use Apache-2.0. Llama has custom license and acceptable-use conditions. Quantization source commit alignment remains unverified.
- **Performance.** Compare the private 10-item outcomes and successful warm-call medians in the [MSDR](week5_model_selection_decision_record.md), using the same inputs and rubric. Cross-publisher public benchmarks use different tasks and checkpoints and are unsuitable for ranking this screened workflow.
- **Functionality.** All three manifest capabilities include text completion and all returned text in the smoke test. The JSON grammar is imposed by the local runtime; citation, abstention and redirection semantics were tested separately.
- **Control.** Local manifests allow repinning, local execution and controlled generation. Runtime templates and tokenizers are model-dependent. No remote inference fallback was configured.
- **Cost.** Cache sizes, warm elapsed time, usage and residency were observed. The [cost note](week5_cost_analysis.md) keeps the energy scenario separate from total ownership cost.
- **Effort.** Qwen and SmolLM2 needed downloads; the larger Llama checkpoint was already cached. CPU-only recovery was used uniformly. All need version checks, prompt and safety work, local deployment and regression tests.

The [hard-filter matrix](week5_hard_filter_matrix.csv) lists the distinct preflight and acceptance checks. Build and fine-tuning were deferred because the governed corpus is neither a training collection nor a held-out generalization test. A hosted route would transmit learner material off device and fails RAI1 for this design. Adopting existing weights locally is appropriate for comparison; all three failed the predeclared integration gate.
