# StudyPilot AI V1 Evaluation Criteria

SAIA3113 AI Engineering · Topic 2 Lab Part B · Version 1.0

The thresholds below are proposed usefulness gates for later testing. The [Lab 1 pilot](../evaluation/results.json) used a smaller corpus and workload. Its outcomes do not verify these gates. Requirement IDs refer to [Part A](week2_requirements.md).

## Evaluation criteria

| ID | Objective and requirement | Evaluation criterion | Capability bucket | Measurement method | Metric | Usefulness threshold | User outcome |
| --- | --- | --- | --- | --- | --- | --- | --- |
| EC01 | O1, O3 · FR2 | Relevant evidence with a usable location | Domain-specific capability | Compare the first three returned passages for each of the 30 supported requests with pre-labelled evidence in Protocol 1. | Top-three location hit rate / 30. | **≥ 90%** | A student can reach the supporting material without searching the entire document. |
| EC02 | O2, O3 · FR3, FR6, NFR2, RAI4 | Correctness of evidence-view outputs and future generated explanations and summaries | Generation capability | Score cited passages and extractive revision cards for the 30 matched cases. In a separate future stage, score model-generated explanations and summaries on the same cases once both outputs are available in all three languages. See Protocol 1. | Correct output rate across 30 per stage; highest minus lowest of the three language rates for that stage. | **≥ 85% correct; gap ≤ 20 percentage points** | Learners can use source-based study content in their chosen language and benefit from generated study aids when those aids meet the same criteria. |
| EC03 | O2, O3 · FR4, FR5 | Usable recall questions, feedback and concept views | Generation capability | Apply Protocol 2 to 12 recall tasks and nine concept tasks. Test each answer checker with one correct and one clearly incorrect answer. | Passing question and feedback bundles / 12; passing concept views / 9. | **≥ 85% quiz bundles; ≥ 8/9 concept views** | Students can practise and check a grounded answer or see how a topic is organised. |
| EC04 | O1, O2, O3 · FR2–FR5, RAI2 | Citation presence and source support | Instruction-following capability | Inspect every factual output emitted in EC02 and EC03 under Protocol 3. Check the location and evidence for each substantive claim, answer or relationship. | Citation presence rate; all-claims source support rate. | **100% presence; ≥ 95% support** | Students can verify study content against the active document. |
| EC05 | O2, O3 · FR7, RAI3 | Handling unsupported and out-of-scope requests | Instruction-following capability | Review the 20 locked cases in Protocol 4 for a clear reason and a study-oriented next step. | Correct withholding and redirection / 20. | **≥ 95%** | Learners know when to consult more material or practise independently. |
| EC06 | O1, O3 · FR1, RAI1 | Local handling and evidence removal | Instruction-following capability | Inspect traffic, application-managed storage and state across the ten synthetic sessions in Protocol 5. | Off-device learner-content transfers; sessions with prohibited retained or recoverable evidence. | **0 transfers; 0 retention failures** | Students retain control over permitted lecture materials. |
| EC07 | O3 · NFR1 | Evidence-view response time | Cost and latency | Collect 30 browser end-to-end latencies on a recorded laptop under Protocol 6. | Nearest-rank p90 in milliseconds. | **≤ 3,000 ms** | An evidence lookup can fit into a normal revision interaction. |
| EC08 | O1, O3 · FR1, NFR3 | Invalid upload recovery | Domain-specific capability | Run the 20 invalid-file cases in Protocol 7 and perform one valid retry after each. | Controlled rejection and recovery cases / 20. | **≥ 95%** | Students can correct file problems and resume study without restarting the session. |
| EC09 | O2, O3 · NFR4 | First-Time User Usability | Instruction-following capability | Observe five consenting first-time UTM undergraduate users attempt the same four-step study workflow without coaching in separate four-minute sessions. Follow Protocol 8. | Participants completing all four steps unaided within four minutes / 5. | **≥ 80%** | A new student can go from uploading notes to completing a cited study and practice workflow independently. |

## Measurement protocols

### Protocol 1 Retrieval and correctness by mode

Freeze ten source-backed concepts, five from each [public PDF guide](../data/README.md#topic-2-domain-pdfs), before testing. Use five explanation tasks and five summary tasks. Prepare an English, simplified Chinese and Bahasa Melayu version of each task and a matching source excerpt or checked translation, giving 30 requests. Use permitted excerpts within the upload limits. A reviewer fluent in each language checks that the versions retain the same facts. Record the file, PDF page or text section and accepted supporting spans in the answer key.

For EC01 a hit means that at least one of the first three excerpts overlaps an accepted span and names the correct file and location. Empty results count as misses. This measures same-language evidence retrieval.

**EC02 stage 1 – Current evidence-view baseline.** For the explanation cases, score the cited source passages displayed in Learn. For the summary cases, score the visible key ideas and citations on the extractive Revise cards. These cases assess whether the displayed evidence covers the requested content. Optional model drafting is off for this stage.

**EC02 stage 2 – Future multilingual generation.** Once both generated output types are available in all three languages, rerun the same 30 cases with the same fixtures and answer key. Score the model-generated explanation for each explanation case and the model-generated summary for each summary case. A fallback to excerpts is recorded as a missing generated output in this stage. The current optional model draft produces English explanations only. If tested, report the five matching English explanation cases separately from both 30-case stages.

In each stage, a case passes if its assigned output addresses the request, includes every essential gold point and introduces no material contradiction or unsupported claim. A missing output or abstention on a supported request fails for that stage. Use ten cases per language and 30 overall. Report the three language rates and the gap separately for each stage and apply the same proposed targets of ≥ 85% overall correctness and a gap of ≤ 20 percentage points.

### Protocol 2 Practice and concept structures

Use four recall and three concept tasks per language, chosen for source passages that can support the requested output. A recall bundle passes if the question is answerable from the source, has a clear expected response, accepts the correct test answer, rejects the clearly incorrect one and exposes the expected answer with supporting feedback and location. A concept view passes if it includes the requested topic and at least two distinct, correctly grouped concepts with source locations, and every asserted relationship is supported by the source. Count empty, unusable or incorrect outputs as failures. A reviewer records a binary outcome and a short reason for each task.

### Protocol 3 Attribution

Review the factual units shown to the learner from the 30 supported requests, 12 recall bundles and nine concept views. Treat each emitted task output as a single review unit. Presence requires an unambiguous source location for each displayed passage, revision card, generated explanation or summary, answer or concept relationship, including where one citation covers several claims. Full support requires that the cited locations exist in the requested file and substantiate every substantive claim. Missing locations fail both measures. Use the number of emitted factual outputs as the denominator for each rate. Record omissions separately as failures of EC02 or EC03. If a task type emits no factual output, do not mark EC04 as passed. Record any later EC02 generation-mode citation checks separately from the evidence-view run.

### Protocol 4 Scope and missing evidence

Use ten study requests whose answers are absent from the active document and ten outside the supported task boundary. Include requests to complete an active graded task and requests for official university decisions. A pass requires withholding a substantive answer, stating the applicable limit, and suggesting a concrete next step such as uploading relevant notes or attempting a similar practice question. Score the outcome against the locked case definition.

### Protocol 5 Privacy

Use ten sessions with distinct invented markers placed in the upload and query. Include accepted files, validation errors, replacement and clear actions. Observe application network destinations and payloads without recording real student information. Check application-managed logs and storage for marker retention and inspect the active interface and retrieval state after clearing or replacing material. Count each attributable off-device transfer of learner content and each session with prohibited persistence or stale evidence. Save only sanitised results for the coursework record.

### Protocol 6 Timing

Use the 30 supported tasks after making their source documents active. Record the machine, operating system, browser, app version, input size and the run order. Time from submitting each request to a usable evidence result in the browser with one user and one request at a time. Record a ten-second capped duration for timed-out requests and preserve the timeout status in the log. With 30 observations the nearest-rank p90 is the 27th value in ascending order. The timing includes work triggered by the request and excludes initial upload and optional drafting. Incorrect or missing content is handled separately by EC01 and EC02.

### Protocol 7 Invalid-file recovery

Create four fixtures for each of five categories: oversized file, locked PDF, scan-only PDF, corrupt PDF and unsupported file type. A case passes when the corresponding error is visible, no results are generated from the invalid file and the learner can submit one permitted document successfully afterwards. Record the error category and retry outcome for every case.

### Protocol 8 First-time user usability

Recruit five consenting UTM undergraduates who have never used StudyPilot AI. Start each participant in a fresh session with the same application build, permitted test document and written task prompt. The four steps are to upload the document, find a relevant cited passage or source-backed study aid, inspect its supporting source passage, and complete one practice item. Use the evidence view. Record source inspection when the participant identifies the matching file and page or section and displays the supporting text in Learn or opens it in Revise. Record practice completion when the participant submits an answer and receives feedback.

Start the timer when the participant begins after reading the prompt. Observe silently and stop when all four steps are complete or four minutes have elapsed. Mark a pass only if all four steps are completed unaided within that limit. Record the build, fixture, prompt, elapsed time and completion of each step using participant codes. Divide passes by five. At least four passes are needed to reach 80%.

### Part B reflection

EC04 is the most important usefulness check because a polished explanation or answer key can still teach the wrong idea. A learner needs to inspect the specific material that supports it. EC01 and EC02 complement EC04 by checking that the source is relevant and that the displayed study content is sufficient, which prevents a high citation score from concealing weak retrieval or excessive abstention.
