# Repository regression report

Independent Windows checkouts used Python 3.12.14. Topic 6 ran in a fresh historical application environment. The maintenance checkout ran with pip 26.2, pypdf 7.2.0 and jsonschema 4.26.0, installed from the maintained developer requirements. Both environments passed dependency consistency checks. Test and smoke outputs were saved separately from the release evidence.

| Check | Actual result |
| --- | --- |
| Topic 6 baseline suite at `2ffdb10` | 45 passed, no skipped tests |
| Maintained V2 checkout suite | 58 passed, no skipped tests |
| Live Topic 6 generator smoke | Permitted synthetic request returned a cited answer. The defensive refusal stopped before model invocation. |
| Live maintained V2 API and browser | 10/10 HTTP checks passed. The browser passed upload, hybrid paraphrase, locator display, revision, practice, cited draft, refusal visibility and replacement isolation. It recorded zero script errors and zero non-loopback requests. |
| Ollama runtime and bindings | Local Ollama 0.40.26 reported the exact generation and embedding tags and their locked manifest digests. The [V1 bundle](../../config/integration_bundle_v1.json) and [V2 configuration](../../config/week7_retrieval_config.json) record those digests. |
| Release checksums | Verified 13 entries for the V1 bundle and 32 for the V2 bundle. The new verifier also rejected a synthetic checksum mismatch and an out-of-checkout path. |
| Notebook integrity and replay | All five notebook schemas were valid and all saved code cells had execution counts. Counts were 9, 7, 5, 4 and 4 for Topics 3–7. No saved errors were found. Topic 6 and 7 each replayed four cells offline. The original notebooks stayed byte-for-byte intact. |
| Results and data | Parsed all 35 release JSON files, five JSONL files and 17 CSV files. Verified both Topic 3 prepared-output fingerprints. The Topic 5 suite checked frozen questions, score derivation and report consistency. The Topic 6/7 replay recomputed the published task and security summaries, and a separate check reconciled the Topic 7 CSV rows with their raw records. |
| Source and presentation | All 17 pre-maintenance Python files parsed. The new verifier compiled. The checked JavaScript passed Node syntax checks and both Mermaid architecture diagrams rendered in a local browser. The Word, PDF, Draw.io and PNG containers opened or parsed. |
| Submission archives | All 25 accessible Topic 2–7 ZIPs passed CRC checks. The 19 with individual saved hash receipts matched them. All 25 matched their pre-audit checksums after maintenance. |
| Repository paths and Git | Checked 164 relative paths, six pinned GitHub file paths and five Markdown anchors in the maintenance tree. Git object integrity passed. |

The full suite uses the existing Git history for coursework preservation assertions. The audits of Topics 3–5 saved notebooks checked the recorded code and evidence without rebuilding or rerunning those historical experiments. The live maintenance checks used synthetic inputs and did not replace the published scores.

## Reproduce

Run the setup and test commands in the [project README](../../README.md#tests-and-evidence). The [V2 reproduction guide](../week7_reproducibility.md) shows how to start the isolated Ollama runtime and run the API and browser checks with a separate output directory. To reproduce the original V1 behaviour, use the pinned [Topic 6 baseline](https://github.com/npz5868b-afk/studypilot-ai/tree/2ffdb10ced96e13cf478b703b2f6584547af87fa) and its historical dependency profile with trusted fixtures.
