# StudyPilot AI — Week 1 Project Scope

**Course:** SAIA3113 AI Engineering  
**Project type:** Individual semester project  
**Target users:** Universiti Teknologi Malaysia (UTM) students  
**Working title:** StudyPilot AI — A Multilingual, Document-Grounded Study Companion

## 1. Project Overview

StudyPilot AI is a student-facing study companion that helps UTM students turn their own learning materials into organised revision resources. A student uploads a permitted lecture slide deck, PDF, or document. The system extracts and organises the content, then supports source-grounded summaries, explanations, practice questions, answer feedback, and a simple visual concept map. Students can interact with the interface in English, Chinese, or Bahasa Melayu.

The uploaded learning material remains the primary source of truth. StudyPilot AI is intended to help students understand and practise course content; it is not an official UTM teaching platform and does not replace lecturers, textbooks, or independent checking.

## 2. Problem Statement

Students often study from materials distributed across different files and formats. Preparing revision notes, identifying relationships between topics, and creating practice questions from those materials can require repeated manual work. General-purpose conversational AI can explain concepts, but a student may still need to provide the relevant course material and check whether an answer is supported by the lecturer's slides.

StudyPilot AI will investigate a narrower, document-grounded workflow: students upload learning materials and receive revision support that is linked back to the supplied source. The engineering problem is to retrieve relevant content, generate useful learning outputs, and make the relationship between each answer and its source visible. The system must also communicate uncertainty when the uploaded material does not contain enough information.

This is a proposed problem framing, not a claim that all UTM students experience the same difficulty. The need and usability of the proposed workflow will be examined through project evaluation.

## 3. Target Users and Use Context

**Primary users:** UTM undergraduate students who want to revise using their own lecture notes, slides, and permitted course documents.

**Typical use case:**
1. A student creates a study workspace for a course or topic.
2. The student uploads permitted learning materials.
3. StudyPilot AI extracts text and organises it into source-linked sections.
4. The student requests a summary, asks a question, views a concept map, or generates practice questions.
5. The student answers practice questions and receives feedback with references to the uploaded material.

**Languages:** English, Chinese, and Bahasa Melayu for the user interface and supported interactions. The language of the source document may differ from the response language. Translation or paraphrasing must not change technical meaning.

## 4. Existing Solutions and Initial Limitations

The following are initial examples of adjacent tools, not claims that a complete market analysis has been performed.

| Existing solution | Relevant capability | Initial limitation / opportunity for StudyPilot AI |
|---|---|---|
| NotebookLM | Works with user-provided sources and supports source-grounded study and question workflows. | StudyPilot AI can be evaluated as a coursework prototype focused on a simple UTM-student revision flow, multilingual interaction, visible source references, and practice feedback. This is a proposed differentiation, not a claim that NotebookLM lacks these features. |
| Quizlet | Provides digital flashcards and study activities. | A student may need to create or import study sets and maintain them. StudyPilot AI will explore generating revision material directly from uploaded course documents. |
| General-purpose conversational AI | Explains concepts and answers natural-language questions. | Answers may not be constrained to a particular lecturer-provided document unless the user supplies and checks the source. StudyPilot AI will make uploaded materials the explicit grounding context. |

A more detailed feature comparison and supporting references should be completed during the next project refinement stage. Product capabilities can change, so the comparison must be checked against current official product documentation before final reporting.

## 5. Engineering Gap / Limitation

The project will investigate how to build a manageable study workflow in which generated learning support remains traceable to the student's uploaded materials. The main engineering challenge is not simply generating fluent text. It is to retrieve relevant passages, produce explanations and questions that are supported by those passages, preserve technical meaning across supported languages, and avoid presenting unsupported answers as facts.

The project will evaluate whether document-grounded retrieval and explicit source references improve answer traceability compared with responses generated without retrieved source context. This is an initial engineering question; the expected improvement has not yet been demonstrated.

## 6. Initial Project Objectives

- **O1:** To design and implement a document-ingestion and retrieval workflow that allows UTM students to upload permitted learning materials and retrieve relevant source passages.
- **O2:** To develop a multilingual study-support interface that generates source-grounded summaries, explanations, concept representations, and practice questions from uploaded materials.
- **O3:** To evaluate the system's retrieval relevance, source support, generated-question quality, response usability, and processing performance using a documented test set.

## 7. Proposed AI System and Main Features

### 7.1 Core workflow

1. **Upload and validation:** Accept selected learning-material formats, validate file type and size, and report unsupported or unreadable files.
2. **Text extraction and preparation:** Extract text, preserve available page or slide references, split content into manageable chunks, and record document metadata.
3. **Indexing and retrieval:** Create text embeddings and retrieve relevant chunks for a student's question or requested study task.
4. **Grounded generation:** Provide retrieved passages to a language model with instructions to answer from the supplied sources, cite the relevant page/slide/section where available, and state when evidence is insufficient.
5. **Learning tools:** Generate summaries, concept-map data, practice questions, answer explanations, and topic-based revision sets.
6. **Feedback and progress:** Record practice attempts and basic progress within the student's workspace. Progress indicators are descriptive and must not be presented as a validated measure of mastery.

### 7.2 Planned user-facing features

- Personal course/topic workspaces.
- Upload and manage permitted lecture materials.
- Source-grounded question answering with page/slide references where extraction permits.
- Topic summaries and key-concept explanations.
- Concept maps showing relationships between extracted concepts.
- Practice questions with answer checking and explanations.
- English, Chinese, and Bahasa Melayu interaction options.
- Basic revision history and progress overview.

### 7.3 Initial AI techniques

- Document parsing and text preprocessing.
- Text embeddings and semantic retrieval.
- Retrieval-Augmented Generation (RAG).
- Prompt-constrained question and explanation generation.
- Structured output for concept-map nodes and quiz items.
- Rule-based validation of required fields, source references, and answer format.

The final model, embedding method, vector store, and deployment arrangement will be selected after feasibility tests. No model performance is claimed at this stage.

## 8. Initial Data Sources

The system's main project data will be learning materials uploaded by the student with permission to use them for the prototype. The following publicly accessible documents provide initial, legally accessible test material and student-domain context. Access and licensing conditions must be checked before downloading, redistribution, or committing copies to a public repository.

| Source | Intended use in the prototype | Access / usage note |
|---|---|---|
| UTM Academic Circular No. 6/2026 — Academic Calendar Session 2026/2027 | Small institutional-document test case for document extraction, retrieval, and citation display. | Public UTM circular. Use the official source URL; do not imply it represents lecture content. |
| UTM Faculty of Computing Undergraduate Handbook 2026/2027 | Test case for retrieving student-facing academic information and section references. | Publicly accessible faculty handbook. Confirm the current version before use. |
| OpenStax Biology 2e, Preface / textbook | Open educational resource for testing extraction, topic summaries, concept relationships, and question generation. | OpenStax states the textbook is available online and under an open licence; retain attribution and follow the stated licence. |

**Source URLs**
- UTM Academic Circular No. 6/2026: https://dvcai.utm.my/wp-content/uploads/2026/05/PEKELILING_AKADEMIK_BIL_6_KALENDAR_AKADEMIK_20262027_signed.pdf
- UTM Faculty of Computing Undergraduate Handbook 2026/2027: https://comp.utm.my/wp-content/uploads/2026/10/FC-UTM-UG-Handbook-2026-2027-v3.pdf
- OpenStax Biology 2e: https://openstax.org/books/biology-2e/pages/preface

These documents are initial public test sources, not a substitute for obtaining consent or permission for private lecture slides. The project must not publish classmates' uploads, lecturer-only materials, personal data, or copyrighted files without permission.

## 9. Initial Evaluation Criteria

The following criteria define what will be measured later. Numerical targets will be set after a pilot test and review of the available test set; no results are claimed in Week 1.

| Evaluation area | Initial measurement approach | What a successful result should demonstrate |
|---|---|---|
| Retrieval relevance | Manually label relevant source passages for a fixed set of questions; calculate Recall@k or Precision@k. | Retrieved passages contain the information needed to answer the question. |
| Source support | Review generated claims against cited source passages using a documented rubric. | Important factual claims are supported by the cited uploaded material; unsupported questions trigger an uncertainty response. |
| Question quality | Rate generated questions for relevance, clarity, answerability, and alignment with the source. | Questions test concepts present in the uploaded material and have defensible answers. |
| Answer feedback | Compare feedback and explanations with a prepared answer key and source passages. | Feedback identifies the correct concept and explains errors without inventing unsupported facts. |
| Multilingual consistency | Test equivalent questions in English, Chinese, and Bahasa Melayu and review technical meaning. | The response language changes while key technical meaning and source grounding remain consistent. |
| Usability | Conduct a small, consent-based task evaluation with students and record task completion and feedback. | Students can upload material and complete a revision task without unnecessary complexity. |
| Performance | Record document-processing time and response latency under a stated test setup. | Processing is sufficiently responsive for the intended prototype workflow; report actual measurements. |

## 10. Responsible AI Risks and Initial Controls

1. **Hallucinated or unsupported study content.** A generated explanation or answer key may contain errors.  
   *Initial control:* Ground generation in retrieved passages, display source references, instruct the system to abstain when evidence is insufficient, and evaluate claims against source material.

2. **Incorrect or misleading practice questions.** Generated questions may be ambiguous, have multiple defensible answers, or test content absent from the source.  
   *Initial control:* Validate question structure, retain supporting source passages, and use a human-reviewed test set during evaluation.

3. **Privacy and confidentiality of uploaded files.** Students may upload personal information or restricted teaching materials.  
   *Initial control:* Provide upload warnings, minimise stored personal data, restrict access to each user's workspace, define retention/deletion behaviour, and exclude private uploads from public GitHub.

4. **Copyright and unauthorised redistribution.** Uploaded lecture slides or textbooks may not be licensed for redistribution.  
   *Initial control:* Require users to upload only material they are permitted to use; do not publish uploaded files or extracted text in the public repository.

5. **Translation drift.** Technical terms may be mistranslated across English, Chinese, and Bahasa Melayu.  
   *Initial control:* Preserve original technical terms where useful, show the source passage, and include multilingual review cases in evaluation.

6. **Over-reliance on generated progress indicators.** A high quiz score may be mistaken for complete understanding.  
   *Initial control:* Describe progress as practice history, not a certified mastery score, and encourage students to revisit source materials.

## 11. Project Scope and Boundaries

**Included in the initial project scope**
- Student document upload and management.
- Text extraction, chunking, indexing, and retrieval.
- Source-grounded question answering and summaries.
- Concept-map representation generated from supplied material.
- Practice-question generation and answer explanations.
- English, Chinese, and Bahasa Melayu interaction.
- Basic practice history and evaluation logging.

**Excluded from the initial project scope**
- Replacing the UTM Learning Management System or official academic services.
- Predicting examination questions or guaranteeing examination results.
- Automatically accessing private university systems or student records.
- Training a large language model from scratch.
- Publicly sharing uploaded course materials.
- Supporting every possible file type or every academic discipline in the first prototype.
- Treating AI-generated answers as official lecturer guidance.

## 12. Initial Repository Plan

The project repository will maintain a clear separation between documentation, source code, notebooks, evaluation artefacts, prompts, and permitted sample data.

```text
StudyPilot-AI/
├── README.md
├── .gitignore
├── docs/
│   ├── week1_project_scope.md
│   ├── week1_observation_sheet.md
│   ├── week1_system_map.png
│   └── week1_system_map.drawio
├── data/
│   └── README.md
├── src/
│   └── README.md
├── notebooks/
│   └── README.md
├── prompts/
│   └── README.md
└── evaluation/
    └── README.md
```

Only files that are permitted for public distribution should be committed. Private student uploads, credentials, API keys, raw personal data, and restricted course materials must remain outside the public repository.

## 13. Week 1 Status and Next Steps

This document is an initial project scope. The project has not yet demonstrated retrieval accuracy, answer correctness, question quality, multilingual consistency, or usability. Those claims require implementation and evaluation evidence.

The next step is to refine the requirements, architecture, and evaluation criteria in Topic 2. The project team should also confirm the permitted sample documents and file formats before implementing ingestion.
