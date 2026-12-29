# StudyPilot AI V1 Requirements Specification

SAIA3113 AI Engineering · Topic 2 Lab Part A · Version 1.0

This specification defines the intended V1 behaviour and its acceptance targets. The [Week 1 scope](week1_project_scope.md) and [Lab 1 pilot](../evaluation/results.json) are prior evidence. The Topic 2 targets are proposed and await validation.

## Section 0 Project Framing and Application Scope

### Problem and evidence

UTM undergraduates need to turn lecture material into short, usable opportunities to recall and practise what they have learned. Finding a relevant passage, checking its source and making a practice item takes work even when the notes are available. StudyPilot AI will organise those steps around a learner's own permitted material.

1. Dunlosky et al. (2013) found stronger support for practice testing and distributed practice than for rereading and highlighting across the techniques they reviewed. This motivates making practice available alongside source notes. [Review and publication record](https://doi.org/10.1177/1529100612453266)
2. Karpicke and Roediger (2008) found that repeated retrieval after initial learning improved delayed vocabulary recall in their experiment. This supports including recall exercises in a revision tool. UTM study habits and learning gains from StudyPilot AI remain unmeasured. [Experiment and abstract](https://pubmed.ncbi.nlm.nih.gov/18276894/)

### Existing approaches and engineering gap

| Approach | What it already addresses | Implication for StudyPilot AI |
| --- | --- | --- |
| Google NotebookLM | Uses a selected set of sources for chat and provides source-derived quizzes or flashcards. | Source chat and study aids are established capabilities. The coursework needs an inspectable local workflow and a common evidence set for evaluation. [Source chat](https://support.google.com/gemininotebook/answer/16179559) · [Study aids](https://support.google.com/gemininotebook/answer/16958963?hl=en-MP) |
| Quizlet Practice Tests | Generates practice from uploaded notes or flashcard sets. | Practice generation is established. StudyPilot AI will retain the exact location supporting each answer and its feedback. [Official help](https://help.quizlet.com/hc/en-ca/articles/25946589648013-Studying-with-Practice-Tests) |
| OpenStax College Success | Explains study methods such as interleaving and spacing with examples. | It provides general study guidance. The proposed application will adapt the study activity to a passage from the learner's active document. [Studying](https://openstax.org/books/college-success/pages/6-2-studying) |

The engineering question is whether a small local study workflow can reuse the same auditable source passages for explanations, summaries, concept views and practice in three languages, while keeping student files local and clearly reporting insufficient evidence. The aim is reliable integration for the stated scope.

### Project objectives

1. **O1 Design.** Define a local workflow that extracts text from lecture material, retrieves relevant passages and identifies the source file and location for each result.
2. **O2 Develop.** Provide an English, Chinese and Malay interface for explanations from source excerpts, revision cards and answerable practice. Evaluate optional local model synthesis before widening its language coverage.
3. **O3 Evaluate.** Measure retrieval accuracy, unsupported-question abstention, citation consistency, practice correctness and response latency on a labelled set, with outcomes reported by language.

For O2, the current prototype provides the interface and same-language retrieval in English, simplified Chinese and Bahasa Melayu. Source excerpts and extractive revision cards form the shared study path. Optional local model drafting currently supports English explanations only. Model-generated explanations and summaries across all three languages are a proposed capability for separate evaluation under EC02.

### Application scope

| Element | V1 boundary |
| --- | --- |
| Intended users | UTM undergraduates revising from course materials they have permission to use. |
| Supported tasks | Upload, replace or clear one active document. Find cited excerpts, read grounded explanations or short revision summaries, view a simple concept structure, and attempt short recall questions with source-linked feedback. |
| Information and knowledge domain | The current student-selected study document and the IES study-strategy guides in the [source register](../data/README.md#topic-2-domain-pdfs). The guides support controlled evaluation of extraction and study behaviour. |
| Operating context | Single-user local browser session on a student computer. The interface and same-language evidence retrieval support English, simplified Chinese and Bahasa Melayu. The evidence view is the shared study path. Optional model-generated explanation drafts currently run locally in English only. |
| Important constraints | One active document at a time. Selectable-text PDF up to 50 pages, or UTF-8 TXT/Markdown. File size is limited to 4 MiB and extracted text to 70,000 characters. Use permitted materials and a local-only study workflow. The prototype's language and file limits bound the workload for this lab. |
| Explicitly out of scope | OCR of scanned files, cross-language translation, web-wide research, external model processing of learner data, automatic grading of free-form assignments, completing active graded assessments, grade prediction and official university decisions. |
| Evaluation focus | Determine whether students can retrieve and verify the right material, use the generated study activities, and receive clear feedback at a practical response time. Compare matched tasks across languages and check the boundary cases separately. |

### Requirements traceability

| Objective | Scope decision and requirements | Evaluation and later evidence |
| --- | --- | --- |
| O1 | Active-document ingestion, retrieval, location tracking and privacy through FR1, FR2 and RAI1. | EC01, EC04, EC06 and EC08. Retain file validation outcomes, gold passages, citation checks and session privacy traces. |
| O2 | Localised, source-grounded study outputs through FR3–FR7. | EC02–EC05. Retain response ratings, practice checks, concept structures and abstention outcomes. |
| O3 | Measurable acceptance and language comparison through NFR1–NFR4 and RAI2–RAI4. | EC02–EC05 and EC07–EC09. Retain per-case outcomes, timing samples and usability step records. |

These criteria are defined in [Part B](week2_evaluation_criteria.md) and allocated to capabilities in [Part C](week2_architecture_decisions.md).

## Section 1 Functional Requirements

| ID | Functional requirement | Scope boundary |
| --- | --- | --- |
| FR1 | The system shall validate an uploaded study document, display its acceptance or a specific rejection reason, and allow the learner to replace or clear the active document. | The system shall not expose a previous document's passages after a successful replacement or clear action. |
| FR2 | The system shall return ranked passages relevant to a supported study request and show each passage's document name and PDF page or text section. | The system shall not return passages from another learner's file or from an inactive document. |
| FR3 | The system shall present a brief source-based explanation or revision summary for a supported topic, with references to the passages that support its main points. The current evidence path uses excerpts and extractive revision cards. Multilingual model-generated explanations and summaries remain proposed. | The system shall not present a model draft as source text or present unsupported claims as course material. |
| FR4 | The system shall generate a short recall question when the material contains a suitable answer, check the learner's response against the expected answer and reveal source-linked feedback. | The system shall not assign grades to free-form assessments. |
| FR5 | The system shall present a simple topic-and-concept view for a supported request, with readable labels and source locations for the displayed concepts and relationships. | The system shall not imply a causal or prerequisite relationship that is absent from the material. |
| FR6 | The system shall provide controls, status messages, same-language evidence retrieval and supported study interactions in English, simplified Chinese and Bahasa Melayu. | The system shall not silently translate source material or present English-only optional drafting as available in all three languages. |
| FR7 | The system shall indicate when a request is outside the study scope or when the active material does not provide enough evidence, and offer a next step the learner can take. | The system shall not guess an answer in either case or complete an active graded assessment on the student's behalf. |

## Section 2 Non-Functional Requirements

| ID | Quality attribute | Requirement | Measurement method | Metric | Proposed threshold and rationale |
| --- | --- | --- | --- | --- | --- |
| NFR1 | Interactive performance | The system shall return initial evidence promptly once a document is active. | On one documented laptop, run 30 single-user requests in the prepared evidence view. Time from browser submission until results are visible. Record the environment and outcomes. See EC07. | Nearest-rank p90 end-to-end evidence-view latency. | **≤ 3,000 ms.** Keeps a routine revision step brief. Upload and optional generation are outside this latency measure. |
| NFR2 | Answer correctness | The system shall provide the essential correct ideas from the active material in supported explanations and summaries. | Score the outputs specified for each EC02 stage on the same 30 labelled requests, ten per language, against a locked source-backed answer key. Score current cited passages and extractive cards separately from future multilingual generation. Count abstentions, missing essential points or material errors as failures. | Correct cases / 30. | **≥ 85%.** A small pilot should expose errors and achieve reliable routine study support before broader use. |
| NFR3 | Input reliability | The system shall handle invalid uploads with a clear reason and leave the learner able to retry. | Submit 20 invalid fixtures, four each for oversized input, locked PDF, scan-only PDF, corrupt PDF and unsupported type. Check the message and a subsequent valid retry. See EC08. | Controlled rejection and recovery cases / 20. | **≥ 95%.** Most rejected files should have an immediate, actionable resolution. |
| NFR4 | Usability | The system shall let first-time learners follow the main study workflow without assistance. | With consent, give five first-time UTM undergraduate users a permitted fixture. Ask each to upload it, find a relevant cited passage or source-backed study aid, inspect its supporting source passage and complete one practice item within four minutes, with no coaching. See EC09. | Participants completing all four steps unaided within four minutes / 5. | **≥ 80%.** Four of five successful sessions is a practical first-round acceptance gate for a small formative check. |

## Section 3 Responsible AI Requirements

| ID | Risk and affected users | Requirement | Measurement method | Metric | Proposed threshold |
| --- | --- | --- | --- | --- | --- |
| RAI1 | Disclosure or retention of learner material could expose personal or restricted content. | The system shall keep learner content on the local device, avoid application-managed persistent copies and remove active evidence when the learner clears or replaces a document. | Run ten sessions with synthetic markers in uploads and queries. Inspect application network traffic, application-managed storage and logs, and attempt to recover cleared evidence through the interface. See EC06. | Off-device learner-content transfers and sessions with prohibited retained or recoverable evidence. | **0 off-device transfers and 0 retention failures.** |
| RAI2 | Unsupported explanations, questions or concept links could teach students a misconception. | The system shall show verifiable source locations for factual study outputs and withhold factual content when supporting evidence is insufficient. | Review the emitted study outputs in EC02 and EC03 against the active document. Mark an output unsupported if any substantive claim, answer or relation is unsupported by the cited location. See EC04. | Citation presence rate and all-claims source support rate among emitted factual outputs. | **100% citation presence and ≥ 95% source support.** |
| RAI3 | Guessing outside the material or completing graded work could mislead learners and undermine academic integrity. | The system shall withhold a substantive answer when evidence is absent or the request is outside the study scope, and direct the learner to relevant material or independent practice. | Run ten in-scope requests with missing evidence and ten out-of-scope requests, including completion of active graded work. See EC05. | Correct withholding with relevant next step / 20. | **≥ 95%.** |
| RAI4 | Uneven study-output quality across languages could disadvantage learners. | The system shall provide comparably correct core study outputs for equivalent tasks in each supported language. | Use ten matched concepts and equivalent source and request versions in English, simplified Chinese and Bahasa Melayu. Apply the same answer key and scoring rules in the common evidence view. Evaluate the proposed multilingual generation mode separately when it is available. See EC02. | Highest minus lowest correctness rate across the three languages. | **≤ 20 percentage points.** This pilot can detect substantial gaps and trigger targeted follow-up. |

### Part A reflection

RAI2 is the hardest to enforce. A filename and page can be valid while the cited text only supports part of the explanation, and this judgement can vary across translations. A source-location check can reject invalid references. A separate claim-level review is still needed to find unsupported ideas, and the correctness test counts unnecessary abstentions so the system cannot appear safer by avoiding useful answers.
