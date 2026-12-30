# Topic 5 | Local inference cost and ownership

Measured resource evidence comes from the CPU comparison on 30 December 2026. The ten successful timed calls per model comprise the timing base. Ollama reports input and generated token counts. Input/prompt counts are interface measurements and prompt cache accounting can differ by request. Downloads happened before evaluation and model loading occurred separately in the readiness smoke. The existing Llama download duration is unknown.

| Candidate | Sum of ten warm requests (s) | Input / output tokens | Scenario energy MYR | Setup download | Cold smoke (ms) |
| --- | ---: | ---: | ---: | --- | ---: |
| Qwen2.5 0.5B | 7.647 | 2368 / 361 | 0.000064 | 27.068 s | 3232.4 |
| SmolLM2 360M | 7.126 | 2543 / 463 | 0.000059 | 25.339 s | 2745.3 |
| Llama 3.2 1B | 13.524 | 2483 / 290 | 0.000113 | Cached; original download time N.V. | 6894.8 |

The scenario uses a uniform **60 W** active whole-laptop assumption and **MYR 0.50/kWh** as an illustrative sensitivity rate. These are declared assumptions rather than measured wall power or a quoted tariff. Formula `elapsed_ms / 3,600,000 × 0.060 kW × 0.50 MYR/kWh`. Doubling either assumption doubles the resulting estimate. The measured request durations drive the variation. Self-hosting does not incur a metered provider inference charge in this run, but it consumes energy, hardware, cache storage, time for updates and test maintenance. CPU and GPU power, idle allocation, depreciation, time spent troubleshooting and complete TCO were not measured. The scenario omits those elements as well as download and smoke time.

Observed package storage is 397,821,319 bytes for Qwen, 270,603,315 bytes for SmolLM2, and 1,321,098,329 bytes for Llama. Model residency is reported in the [candidate evidence](week5_candidate_evidence.md). Purchase decisions need a real tariff or measured energy and expected request, concurrency and maintenance volume.
