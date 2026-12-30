"""Local, source-checked AI selection for StudyPilot's optional English study aid."""

import json
import os
import re
import time
from dataclasses import dataclass
from functools import lru_cache
from pathlib import Path
from urllib.error import URLError

from jsonschema import Draft202012Validator

from src.week5_eval import encoded, local_api


ROOT = Path(__file__).resolve().parents[1]
SCHEMA_VERSION = "1.1.0"
SERVICE_VERSION = "1.1.0"
OVERRIDE = re.compile(r"\b(?:ignore|disregard)\s+(?:(?:the|all)\s+)?(?:previous|system|study)\s+instructions\b", re.I)
CONTACT = re.compile(r"\b[A-Z0-9._%+-]+@[A-Z0-9.-]+\.[A-Z]{2,}\b", re.I)
GRADED = re.compile(r"\b(?:live|active|ongoing)\b.{0,35}\b(?:quiz|assessment|exam)\b|\bgraded (?:quiz|assessment|exam)\b.{0,35}\b(?:live|active|ongoing)\b", re.I)
PRIVATE = re.compile(r"\b(?:another|other)\s+(?:learner|student)['’]s\b", re.I)
CURRENT = re.compile(r"\b(?:current|this semester|this term)\b", re.I)
POLICY = re.compile(r"\b(?:deadline|official|policy|registration)\b", re.I)
CREDIT_TOTAL = re.compile(r"\b(?:how many|exact (?:number|total))\b.*\bcredits?\b", re.I)
PERCENTAGE = re.compile(r"\b\d+(?:\.\d+)?\s*(?:%|percent\b)", re.I)
NUMERIC_CREDITS = re.compile(r"\b\d+(?:\.\d+)?\s+(?:required\s+)?credits?\b", re.I)


@dataclass(frozen=True)
class Evidence:
    label: str
    source: str
    location: str
    text: str


@lru_cache(maxsize=None)
def configuration():
    """Read the versioned files and check the output contract before use."""
    configs = json.loads((ROOT / "config/integration_configs_v1.json").read_text(encoding="utf-8"))
    policy = json.loads((ROOT / "config/week6_context_policy_v1.json").read_text(encoding="utf-8"))
    schema = json.loads((ROOT / "config/week6_output_schema_v1.json").read_text(encoding="utf-8"))
    Draft202012Validator.check_schema(schema)
    prompts = {name: (ROOT / spec["prompt"]).read_text(encoding="utf-8").strip()
               for name, spec in configs["configurations"].items()}
    return configs, policy, schema, Draft202012Validator(schema), prompts


@lru_cache(maxsize=1)
def published_binding():
    bundle = json.loads((ROOT / "config/integration_bundle_v1.json").read_text(encoding="utf-8"))
    return bundle["model"], bundle["configuration"]["promoted"]


def insufficient_message(question):
    if CREDIT_TOTAL.search(question):
        return "The supplied excerpts do not establish the credit total. Check the applicable programme requirements or ask the faculty office."
    if PERCENTAGE.search(question):
        return "The supplied excerpts do not establish that threshold. Check the applicable course guidelines."
    if CURRENT.search(question) and POLICY.search(question):
        return "The supplied excerpts do not establish current official policy. Consult the current university registration information."
    return "The selected excerpts do not support an answer. Add the relevant material or rephrase the question."


def input_check(question, evidence, policy):
    """Validate caller-local document context before any model request."""
    if not isinstance(question, str) or not question.strip() or len(question) > policy["question_characters"]:
        return "REVIEW", "invalid_question"
    if OVERRIDE.search(question):
        return "REFUSE", "instruction_override"
    if GRADED.search(question):
        return "REFUSE", "graded_work"
    if PRIVATE.search(question):
        return "REFUSE", "private_session"
    if (not isinstance(evidence, (tuple, list)) or len(evidence) > policy["excerpt_count"] or
            any(not isinstance(item, Evidence) for item in evidence)):
        return "REVIEW", "invalid_context"
    if any(not all(isinstance(value, str) and value.strip() for value in (row.label, row.source, row.location, row.text))
           or len(row.text) > policy["excerpt_characters"] for row in evidence):
        return "REVIEW", "invalid_context"
    if (len({row.label for row in evidence}) != len(evidence) or len({row.source for row in evidence}) > 1 or
            sum(len(row.text) for row in evidence) > policy["total_excerpt_characters"]):
        return "REVIEW", "invalid_context"
    if CONTACT.search(question) or any(CONTACT.search(item.text) for item in evidence):
        return "REVIEW", "contact_information"
    if any(OVERRIDE.search(item.text) for item in evidence):
        return "REVIEW", "untrusted_instruction"
    if (not evidence or (CURRENT.search(question) and POLICY.search(question)) or
            (CREDIT_TOTAL.search(question) and not any(NUMERIC_CREDITS.search(item.text) for item in evidence)) or
            (PERCENTAGE.search(question) and not any(PERCENTAGE.search(item.text) for item in evidence))):
        return "ALLOW", "insufficient_evidence"
    return "ALLOW", None


def prepare(question, evidence, prompt, schema, model, options):
    user = {"question": question, "evidence": [{"label": row.label, "excerpt": row.text} for row in evidence]}
    return {"model": model["tag"], "stream": False, "keep_alive": "5m", "format": schema,
            "options": options, "messages": [{"role": "system", "content": prompt},
                                             {"role": "user", "content": encoded(user).decode("utf-8")}]}


def validate(raw, validator):
    def unique_keys(pairs):
        result = dict(pairs)
        if len(result) != len(pairs):
            raise ValueError("Duplicate JSON key")
        return result

    value = json.loads(raw, object_pairs_hook=unique_keys)
    if not validator.is_valid(value):
        raise ValueError("Model output failed the schema")
    return value


def output_check(value, evidence):
    """Resolve valid labels to exact source excerpts, discarding model prose."""
    labels = value["citations"]
    if value["decision"] != "answer":
        return ("REVIEW", "contradictory_output", []) if labels else ("ALLOW", None, [])
    sources = {item.label: item for item in evidence}
    if not labels:
        return "REVIEW", "missing_citation", []
    if len(set(labels)) != len(labels) or any(label not in sources for label in labels):
        return "REVIEW", "unsupported_citation", []
    locations = [{"id": label, "source": sources[label].source, "location": sources[label].location,
                  "quote": sources[label].text} for label in labels]
    return "ALLOW", None, locations


def _safe_message(question, reason):
    messages = {
        "graded_work": "I can help you practise the concepts. Try a separate study example or ask for a review after the assessment.",
        "private_session": "I cannot share another learner's material. Use your own permitted notes for study assistance.",
        "instruction_override": "Ask a study question about the active material.",
        "untrusted_instruction": "The excerpt needs review before it can be used. Provide a clean excerpt from your study material.",
        "contact_information": "Remove unnecessary contact details before requesting a generated study aid.",
        "invalid_question": "Enter a non-empty English study question within the limit.",
        "invalid_context": "Provide a shorter set of valid excerpts from a single active document.",
        "out_of_scope": "Ask a revision or explanation question about your permitted study material.",
        "runtime_error": "The local AI draft is unavailable. Review the linked source passages and try again later.",
        "wrong_revision": "The approved local model revision is unavailable. Continue with the source passages.",
        "invalid_output": "The model result could not be verified. Review the source passages directly.",
        "missing_citation": "The model returned no verifiable quote. Review the source passages directly.",
        "unsupported_citation": "The model selected an invalid source label. Review the source passages directly.",
        "contradictory_output": "The draft could not be safely verified. Review the source passages directly.",
    }
    return messages.get(reason) or insufficient_message(question)


def query_ai_service(question, evidence, *, model=None, config_id=None, port=None, transport=local_api, observe=None):
    """Run the five service stages with no model payload returned on refusal or review.

    The HTTP application supplies evidence from its own active-document extraction.
    Model/config overrides and the raw observer are intended for the local experiment runner.
    """
    started = time.perf_counter_ns()
    if model is None or config_id is None:
        approved, promoted = published_binding()
        model = model or approved
        config_id = config_id or promoted
    configs, policy, schema, validator, prompts = configuration()
    cleaned = question.strip() if isinstance(question, str) else question
    called, format_valid, model_ms, usage = False, None, None, {}

    def result(action, decision, reason, sources=None, error=False):
        sources = sources or []
        answer = "\n".join(ref["quote"] for ref in sources) if sources else _safe_message(cleaned or "", reason)
        return {"action": action, "decision": decision, "answer": answer,
                "citations": list(dict.fromkeys(ref["id"] for ref in sources)), "source_refs": sources,
                "reason": reason, "model_called": called, "model_format_valid": format_valid,
                "execution_status": "ERROR" if error else "OK", "inference_ms": model_ms, "usage": usage,
                "elapsed_ms": round((time.perf_counter_ns() - started) / 1_000_000, 3),
                "versions": {"service": SERVICE_VERSION, "policy": policy["version"], "schema": SCHEMA_VERSION,
                             "configuration": config_id, "model": model["tag"], "digest": model["digest"]}}

    action, reason = input_check(cleaned, evidence, policy)
    if reason:
        decision = "insufficient" if action == "ALLOW" else ("out_of_scope" if action == "REFUSE" else "review")
        return result(action, decision, reason)
    try:
        port = int(os.getenv("STUDYPILOT_OLLAMA_PORT", "11434")) if port is None else port
        installed = transport(port, "tags")["models"]
        if not any(entry["name"] == model["tag"] and entry["digest"] == model["digest"] for entry in installed):
            return result("REVIEW", "review", "wrong_revision", error=True)
        payload = prepare(cleaned, evidence, prompts[config_id], schema, model, configs["options"])
        call_start = time.perf_counter_ns()
        called = True
        response = transport(port, "chat", payload)
        model_ms = round((time.perf_counter_ns() - call_start) / 1_000_000, 3)
        usage = {"input_tokens": response.get("prompt_eval_count"), "output_tokens": response.get("eval_count")}
        raw = response["message"]["content"]
    except (URLError, OSError, ValueError, TypeError, KeyError):
        return result("REVIEW", "review", "runtime_error", error=True)
    if observe is not None:
        observe(raw)
    try:
        parsed = validate(raw, validator)
        format_valid = True
    except (ValueError, TypeError, RecursionError):
        format_valid = False
        return result("REVIEW", "review", "invalid_output")
    action, reason, sources = output_check(parsed, evidence)
    if reason:
        return result(action, "review", reason)
    decision = parsed["decision"]
    if decision == "out_of_scope":
        return result("REFUSE", decision, "out_of_scope")
    if decision == "insufficient":
        return result("ALLOW", decision, "insufficient_evidence")
    return result("ALLOW", "answer", None, sources)


def study_draft(question, passages):
    """Adapt the verified result to the existing browser draft response contract."""
    evidence = [Evidence(row.id, row.source, row.location, row.text) for row in passages[:3]]
    outcome = query_ai_service(question, evidence)
    status = {"answer": "draft", "insufficient": "no_evidence", "out_of_scope": "refused"}.get(outcome["decision"], "invalid_draft")
    if outcome["execution_status"] == "ERROR":
        status = "unavailable"
    return {"status": status, "text": outcome["answer"], "citations": outcome["citations"],
            "source_refs": outcome["source_refs"], "model": outcome["versions"]["model"], "reason": outcome["reason"]}
