# Topic 3 to Topic 4 Data Handoff — StudyPilot AI

## Source
The input is the final StudyPilot AI Topic 3 Part A and Part B ZIPs. The Part B prepared JSONL contains 7 records from two course-supplied synthetic English sources. Its original SHA-256 is `73c64f4979eb535b030dffa74a837e0702954ae154261af9424de954d8d27f62`.

## Conversion
The Topic 4 lab expects `data/prepared_chunks.jsonl` and `data/chunks.pkl`. The JSONL conversion retains the original chunk ID and text and nests all remaining Topic 3 fields under `metadata`. The pickle contains seven `types.SimpleNamespace` objects exposing `.page_content`, `.metadata`, and `.chunk_id`, which matches the attributes used by the lecturer's sample code without adding an unpinned LangChain dependency.

## Integrity
The pair was reloaded and checked record-by-record. Count, chunk ID, text and metadata match. No source text was rewritten and no records were added or removed. The clean pair retains all seven records because no exact duplicates or hard structural failures were found.

## Limits
The final Part B ZIP contains prepared data and manifests, not the original PDF/TXT bytes. Part A supplies the source inventory and inspection evidence. Independent re-extraction and character-span verification require the authorised raw source archive. This is a format conversion, not a new Topic 3 extraction run.
