# Reproduce the Topic 7 StudyPilot AI release

Use the private `topic7-v2` branch. The immutable Topic 6 baseline is `2ffdb10ced96e13cf478b703b2f6584547af87fa`. The controlled benchmark uses only the approved seven chunks, unchanged frozen ten items and original rubric. The browser and HTTP checks use small, separate synthetic fixtures. Keep the released evidence intact by selecting a separate experiment output directory.

## Local application

Install Python 3.12 and Ollama. From one PowerShell terminal, start a dedicated instance.

~~~powershell
$env:OLLAMA_NO_CLOUD = '1'
$env:OLLAMA_HOST = '127.0.0.1:11497'
$env:OLLAMA_NUM_PARALLEL = '1'
$env:OLLAMA_MAX_LOADED_MODELS = '2'
ollama serve
~~~

From a second terminal at the repository root, install the dependencies and pull the exact local model packages.

~~~powershell
python -m venv .venv
$py = './.venv/Scripts/python.exe'
& $py -m pip install -r requirements.txt
$env:OLLAMA_NO_CLOUD = '1'
$env:OLLAMA_HOST = '127.0.0.1:11497'
$env:STUDYPILOT_OLLAMA_PORT = '11497'
ollama pull qwen3:4b-instruct-2507-q4_K_M
ollama pull qwen3-embedding:0.6b
& $py -m src.server --port 8765
~~~

Open http://127.0.0.1:8765. Upload one permitted learning document and search for a topic. The ordinary result view uses hybrid retrieval. An English request can also use the optional guarded draft. Set `STUDYPILOT_RETRIEVAL=v1` in the application environment and restart to use the original keyword workflow. The server's `/api/study` response includes a retrieval status when V2 handles a question. Local reads from Ollama check the digests pinned in the [retrieval configuration](../config/week7_retrieval_config.json) and [unchanged Topic 6 bundle](../config/integration_bundle_v1.json).

## Experiments and tests

~~~powershell
$out = 'topic7_reproduction'
& $py evaluation/week7_run.py development --port 11497 --output $out
& $py evaluation/week7_run.py matched --port 11497 --output $out
& $py evaluation/week7_smoke.py --port 11497 --output $out
& $py -m pip install 'pandas==2.3.3' 'pandera[pandas]==0.31.0' 'matplotlib==3.10.8'
& $py -m unittest discover -s tests -v
~~~

Run the [notebook](../notebooks/week7_ai_enhancement.ipynb) in Jupyter from the checkout to validate and replay recorded evidence. The Python runner records new experiments separately. Allow for timing variation, model warm-up, hardware contention and runtime updates.

For the independent browser check, install Playwright for Node.js with its Chromium browser, or point `STUDYPILOT_BROWSER` to a Chromium or Edge binary. Set `STUDYPILOT_PLAYWRIGHT` if Playwright is installed outside the usual Node lookup paths. Run `python evaluation/week7_smoke.py --port 11497 --output topic7_reproduction --browser`. The browser test uses synthetic uploads and records learner actions, API statuses, rendered citations, refusal visibility and active-document replacement.

The selected V2 evidence comes from local Windows execution. The seven-chunk English corpus cannot validate multilingual parity, current policy accuracy, an independent test population or browser timing under the full EC07 protocol. [Step 0 audit](week7_step0_audit.md) · [Results report](week7_v2_report.md)
