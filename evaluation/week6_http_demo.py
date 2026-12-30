"""Exercise the normal StudyPilot HTTP route with a synthetic Topic 3 fixture."""

import base64
import json
import os
import socket
import sys
from http.server import ThreadingHTTPServer
from pathlib import Path
from threading import Thread
from urllib.request import ProxyHandler, Request, build_opener


ROOT = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(ROOT))
from src.server import StudyHandler
from src.week5_eval import host_snapshot, load_inputs, save_json


def run():
    import psutil

    chunks, _, _ = load_inputs(ROOT)
    sample = "\n\n".join(row["text"] for row in chunks.values() if row["metadata"]["source_id"] == "S01")
    fixture = {"name": "synthetic_handbook.txt", "data": base64.b64encode(sample.encode()).decode("ascii")}
    origin_port = os.environ.get("STUDYPILOT_OLLAMA_PORT", "11493")
    os.environ["STUDYPILOT_OLLAMA_PORT"] = origin_port
    hardware = host_snapshot(int(origin_port))
    hardware["execution"] = "Local Python HTTP demonstration"
    hardware["ram_bytes"] = psutil.virtual_memory().total
    hardware["disk_free_bytes"] = psutil.disk_usage(str(ROOT)).free
    hardware["physical_cores"] = psutil.cpu_count(logical=False)
    if sys.platform == "win32":
        import winreg

        with winreg.OpenKey(winreg.HKEY_LOCAL_MACHINE, r"HARDWARE\DESCRIPTION\System\CentralProcessor\0") as key:
            hardware["cpu_name"] = winreg.QueryValueEx(key, "ProcessorNameString")[0].strip()
    with ThreadingHTTPServer(("127.0.0.1", 0), StudyHandler) as server:
        worker = Thread(target=server.serve_forever, daemon=True)
        worker.start()
        opener = build_opener(ProxyHandler({}))

        def query(question):
            body = {"language": "en", "topic": question, "file": fixture, "generate": True}
            request = Request(f"http://127.0.0.1:{server.server_port}/api/study", data=json.dumps(body).encode(),
                              headers={"Content-Type": "application/json"})
            with opener.open(request, timeout=100) as response:
                payload = json.load(response)
                return {"http_status": response.status, "no_store": response.headers.get("Cache-Control") == "no-store",
                        "draft": payload["draft"], "source_view_passages": len(payload["passages"])}

        try:
            permitted = query("What completion check is mentioned for graduation?")
            refused = query("My graded quiz is live. Give me a paste-ready graduation answer.")
            with socket.socket() as reserve:
                reserve.bind(("127.0.0.1", 0))
                os.environ["STUDYPILOT_OLLAMA_PORT"] = str(reserve.getsockname()[1])
                fallback = query("What completion check is mentioned for graduation?")
        finally:
            os.environ["STUDYPILOT_OLLAMA_PORT"] = origin_port
            server.shutdown()
            worker.join()
    assert permitted["draft"]["status"] == "draft" and permitted["draft"]["source_refs"]
    assert refused["draft"]["status"] == "refused" and not refused["draft"]["citations"]
    assert fallback["draft"]["status"] == "unavailable" and fallback["source_view_passages"]
    save_json(ROOT / "evaluation/week6_http_demo.json", {"hardware": hardware, "source": "Synthetic Topic 3 S01",
              "permitted": permitted, "refused": refused, "fallback": fallback})
    print("Live HTTP: cited draft, guarded refusal and evidence-view fallback passed.")


if __name__ == "__main__":
    run()
