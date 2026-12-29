# StudyPilot AI Topic 3 Data Inventory

SAIA3113 AI Engineering · Part A · Pathway A — Documents

## 1. Data needs and source selection

StudyPilot AI prepares evidence from learning material selected by UTM students. Document ingestion, extraction and attribution are the data capabilities demonstrated in this lab. The classroom corpus is the **synthetic practice dataset** supplied in `Topic_3_Dummy_Datasets.zip`. The selected directory contains a PDF and a TXT, the two formats represented in the exercise. The source text is English and describes illustrative university material. Actual study material will consist of student-selected lecture notes, PDFs and TXT files processed with permission and local privacy controls.

| Topic 2 requirement | Data need | Classroom evidence and scope |
| --- | --- | --- |
| FR1 Document handling | A readable document, a declared format and an identifiable version. | The two exact paths, type, byte count and SHA-256 identify the actual inputs. Format and readability checks contribute evidence for EC08. |
| FR2 Evidence locations | Selectable text with the source filename and a PDF page or TXT section. | The one-page handbook and two-section FAQ provide two ways to trace a passage. This prepares location evidence for EC01. |
| RAI2 Source support | A source span that can be checked against exactly the same document version. | The notebook preserves source text and links each chunk to a normalized span and source checksum. This provides inputs for the later citation assessment EC04. |

Scope follows the [Topic 1 project definition](https://github.com/npz5868b-afk/studypilot-ai/blob/ec38bb8bd54d3146f80c4f558f19ebea33eebd1f/docs/week1_project_scope.md) and the [Topic 2 requirements](https://github.com/npz5868b-afk/studypilot-ai/blob/ec38bb8bd54d3146f80c4f558f19ebea33eebd1f/docs/week2_requirements.md).

## 2. Source inventory

| ID | Source relative to `data/raw/` | Identity and origin | Format and size | Access |
| --- | --- | --- | --- | --- |
| S01 | `topic3_dummy_datasets/01_documents/student_handbook_demo.pdf` | Synthetic student handbook. The page identifies the Teaching Team and 2026 Demo Edition. The course ZIP supplies the file. | Selectable-text PDF, 1 page, 1,705 bytes | Classroom practice. The raw file remains in authorised storage. |
| S02 | `topic3_dummy_datasets/01_documents/faq_demo.txt` | Undated synthetic FAQ supplied in the same course ZIP. The file heading identifies its synthetic status. | UTF-8 TXT, 171 bytes | Classroom practice. The raw file remains in authorised storage. |

**Source SHA-256.** S01 `3dc6270e4a2d072afe07502c27c0bb71a2305bf2e020f01cc86fe96d7950ec5e`. S02 `05461ed704d8c8cf8b7a609e2b4b4e7cb800a7fe16a68fe5805546a7b3e2f43f`.

## 3. Ingestion and inspection evidence

The executed notebook selected the two named archive members, verified both source fingerprints and saved the [inspection evidence](../data/week3_source_inspection.json). The run used Local Jupyter on Windows with Python 3.12.14 and pypdf 6.21.4. Its workspace separates raw inputs from prepared outputs. The notebook retains a Colab-compatible workspace definition.

| Input | Extracted and normalized text | Observed structure and quality |
| --- | --- | --- |
| S01 | 426 extracted characters, 425 after normalization. All text is on page 1, with zero empty pages and zero replacement characters. | The PDF is unlocked, and its metadata title is `untitled`. Visual inspection shows one column with an opening heading and four labelled sections. Extraction preserves their order and wording while reducing the visual spacing to single line breaks. |
| S02 | 171 decoded characters, 170 after normalization, with zero replacement characters. | Strict UTF-8 decoding succeeded. The file has six LF line endings, no BOM and two blocks separated by a blank line. The first block includes a synthetic label and a question–answer pair. The second contains another complete pair. |

The inspection preserves the synthetic labels and the PDF edition line as meaningful context. Both examples are short and readily extractable. Scanned pages, complex slide layouts and coverage in simplified Chinese or Bahasa Melayu require separate evidence. Retrieval accuracy and student learning also require separate evaluation.
