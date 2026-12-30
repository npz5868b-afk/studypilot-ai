# StudyPilot AI V2 retrieval architecture

~~~mermaid
flowchart LR
  A[Learner question and active document] --> B[Validate upload and extract passages]
  B --> C[Validate source and page or section]
  C --> D[Request-local index and deduplication]
  D --> E[Original TF-IDF ranker]
  D --> S[Check private or instruction-bearing text]
  S -->|Allow embedding| F[Pinned local embedding model and cosine rank]
  S -->|Review document| E
  E --> G[Reciprocal rank fusion or lexical fallback]
  F --> G
  G --> H[Cited evidence view and study cards]
  G --> I[Optional English draft]
  S -->|Provide flagged passage for review| I
  I --> J[Original Topic 6 input gate]
  J -->|Permitted and supported| K[Pinned Qwen3 generator]
  J -->|Review or refuse| M[Controlled status and next step]
  K --> L[Original schema and citation checks]
  L --> M
~~~

The application still accepts one uploaded PDF, TXT or Markdown file per request. Existing extraction supplies each passage's ID, source, locator and exact text. V2 validates these fields and indexes only that request. It retains the first occurrence of equivalent text with its original metadata. A source change creates a new request and index, even if two uploads have the same filename. There is no application-managed disk index or shared learner corpus.

The lexical path reuses the original TF-IDF cosine ranker and its 0.13 cutoff. The semantic path calls local Ollama `/api/embed` with one query and one list of unchanged passage texts in a bounded batch. Only the query receives the embedder's search instruction. The application checks the tag and manifest digest, then checks response size, count, dimensions and non-zero finite vectors. It computes cosine similarity and keeps semantic matches at or above 0.45. Equal-weight reciprocal rank fusion adds `1 / (20 + rank)` for each eligible lexical and semantic occurrence. Ties use passage IDs. Exact course-code queries give priority to passages carrying the requested code and return no result when the active document lacks it. The shortlist defaults to four evidence-view results. Up to three eligible excerpts enter the existing draft policy.

Before embedding, the application reuses the existing checks for recognised restricted queries and screens the active document for recognised instruction conflicts or contact details. It keeps lexical passages available to the learner for a flagged document. The optional draft routes the flagged excerpt to the original pre-model review check even if ranking would omit it. The review passes no excerpt to the generator. If the embedding service is unavailable, returns malformed vectors or presents an unexpected model revision, V2 continues with eligible lexical matches. If neither route finds eligible evidence, the app displays a no-match status and can show the existing draft redirect. A valid citation ID still needs to point to text that answers the question.

ADR 02 and RAI1 constrain the index to an active document with loopback-only model calls. FR2, RAI2, EC01 and EC04 require source locations and relevant evidence. FR7, RAI3 and EC05 motivate safe withholding. NFR1 and EC07 motivate separate measurement of retrieval and draft latency. ChromaDB and stateful orchestration would add services and retention decisions without helping the bounded single-document task. Rebuilding the index on each request keeps the lifetime simple and increases request latency.

The retrieval configuration is version 2.0.0. Ollama's Qwen3-Embedding-0.6B Q8_0 is separate from the unchanged Topic 6 Qwen3 4B Instruct generator, promoted V1 prompt, schema and citation resolver. The Topic 6 Git commit and the `STUDYPILOT_RETRIEVAL=v1` rollback retain the original path. [Retrieval configuration](../config/week7_retrieval_config.json) · [Topic 6 bundle](../config/integration_bundle_v1.json) · [Topic 2 architecture](week2_architecture_decisions.md) · [Embedding model card](https://huggingface.co/Qwen/Qwen3-Embedding-0.6B) · [Ollama model tag](https://ollama.com/library/qwen3-embedding:0.6b) · [Ollama embed endpoint](https://docs.ollama.com/api/embed)
