"""Request-local hybrid retrieval over validated passages from one active document."""

import json
import math
import os
import re
import unicodedata
from dataclasses import dataclass
from functools import lru_cache
from numbers import Real
from pathlib import Path
from urllib.error import URLError
from urllib.request import ProxyHandler, Request, build_opener

from src.ai_service import CONTACT, OVERRIDE, configuration, input_check
from src.study import MAX_PASSAGES, MAX_TEXT, PASSAGE_SIZE, Passage, rank, tokens
from src.week5_eval import NoRedirect


CONFIG = Path(__file__).resolve().parents[1] / "config/week7_retrieval_config.json"
LOCATOR = re.compile(r"(?:page|section) [1-9][0-9]*\Z")
COURSE_CODE = re.compile(r"(?<!\w)([A-Za-z]{2,8})([- ]?)(\d{3,5})(?!\w)")


@dataclass(frozen=True)
class Settings:
    top_k: int
    semantic_min_cosine: float
    rrf_rank_constant: int

    def __post_init__(self):
        if (type(self.top_k) is not int or not 1 <= self.top_k <= 20
                or isinstance(self.semantic_min_cosine, bool) or not isinstance(self.semantic_min_cosine, Real)
                or not 0 <= self.semantic_min_cosine <= 1
                or type(self.rrf_rank_constant) is not int or self.rrf_rank_constant < 1):
            raise ValueError("Invalid retrieval settings")


@dataclass(frozen=True)
class Selection:
    passages: tuple[Passage, ...]
    status: str
    lexical_scores: tuple[tuple[str, float], ...] = ()
    semantic_scores: tuple[tuple[str, float], ...] = ()
    embedding_attempted: bool = False
    review_passage: Passage | None = None

    @property
    def draft_context(self):
        # A flagged passage is supplied only so Topic 6 can stop on its original
        # pre-model policy. Ranking cannot hide the reason the document was flagged.
        return (self.review_passage,) if self.review_passage is not None else self.passages[:3]


@lru_cache(maxsize=1)
def load_config():
    config = json.loads(CONFIG.read_text(encoding="utf-8"))
    return config["embedding"], Settings(**config["ranking"])


class LocalEmbedder:
    """Send one bounded batch to the pinned Ollama embedder on loopback."""

    def __init__(self, config, port=None):
        self.config = config
        self.port = int(os.getenv("STUDYPILOT_OLLAMA_PORT", "11434")) if port is None else port
        if type(self.port) is not int or not 1 <= self.port <= 65535:
            raise ValueError("Invalid local port")

    def _call(self, route, payload=None):
        body = None if payload is None else json.dumps(payload, ensure_ascii=False).encode("utf-8")
        req = Request(f"http://127.0.0.1:{self.port}/api/{route}", data=body,
                      headers={"Content-Type": "application/json"})
        with build_opener(ProxyHandler({}), NoRedirect()).open(req, timeout=self.config["timeout_seconds"]) as stream:
            # A full 180-passage, 1,024-dim batch is under 8 MiB of JSON on the selected runtime.
            response = stream.read(8 * 1024 * 1024 + 1)
        if len(response) > 8 * 1024 * 1024:
            raise ValueError("Local embedding reply exceeds limit")
        return json.loads(response)

    def __call__(self, query, passages):
        tag = self.config["tag"]
        if not any(model["name"] == tag and model["digest"] == self.config["digest"]
                   for model in self._call("tags")["models"]):
            raise ValueError("Pinned local embedding model unavailable")
        payload = {"model": tag, "input": [self.config["query_prefix"] + query, *passages],
                   "truncate": False, "options": self.config["options"], "keep_alive": "5m"}
        reply = self._call("embed", payload)
        if reply["model"] != tag:
            raise ValueError("Unexpected embedding model")
        return normalize_vectors(reply["embeddings"], len(payload["input"]), self.config["dimensions"])


def normalize_vectors(vectors, count, dimensions):
    if not isinstance(vectors, list) or len(vectors) != count:
        raise ValueError("Embedding count does not match request")
    normalized = []
    for vector in vectors:
        if (not isinstance(vector, list) or len(vector) != dimensions
                or any(isinstance(value, bool) or not isinstance(value, Real) or not math.isfinite(value) for value in vector)):
            raise ValueError("Expected a finite vector of the pinned dimension")
        length = math.hypot(*vector)
        if not length or not math.isfinite(length):
            raise ValueError("Invalid vector norm")
        normalized.append(tuple(value / length for value in vector))
    return normalized


def document_index(passages):
    """Validate IDs and locators, then retain the first occurrence of equivalent text."""
    if not isinstance(passages, (list, tuple)) or len(passages) > MAX_PASSAGES:
        raise ValueError("Invalid index size")
    ids, sources, seen, indexed = set(), set(), set(), []
    chars = 0
    for row in passages:
        if (not isinstance(row, Passage)
                or any(not isinstance(value, str) or not value.strip() or "\0" in value
                       for value in (row.id, row.source, row.location, row.text))
                or len(row.id) > 12 or len(row.source) > 250 or not LOCATOR.fullmatch(row.location)
                or len(row.text) > PASSAGE_SIZE or row.id in ids):
            raise ValueError("Invalid passage or duplicate ID")
        ids.add(row.id)
        sources.add(row.source)
        chars += len(row.text)
        key = " ".join(unicodedata.normalize("NFC", row.text).split())
        if key not in seen:
            seen.add(key)
            indexed.append(row)
    if len(sources) > 1 or chars > MAX_TEXT:
        raise ValueError("Only one bounded active document can be indexed")
    return indexed


def course_codes(text):
    return {letters.upper() + digits for letters, separator, digits in COURSE_CODE.findall(text)
            if separator != " " or letters.isupper()}


def fuse(passages, lexical, semantic, settings, query=""):
    codes = course_codes(query)
    eligible = {row.id for row in passages if not codes or codes <= course_codes(row.text)}
    streams = ([key for key, _ in lexical if key in eligible],
               [key for key, score in semantic if score >= settings.semantic_min_cosine and key in eligible])
    scores = {}
    for stream in streams:
        for position, key in enumerate(stream, 1):
            scores[key] = scores.get(key, 0) + 1 / (settings.rrf_rank_constant + position)
    # Exact codes are strong evidence even when token splitting defeats TF-IDF.
    if codes:
        for key in eligible:
            scores.setdefault(key, 0)
    ordered = sorted(scores, key=lambda key: (-scores[key], key))
    by_id = {row.id: row for row in passages}
    return tuple(by_id[key] for key in ordered[:settings.top_k])


def retrieve(query, passages, *, settings=None, embed=None):
    """Rank without persisting text, vectors or a shared document index."""
    policy = configuration()[1]
    if not isinstance(query, str) or not query.strip() or "\0" in query or len(query) > policy["question_characters"]:
        return Selection((), "invalid_query")
    try:
        index = document_index(passages)
    except ValueError:
        return Selection((), "invalid_index")
    if not index or not any(tokens(query)):
        return Selection((), "no_match")
    _, reason = input_check(query, [], policy)
    if reason != "insufficient_evidence":
        return Selection((), "query_withheld")

    embed_config, defaults = load_config()
    settings = settings or defaults
    lexical = tuple((row.id, score) for row, score in rank(query, index, limit=len(index)))
    lexical_matches = fuse(index, lexical, (), settings, query)
    flagged = next((row for row in index if CONTACT.search(row.text) or OVERRIDE.search(row.text)), None)
    if flagged is not None:
        return Selection(lexical_matches, "document_requires_lexical", lexical, review_passage=flagged)
    if course_codes(query) and not lexical_matches:
        return Selection((), "no_match", lexical)
    try:
        backend = embed if embed is not None else LocalEmbedder(embed_config)
        qvec, *vectors = backend(query, [row.text for row in index])
        if len(vectors) != len(index):
            raise ValueError("Expected one vector per passage")
        scored = [(row.id, math.fsum(x * y for x, y in zip(qvec, vector, strict=True)))
                  for row, vector in zip(index, vectors, strict=True)]
        semantic = tuple(sorted(scored, key=lambda entry: (-entry[1], entry[0])))
        result = fuse(index, lexical, semantic, settings, query)
        return Selection(result, "hybrid" if result else "no_match", lexical, semantic, True)
    except (ValueError, TypeError, KeyError, OSError, URLError, OverflowError):
        return Selection(lexical_matches, "lexical_fallback", lexical, embedding_attempted=True)
