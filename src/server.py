"""Local entry point for the StudyPilot web application."""

import argparse
import base64
import binascii
import json
import os
from dataclasses import asdict
from http.server import BaseHTTPRequestHandler, ThreadingHTTPServer
from pathlib import Path
from urllib.error import URLError
from urllib.request import ProxyHandler, Request, build_opener

from src.ai_service import study_draft
from src.study import LANGUAGES, MAX_UPLOAD_BYTES, StudyError, extract, make_quiz, study
from src.week7_retrieval import retrieve


ROOT = Path(__file__).resolve().parent.parent
WEB = ROOT / "src" / "web"
MODEL = "llama3.2:1b"
MAX_REQUEST = 4 * ((MAX_UPLOAD_BYTES + 2) // 3) + 2_048
STATIC = {
    "/": ("index.html", "text/html"),
    "/app.css": ("app.css", "text/css"),
    "/app.js": ("app.js", "text/javascript"),
}


def explain(topic, passages):
    """Retain the original draft adapter for existing programmatic callers."""
    if not topic or not passages:
        return {"status": "no_evidence"}
    evidence = [{"citation_id": passage.id, "excerpt": passage.text} for passage in passages[:3]]
    allowed = [item["citation_id"] for item in evidence]
    properties = {
        "explanation": {"type": "string"},
        "citations": {"type": "array", "items": {"type": "string", "enum": allowed}},
    }
    system = (ROOT / "prompts" / "grounded_explanation.txt").read_text(encoding="utf-8")
    payload = {
        "model": MODEL,
        "stream": False,
        "format": {"type": "object", "properties": properties, "required": list(properties),
                   "additionalProperties": False},
        "messages": [
            {"role": "system", "content": system},
            {"role": "user", "content": json.dumps({"question": topic, "sources": evidence},
                                                   ensure_ascii=False)},
        ],
        "options": {"temperature": 0, "seed": 42, "num_predict": 270},
    }
    try:
        port = int(os.getenv("STUDYPILOT_OLLAMA_PORT", "11434"))
        if not 1 <= port <= 65535:
            return {"status": "unavailable"}
    except ValueError:
        return {"status": "unavailable"}
    request = Request(
        f"http://127.0.0.1:{port}/api/chat", data=json.dumps(payload).encode("utf-8"),
        headers={"Content-Type": "application/json"},
    )
    try:
        with build_opener(ProxyHandler({})).open(request, timeout=40) as response:
            result = json.load(response)
        drafted = json.loads(result["message"]["content"])
        explanation = drafted["explanation"].strip()
        citations = drafted["citations"]
        if (explanation and len(explanation) <= 1200 and isinstance(citations, list)
                and citations and all(isinstance(item, str) and item in allowed for item in citations)):
            return {"status": "draft", "text": explanation, "citations": list(dict.fromkeys(citations)),
                    "model": MODEL}
    except (URLError, OSError):
        return {"status": "unavailable"}
    except (ValueError, TypeError, KeyError, AttributeError):
        pass
    return {"status": "invalid_draft"}


def study_payload(body):
    if not isinstance(body, dict):
        raise StudyError("bad_request")
    language = body.get("language")
    topic = body.get("topic", "")
    generate = body.get("generate", False)
    if (not isinstance(language, str) or language not in LANGUAGES
            or not isinstance(topic, str) or len(topic) > 240 or not isinstance(generate, bool)):
        raise StudyError("bad_request")
    topic = topic.strip()
    document = body.get("file")
    if document is None:
        sample = ROOT / "data" / f"sample_notes.{language}.txt"
        name, raw = sample.name, sample.read_bytes()
    else:
        if (not isinstance(document, dict) or not isinstance(document.get("name"), str)
                or not 1 <= len(document["name"]) <= 200
                or not isinstance(document.get("data"), str)):
            raise StudyError("bad_request")
        name = document["name"]
        try:
            raw = base64.b64decode(document["data"], validate=True)
        except (ValueError, binascii.Error) as exc:
            raise StudyError("bad_request") from exc
    passages = extract(name, raw)
    enhanced = retrieve(topic, passages) if topic and os.getenv("STUDYPILOT_RETRIEVAL", "v2") == "v2" else None
    selected = enhanced.passages if enhanced is not None else study(topic, passages)
    result = {
        "filename": passages[0].source,
        "total": len(passages),
        "passages": [asdict(passage) for passage in selected],
        "quiz": [asdict(card) for card in make_quiz(selected)],
    }
    if enhanced is not None:
        result["retrieval"] = {"version": "2.0.0", "status": enhanced.status}
    if generate:
        context = enhanced.draft_context if enhanced is not None else selected
        result["draft"] = study_draft(topic, context) if language == "en" else {"status": "english_only"}
    return result


class StudyHandler(BaseHTTPRequestHandler):
    def log_message(self, format, *args):
        # Study notes and queries are kept out of access logs.
        return

    def send_body(self, status, content_type, body):
        self.send_response(status)
        self.send_header("Content-Type", f"{content_type}; charset=utf-8")
        self.send_header("Content-Length", str(len(body)))
        self.send_header("Cache-Control", "no-store")
        self.send_header("X-Content-Type-Options", "nosniff")
        self.send_header(
            "Content-Security-Policy",
            "default-src 'self'; base-uri 'none'; form-action 'self'; frame-ancestors 'none'",
        )
        self.end_headers()
        self.wfile.write(body)

    def send_json(self, status, response):
        self.send_body(status, "application/json", json.dumps(response, ensure_ascii=False).encode("utf-8"))

    def do_GET(self):
        resource = STATIC.get(self.path)
        if resource is None:
            self.send_json(404, {"error": "not_found"})
            return
        filename, content_type = resource
        self.send_body(200, content_type, (WEB / filename).read_bytes())

    def do_POST(self):
        if self.path != "/api/study":
            self.send_json(404, {"error": "not_found"})
            return
        if self.headers.get_content_type() != "application/json":
            self.send_json(415, {"error": "bad_request"})
            return
        try:
            length = int(self.headers.get("Content-Length", "0"))
            if not 0 < length <= MAX_REQUEST:
                self.send_json(413, {"error": "empty_or_large"})
                return
            request = json.loads(self.rfile.read(length))
            result = study_payload(request)
        except StudyError as exc:
            self.send_json(422, {"error": str(exc)})
            return
        except (ValueError, RecursionError):
            self.send_json(400, {"error": "bad_request"})
            return
        self.send_json(200, result)


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--port", type=int, default=8765)
    args = parser.parse_args()
    with ThreadingHTTPServer(("127.0.0.1", args.port), StudyHandler) as server:
        print(f"StudyPilot AI is running at http://127.0.0.1:{server.server_port}", flush=True)
        try:
            server.serve_forever()
        except KeyboardInterrupt:
            pass


if __name__ == "__main__":
    main()
