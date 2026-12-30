# StudyPilot AI repository audit

The maintenance branch improves the project entry page, dependency setup, archive navigation and verification. The Topic 6 and Topic 7 release refs, their application code and their assessed evidence remain available as published. [Before and after inventory](Repository_Tree.txt) · [Regression report](Regression_Test_Report.md) · [Security and privacy audit](Security_and_Privacy_Audit.md)

## Scope and inventory

The pre-maintenance Topic 7 tree contained 143 tracked files totalling 7,498,602 bytes. The audit enumerated every tracked path, the root, configuration, source, docs, notebooks, test and evaluation directories, and both remote release heads. Git history contained 22 reachable commits and 187 unique file blobs before the maintenance commit. The [tree inventory](Repository_Tree.txt) records the two snapshots at path level.

| Topic | Audited material |
| --- | --- |
| 1 | Original observation sheet, system map in PNG and Draw.io, individual scope and final Word/PDF report. The preserved submissions remain under `docs/lab1/`. |
| 2 | Requirements and scopes, evaluation criteria, architecture PNG and editable source, traceability and domain source register. |
| 3 | Colab notebook, inspection, preparation comparison, prepared JSONL, both lineage manifests and diagram. |
| 4 | Quality and bias reports, baseline and 76-chunk comparison evidence, prepared JSONL and PKL, configuration and notebook. |
| 5 | Candidate evidence, frozen ten-item protocol and cases, raw records, adjudication, CSV, decision and notebook. The supplementary benchmark is local. |
| 6 | Adopted generator, V1 service, prompt variants, output contract and context policy, CSVs, raw before/after evidence, PDF and notebook. |
| 7 | Hybrid retriever, active-document request path, recorded development, matched, security and browser checks, version bundle and notebook. |

## Findings and cleanup

| Finding | Disposition |
| --- | --- |
| The root README mixed historical instructions and current entry points. The old full-suite example installed only application dependencies. | Rewrote the README around the current V2 workflow, preserved V1, baseline links, scope, results, model pinning and the verified installation and test paths. Added a release index for all seven topics. |
| The original app and Topic 4 requirements pin different pypdf versions. The original pins are part of historical reproduction. | Retained both original files. Added a maintained app requirements file and a development requirements file. Historical coursework workflows remain documented under their original releases. |
| The V2 bundle includes the original lexical module, which previously lacked a path-specific line-ending rule. | Marked that file LF in Git attributes on the maintenance branch so a fresh Windows checkout can reproduce the fingerprint. Its Git blob is unchanged. |
| Five pairs of files are exact duplicates. | Retained all ten paths. The processed and pipeline-v1 Topic 3 outputs have separate manifests. The Topic 4 original and reviewed JSONL/PKL pairs identify different decisions with equal data. The matched empty or equivalent validation/duplicate CSVs track different cohorts. |
| The two largest tracked files are the registered IES PDFs, 3,821,931 and 1,018,713 bytes. | Kept them. Topic 4 extraction and comparison evidence references their bytes and pages. They are not part of the seven-chunk Topic 7 benchmark corpus. No model weights or Moodle archives are tracked. |
| Several report names, paths and saved evaluation records predate a common naming style. | Preserved the assessed paths. The new overview and release index explain them. Renaming would invalidate notebook, report or checksum references. |
| The local Topic 5 supplementary folder was untracked. A handful of ignored Lab 1 reference copies and generated caches were present. | Kept the local files. Added exact ignore rules to prevent accidental staging of the supplementary data, new test output and local submission ZIPs. |
| The notebook directory already contains five tracked notebooks. Its empty `.gitkeep` had no tracked references. | Removed the placeholder from the maintenance branch. |
| The release checksum tools were scattered across the historical workflows. | Added a read-only Python verifier under `scripts/` and kept the historic runners under `evaluation/`. The maintenance audit is in `docs/maintenance/`. |

The duplicate groups are `data/chunks.pkl` and `data/chunks_clean.pkl`, the two `prepared_text.jsonl` paths, `data/prepared_chunks.jsonl` and `data/prepared_chunks_clean.jsonl`, the two Topic 4 duplicate review CSVs, and the two Topic 4 validation CSVs. The separate pilot and follow-up result files remain independent evidence.

## Branch and history audit

GitHub exposed two heads and no tags before maintenance. The worktree and fetched releases had matching commits. Several Topic 4 commits reuse the same subjects and are distinct points in the same published history. [Release index](../../releases/README.md)

| Ref | Role |
| --- | --- |
| [main at 2ffdb10](https://github.com/npz5868b-afk/studypilot-ai/tree/2ffdb10ced96e13cf478b703b2f6584547af87fa) | Topic 6 V1 baseline and default branch |
| [topic7-v2 at 241469a](https://github.com/npz5868b-afk/studypilot-ai/tree/241469a1d1fcc5d044fce05db687bb7bf9ec36fe) | Assessed Topic 7 V2 release and maintenance parent |
| [maintenance/repository-audit](https://github.com/npz5868b-afk/studypilot-ai/tree/maintenance/repository-audit) | Documentation, safe dependency setup and verification tools |

For future work, branch from the relevant validated snapshot and cite the exact tested commit. Use a separate branch for dependency or behaviour changes that could affect results. Keep assessed branch tips available. Promote a new default only after a documented release decision and a clean regression run.

## Code and documentation review

The application has clear responsibilities across `src/study.py` for extraction and TF-IDF, `src/week7_retrieval.py` for hybrid retrieval, `src/ai_service.py` for guarded generation and `src/server.py` for loopback HTTP. Dataclasses preserve passage identities and retrieval outcomes. The published modules use bounded input checks and typed errors where relevant. Some experiment runners adjust their import path and the generation service reuses a transport helper from `src/week5_eval.py`. Changing that dependency direction would require a new verified release. The legacy direct explanation adapter remains for compatibility with prior callers and tests. The normal study route uses the pinned service.

Documentation and notebook evidence were validated as described in the regression report. Historical statements and measured outputs were retained. The audit checks links to the same repo and to pinned snapshots. Third-party citations were outside the repository-wide link check.

## Remaining issues

- Expanded quality, privacy, multilingual generation and security coverage require new evaluation with authorised inputs. The prototype and its defaults are for a private local workflow.
- PyPI advisory screening covers the exact tested package versions. It does not establish the security of local OS, model or browser installations. See the archived-environment limits in the [security audit](Security_and_Privacy_Audit.md).
- The 25 accessible Topic 2–7 ZIPs passed integrity checks. The archived Topic 1 deliverables were verified from Git. The audit did not locate standalone Topic 1 submission ZIPs in the inspected release folders.
- Access by a lecturer depends on private repository permissions. Protected-branch policy and instructor access were outside this audit.
