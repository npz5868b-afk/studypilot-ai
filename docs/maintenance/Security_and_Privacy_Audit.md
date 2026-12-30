# Security and privacy audit

The repository remains private. This audit reviewed the release snapshots and pre-maintenance Git history, the current dependency profiles and the local application controls. Results apply to the tested coursework environment.

## Repository and evidence

The audit screened 187 unique Git blobs from 22 pre-maintenance commits. It covered common private-key, API-token and cloud-key formats, student-number patterns, non-synthetic email addresses and local home paths. Word and PDF text and available metadata were included. No matches for those credential, student-number, email or local-path patterns were found. This is a targeted scan. It did not use OCR to discover text inside screenshots, verify GitHub member permissions, or establish a consent record for original coursework. A Lab 1 Word file retains an author metadata field. The audit does not expand access to those original submissions.

The local Topic 5 supplement was preserved and is now ignored alongside local outputs and submission archives. The original Topic 4 quality gate still limits controlled V2 retrieval evaluation to seven synthetic English chunks. The 76-chunk comparison, licensed source PDFs and original signed-off classroom materials keep their documented roles. The [source register](../../data/README.md) records source permissions and origin.

## Application boundary

- The application and the measured model services listen on local loopback. The pinned generation and embedding adapters explicitly use loopback and disable proxy routing and redirects. Cloud disablement is configured in Ollama by the operator. The browser sends its request to the local app. The browser regression observed zero non-loopback requests.
- The application uses one active file, bounded text extraction and request-local indexing. Its HTTP handlers suppress request logs and return no-store headers. The browser constructs passage text as text content. Generated text is released only after schema and citation membership checks, with the cited excerpts reconstructed from the active material.
- Recognised privacy and instruction-conflict cases stop or route to review as documented in Topic 7. Those controls are heuristic and were assessed with synthetic fixtures. Neither the local network checks nor the test results establish complete user-data isolation or production readiness.
- Use the maintained profile with permitted material. Historical notebooks that open saved pickle handoffs use the approved files and restricted readers. Do not provide unknown pickle files as evidence or enable the local HTTP app on a public listener.

## Dependency findings and action

The exact-version screen queried the [PyPI release JSON advisory field](https://docs.pypi.org/api/json/) for the historical Python environment and the separate Topic 4 pypdf pin. All 57 responses were resolved. No project files or learner data were sent.

| Finding | Action |
| --- | --- |
| Historical pypdf 6.20.1 returned 15 advisory entries. The Topic 4 pin 6.21.4 also appears in the advisory resolved in 7.2.0. | The new maintained profile installs pypdf 7.2.0. Keep the historical requirements files for checksum-bound reproduction with trusted fixtures. [pypdf advisory](https://github.com/advisories/GHSA-vxwm-8m4v-3m2w) |
| The older environment had pip 25.0.1, which returned six distinct advisory records after merging aliases. | The new setup upgrades pip to 26.2. [pip advisory and fix](https://github.com/advisories/GHSA-qwm4-qh6w-59xr) |
| The historical plotting stack resolved Pillow 13.0.0 with an advisory and no fixed version listed in its PyPI response. | The current app, tests and Topic 5–7 replay profile leave the optional historical plotting stack in the Topic 4 environment. [Pillow advisory](https://github.com/advisories/GHSA-rr9w-vmjp-9cg9) |

These findings concern published package advisories. No vulnerability reproduction was performed. Advisory metadata can change and does not cover the complete system, Ollama installation, browser, optional tools or project source behaviour.

The exact-version scan also resolved all 49 installed Python package versions in the fresh maintained regression environment. PyPI returned no active advisory entries for those versions at the time of the audit.
