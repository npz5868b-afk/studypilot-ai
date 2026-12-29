# StudyPilot AI V1 Architecture and Decisions

SAIA3113 AI Engineering · Topic 2 Lab Part C · Version 1.0

This is the conceptual architecture for the [Part A requirements](week2_requirements.md) and [Part B evaluation criteria](week2_evaluation_criteria.md). The [diagram](week2_architecture_v1.png) is also available as an [editable Draw.io file](week2_architecture_v1.drawio).

## C1 Simplest Architecture

**User → AI application / interface → AI capability → response / output**

A UTM undergraduate selects a study task and submits a question or topic. The AI capability produces an explanation, revision summary, concept view or practice activity. The interface returns the study aid or a clear next step.

That path alone does not make a response traceable to a particular page of the student's upload, enforce the task boundary or show whether the study aid is good enough. The next step adds explicit capabilities for those requirements.

## C2 Architecture Needs

| Requirement or criterion | What the simple flow lacks | Architecture response |
| --- | --- | --- |
| FR1, NFR3, RAI1 · EC06, EC08 | A defined lifetime and rejection path for untrusted learner files. | A02 Study interface manages the active document. A07 Active learning material is session-local. A08 Document processing checks accepted formats and limits, and extracts usable text or returns a reason. |
| FR2, RAI2 · EC01, EC04 | Access to the learner's source, plus the ability to verify its page or section. | A08 preserves locations in A09 Source passages. A04 Evidence retrieval selects passages from the active material and passes their source references with them. |
| FR3–FR6, NFR2, RAI4 · EC02, EC03 | Outputs suitable for revision, a concept structure or answer feedback, with a consistent reference path in all supported languages. | A02 holds the interface language, and A04 retrieves same-language evidence. A05 Study-aid capability uses selected evidence to prepare a grounded study aid. A06 Check and display verifies supplied reference IDs and presents the output or a clear status. The same evidence path supports separate evaluation of future multilingual generation. |
| FR7, RAI3 · EC05 | An explicit path for requests that should receive no factual answer. | A03 Scope check rejects unsupported tasks. A04 tests whether relevant evidence exists. Either condition routes to A06 for a reason and a next step. |
| NFR1 · EC07 | A repeatable way to observe evidence turnaround time. | A10 Evaluation point observes defined inputs, outputs and timing. The default response path reuses the active passages and can expose evidence without waiting for optional synthesis. |
| NFR4 · EC09 | An observable first-time workflow through upload, finding a cited passage or source-backed study aid, source inspection and practice. | A01 Learner performs the tasks through A02 Study interface. A04 retrieves source passages, A05 prepares the study aid and practice item, and A06 displays the supported outputs and citations. A10 records step completion and elapsed time during the observed trial. |

## C3 V1 Conceptual Architecture

![StudyPilot AI V1 conceptual architecture with local material processing, evidence retrieval and an explicit withholding path](week2_architecture_v1.png)

The learner's uploaded document goes through validation and text extraction before any passage can be used. Source locations travel with the passages. In the request path, a permitted study task passes through retrieval, then grounded study-aid preparation. The display step verifies that the returned references belong to the selected passages and sends the cited aid or a next step back to the learner. If the task is outside scope, the evidence is insufficient, or the references are invalid, the interface provides a clear status and a study-oriented next step. A syntactically valid reference still needs semantic review under EC04.

The learner-facing path and document handling stay on the device. A10 is an evaluation observation point for consented or synthetic test cases. It supplies only sanitised outcomes for coursework evidence and has no role in answering questions.

## C4 Architecture Decisions and Traceability

### ADR 01 Access to the active document

- **Decision.** Determine where the evidence for a study output comes from.
- **Requirement and constraint.** O1, FR2 and RAI2 require relevant, verifiable locations in the active document.
- **Alternatives considered.** Use a general model on its own, include the entire active document for every study request, or retrieve a small set of passages with locations.
- **Selected option.** Preserve page or section metadata during extraction and retrieve relevant passages at request time. Pass the selected evidence and reference IDs to the study-aid capability.
- **Trade-off accepted.** Ranking and metadata management add work, and a good passage can be missed. A bounded evidence set keeps citation review and response cost manageable.

### ADR 02 Local, single-document sessions

- **Decision.** Choose where uploads, queries and working evidence are handled.
- **Requirement and constraint.** FR1 and RAI1 require learner control over an active file and no off-device transfer or application-managed persistent copy of its content.
- **Alternatives considered.** Use a cloud study workspace, keep a persistent local library, or use one temporary on-device document context.
- **Selected option.** Use one on-device active context. Clear the current passages and derived output when the learner clears or replaces the file. Keep academic test records sanitised.
- **Trade-off accepted.** Learners may have to upload a file again, and the available compute depends on their device. The smaller state makes document isolation and privacy easier to verify.

### ADR 03 Explicit scope and reference checks

- **Decision.** Choose how to withhold study output when scope, evidence or citations fail.
- **Requirement and constraint.** FR7 and RAI3 require a clear boundary. RAI2 requires references a learner can verify.
- **Alternatives considered.** Rely on generation instructions, require manual approval for every answer, or combine a scope decision, evidence check and reference check.
- **Selected option.** Check scope before preparing an answer. Withhold unsupported output or fall back to referenced excerpts when appropriate. Check the response's citation IDs before display and keep an independent semantic-support test.
- **Trade-off accepted.** The checks can refuse some answerable paraphrases and add processing. A clear prompt to rephrase or provide material gives the student a way forward.

### Initial requirements traceability matrix

| Objective | Requirement | Evaluation criterion | Architecture element | Later evidence |
| --- | --- | --- | --- | --- |
| O1, O3 | FR2 | EC01 Relevant evidence with a usable location | A04 Evidence retrieval; A08 Document processing; A09 Source passages | Locked gold passage list, first-three ranked lists and location hit outcomes. |
| O2, O3 | FR3, FR6, NFR2, RAI4 | EC02 Correctness of evidence-view outputs and future generated explanations and summaries | A02 Study interface; A04 Evidence retrieval; A05 Study-aid capability; A06 Check and display | Matched language fixtures, individual ratings and separate correctness-gap summaries for the evidence baseline and future generation stage. |
| O2, O3 | FR4, FR5 | EC03 Usable recall questions, feedback and concept views | A05 Study-aid capability; A06 Check and display | Reviewed item and concept outputs with correct and incorrect answer attempts. |
| O1, O2, O3 | FR2–FR5, RAI2 | EC04 Citation presence and source support | A04 Evidence retrieval; A06 Check and display; A09 Source passages | Per-output citations, cited excerpts, review reasons and rate calculations. |
| O2, O3 | FR7, RAI3 | EC05 Handling unsupported and out-of-scope requests | A03 Scope check; A04 Evidence retrieval; A06 Check and display | Locked boundary cases with expected behaviour and observed reasons for withholding. |
| O1, O3 | FR1, RAI1 | EC06 Local handling and evidence removal | A02 Study interface; A07 Active learning material; A09 Source passages; A10 Evaluation point | Sanitised network and application-state checks using synthetic markers. |
| O3 | NFR1 | EC07 Evidence-view response time | A02 Study interface; A04 Evidence retrieval; A06 Check and display; A10 Evaluation point | Full latency observations, environment record and nearest-rank p90 calculation. |
| O1, O3 | FR1, NFR3 | EC08 Invalid upload recovery | A02 Study interface; A08 Document processing; A06 Check and display | Invalid fixture categories, user-visible errors and valid retry outcomes. |
| O2, O3 | NFR4 | [EC09 First-Time User Usability](week2_evaluation_criteria.md#protocol-8-first-time-user-usability) | A01 Learner; A02 Study interface; A04 Evidence retrieval; A05 Study-aid capability; A06 Check and display; A10 Evaluation point | Consent record, fixed fixture and prompt, completion times and de-identified step outcomes for five learners. |

### Final V1 architecture review

- **Requirement support.** Ingestion and retrieval cover input control and source access. The study-aid capability shares one evidence path across explanations, summaries, concept views and practice.
- **Knowledge and controls.** The active document, source locations, scope handling, insufficient-evidence route and reference checks are explicit. The review point is separate from study generation.
- **Technology choices.** The diagram identifies capabilities. It leaves model, index, framework and deployment choices open.
- **Simplification.** One active document, a single study-aid capability and a single display path avoid introducing account management, shared storage, a separate service per output or a production monitoring stack.
- **Later evidence.** The matrix names the artefacts required to assess the design. Topic 2 defines the tests and thresholds. Execution against the full evaluation workload comes later.

### Part C reflection

ADR 01 has the most consequential trade-off. FR2 and RAI2 require traceable evidence, so a small relevance-ranked set is justified even though ranking can omit the passage a learner needs. EC01 will show how often relevant material reaches the response path. EC04 will show whether the output actually uses it. The design accepts an abstention where support is weak rather than letting a fluent draft hide a retrieval miss.
