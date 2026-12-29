"""Document extraction, passage retrieval, and source-based revision."""

import math
import re
import unicodedata
from collections import Counter
from dataclasses import dataclass
from io import BytesIO
from pathlib import Path

from pypdf import PdfReader
from pypdf.errors import PyPdfError


MAX_UPLOAD_BYTES = 4 * 1024 * 1024
MAX_PAGES = 50
MAX_TEXT = 70_000
MAX_PASSAGES = 180
PASSAGE_SIZE = 540
MIN_SCORE = 0.13
LANGUAGES = {"en", "zh", "ms"}

WORD_RUNS = re.compile(r"[\u3400-\u9fff]+|[^\W\d_]+|\d+(?:[.,]\d+)?", re.UNICODE)
SENTENCE_BREAK = re.compile(r"(?<=[.!?])\s+|(?<=[。！？])")
STOP_WORDS = set(
    "a an and are as at be by can for from how i in is it me of on or should the to was what "
    "when where which why will with you your apa atau bagaimana dalam dan dengan di ia ini "
    "itu ialah ke mana pada saya untuk yang".split()
)


class StudyError(ValueError):
    """An input or material error that can be shown to the student."""


@dataclass(frozen=True)
class Passage:
    id: str
    source: str
    location: str
    text: str


@dataclass(frozen=True)
class Quiz:
    passage: Passage
    question: str
    answer: str


def excerpts(text):
    """Split a source block without changing its words."""
    content = re.sub(r"\s+", " ", text).strip()
    group = ""
    for sentence in SENTENCE_BREAK.split(content):
        if not sentence:
            continue
        if len(group) + len(sentence) + 1 > PASSAGE_SIZE:
            if group:
                yield group
            group = ""
        while len(sentence) > PASSAGE_SIZE:
            cut = sentence.rfind(" ", 0, PASSAGE_SIZE)
            cut = cut if cut > PASSAGE_SIZE // 2 else PASSAGE_SIZE
            yield sentence[:cut].strip()
            sentence = sentence[cut:].lstrip()
        group = f"{group} {sentence}".strip()
    if group:
        yield group


def extract(filename, raw):
    if not raw or len(raw) > MAX_UPLOAD_BYTES:
        raise StudyError("empty_or_large")
    name = Path(filename.replace("\\", "/")).name
    suffix = Path(name).suffix.lower()
    if suffix == ".pdf":
        try:
            pdf = PdfReader(BytesIO(raw))
            if pdf.is_encrypted:
                raise StudyError("encrypted")
            if len(pdf.pages) > MAX_PAGES:
                raise StudyError("too_many_pages")
            blocks = [
                (str(number), page.extract_text() or "")
                for number, page in enumerate(pdf.pages, 1)
            ]
        except (PyPdfError, OSError, RecursionError, TypeError) as exc:
            raise StudyError("invalid_pdf") from exc
    elif suffix in {".txt", ".md"}:
        try:
            plain = raw.decode("utf-8-sig")
        except UnicodeDecodeError as exc:
            raise StudyError("utf8") from exc
        blocks = list(enumerate(re.split(r"\r?\n[ \t]*\r?\n", plain), 1))
    else:
        raise StudyError("unsupported")
    if sum(len(text) for _, text in blocks) > MAX_TEXT:
        raise StudyError("too_much_text")
    if any("\0" in text for _, text in blocks):
        raise StudyError("invalid_text")
    passages = [
        Passage(f"S{index:03}", name, f"{'page' if suffix == '.pdf' else 'section'} {loc}", text)
        for index, (loc, text) in enumerate(
            ((loc, excerpt) for loc, block in blocks for excerpt in excerpts(block)), 1
        )
        if any(char.isalpha() for char in text)
    ]
    if not passages:
        raise StudyError("no_text")
    if len(passages) > MAX_PASSAGES:
        raise StudyError("too_many_passages")
    return passages


def tokens(text):
    normalized = unicodedata.normalize("NFKC", text).casefold()
    for word in WORD_RUNS.findall(normalized):
        if "\u3400" <= word[0] <= "\u9fff":
            if len(word) == 1:
                yield word
            else:
                yield from (word[index:index + 2] for index in range(len(word) - 1))
        elif word not in STOP_WORDS and (len(word) > 1 or word.isdigit()):
            yield word


def rank(query, passages, limit=4):
    """Fit a small TF-IDF index on the active file and rank by cosine similarity."""
    query_counts = Counter(tokens(query))
    if not query_counts or not passages:
        return []
    docs = [Counter(tokens(passage.text)) for passage in passages]
    document_frequency = Counter(token for counts in docs for token in counts)
    if not query_counts.keys() & document_frequency.keys():
        return []
    idf = {
        term: 1 + math.log((1 + len(docs)) / (1 + document_frequency.get(term, 0)))
        for term in query_counts.keys() | document_frequency.keys()
    }

    def weights(counts):
        return {term: (1 + math.log(count)) * idf[term] for term, count in counts.items()}

    query_vector = weights(query_counts)
    query_norm = math.hypot(*query_vector.values())
    scores = []
    for passage, counts in zip(passages, docs, strict=True):
        vector = weights(counts)
        if not vector:
            continue
        dot = sum(value * vector.get(term, 0) for term, value in query_vector.items())
        score = dot / (query_norm * math.hypot(*vector.values()))
        if score >= MIN_SCORE:
            scores.append((passage, score))
    return sorted(scores, key=lambda pair: -pair[1])[:limit]


def study(topic, passages):
    if topic:
        return [passage for passage, _ in rank(topic, passages)]
    # The overview follows document order and shows one passage per location first.
    distinct = {passage.location: passage for passage in reversed(passages)}
    return sorted(distinct.values(), key=lambda passage: passage.id)[:4]


DEFINITION = re.compile(
    r"^(.{2,46}?)(?:\s+(?:is|are|means|refers to|mixes|uses|involves|ialah|adalah|bermaksud|"
    r"melibatkan|menggunakan)\s+|(?:是指|是|指的是))(?=\S)", re.IGNORECASE
)


def make_quiz(passages):
    cards = []
    used = set()
    for passage in passages:
        for sentence in SENTENCE_BREAK.split(passage.text):
            definition = DEFINITION.match(sentence)
            if definition:
                answer = definition.group(1).strip()
            else:
                candidates = re.findall(r"[\u3400-\u9fff]{2,4}|[A-Za-zÀ-ž]{5,}", sentence)
                candidates = [word for word in candidates if word.casefold() not in STOP_WORDS]
                answer = max(candidates, key=len, default="")
            min_length = 15 if definition else 25
            if not answer or not min_length <= len(sentence) <= 300 or normal_answer(answer) in used:
                continue
            question = sentence.replace(answer, "____", 1)
            if normal_answer(answer) in normal_answer(question):
                continue
            cards.append(Quiz(passage, question, answer))
            used.add(normal_answer(answer))
            break
    return cards


def normal_answer(value):
    folded = unicodedata.normalize("NFKC", value).casefold()
    return "".join(char for char in folded if char.isalnum())
