# StudyPilot AI Week 1 Project Scope

SAIA3113 AI Engineering · Universiti Teknologi Malaysia · Topic 1 Part C

## Project name and domain

StudyPilot AI is a document-grounded learning and revision assistant in higher education. Its initial focus is on helping UTM undergraduates revise from their own text-based lecture material.

## Problem statement

Lecture notes provide subject content, while students still need to identify relevant ideas and turn them into opportunities for practice. A student who only rereads slides may have few chances to recall an explanation or apply a study method before an assessment. StudyPilot AI will help students locate an explanation, inspect its source, review its key idea and attempt a short practice item drawn from the same material.

## Evidence of the problem

1. Dunlosky et al. (2013) reviewed ten learning techniques. They reported that students commonly relied on rereading and highlighting, assigned those methods low utility overall, and rated practice testing and distributed practice highly. This supports making recall practice readily available from existing notes. The review does not estimate how often UTM students use these study techniques. [Dunlosky et al.](https://doi.org/10.1177/1529100612453266)
2. Karpicke and Roediger (2008) used foreign-language vocabulary learning to compare repeated study and repeated testing. After an item had been learned, repeated testing improved delayed recall in that experiment. This supports including retrieval practice and keeping the learning effect of StudyPilot AI as a separate evaluation question. [Karpicke and Roediger](https://doi.org/10.1126/science.1152408)

## Initial related work and existing approaches

| Approach | Relevant contribution | Limitation for this project |
| --- | --- | --- |
| Google NotebookLM | Source-grounded chat with citation navigation and source-based quizzes or flashcards. | Its hosted service provides a product comparison, but the coursework needs an inspectable local pipeline and a reproducible evaluation record. [Chat documentation](https://support.google.com/gemininotebook/answer/16179559) · [Study tools](https://support.google.com/gemininotebook/answer/16958963?hl=en-MP) |
| Quizlet Practice Tests | Generates questions from uploaded notes or flashcard sets. | This workflow focuses on practice tests. StudyPilot AI will also expose the retrieved passage and its precise location before and after an attempt. [Quizlet documentation](https://help.quizlet.com/hc/en-ca/articles/25946589648013-Studying-with-Practice-Tests) |
| OpenStax College Success | Offers structured study advice and examples for higher education. | The study guide addresses general learning strategies. It cannot adapt those activities to an individual student's uploaded lecture material. [OpenStax §6.2](https://openstax.org/books/college-success/pages/6-2-studying) |

## Engineering gap

Source chat and automated quizzes already exist. The coursework question is whether a small local pipeline can reuse the same auditable evidence for explanation, short revision material and practice across English, Chinese and Malay materials. The application must also signal insufficient evidence and preserve the student's control over lecture files. A keyword search returns references, while passage ranking and optional grounded drafting can help the student decide what to read and practise. The preliminary implementation compares ranked retrieval behaviour with hand-labelled expectations before expanding to a larger corpus.

## Initial objectives

1. **O1 Design.** Define a local workflow that extracts text from lecture material, retrieves relevant passages and identifies the source file and location for each result.
2. **O2 Develop.** Provide an English, Chinese and Malay interface for explanations from source excerpts, revision cards and answerable practice. Evaluate optional local model synthesis before widening its language coverage.
3. **O3 Evaluate.** Measure retrieval accuracy, unsupported-question abstention, citation consistency, practice correctness and response latency on a labelled set, with outcomes reported by language.

## Target users and boundaries

The primary users are UTM undergraduates revising lecture notes and concepts. English, simplified Chinese and Malay are supported in the user interface and in same-language retrieval and practice. The initial workload is one active document at a time. The first implementation accepts selectable-text PDF and UTF-8 TXT or Markdown, with an optional English draft from a locally available model. Translation, scanned-document OCR, automated marking of free-form explanations, assessment submission and grade prediction are outside the initial release. Students should check source passages before relying on draft explanations.

## Public data sources

The initial document collection contains [OpenStax College Success §6.2](https://openstax.org/books/college-success/pages/6-2-studying), [OpenStax Psychology 2e §8.4](https://openstax.org/books/psychology-2e/pages/8-4-ways-to-enhance-memory) and the [IES Organizing Instruction and Study to Improve Student Learning practice guide](https://ies.ed.gov/ncee/wwc/practiceguide/1). The source register identifies the material used and explains how the original sample notes relate to each document. Student uploads are optional private study inputs. [Source register](../data/README.md)

## Comparison with EduAdvisor

Both systems rely on traceable documents, limited scope, retrieval and evaluation. EduAdvisor answers questions from institution-managed advising documents. StudyPilot AI works from a student-selected learning file and uses the cited content for self-study and practice. It makes no decisions about course registration or academic eligibility.

## Responsible AI risks

| Risk and impact | Initial control | Evaluation evidence |
| --- | --- | --- |
| An unsupported explanation or poor match could reinforce a misconception. | Apply a retrieval threshold, show passages and sources, and label model output as a draft. Validate that generated citation IDs were retrieved. | Assess passage relevance and answer entailment separately. Measure abstention on unrelated questions. |
| Lecture notes could contain confidential material, student details or restricted assessment content. | Process files on loopback, avoid retaining uploads, and direct students to use documents they are authorised to process. | Check the application for upload persistence or external requests and exclude personal files from evidence. |
| English, Chinese and Malay users could receive unequal retrieval quality or question phrasing. | Test each language independently and disclose the English-only AI draft. Preserve the language of the source excerpt. | Report each language's results on a balanced pilot and extend evaluation to diverse real material with permission. |
| Ambiguous prompts and terminology differences can hide a useful passage. | Show exactly which material was retrieved. If no match clears the threshold, request another term from the material. | Include short queries, paraphrases and unrelated questions when enlarging the labelled set. |
