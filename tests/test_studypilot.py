import base64
import json
import unittest
from io import BytesIO
from threading import Thread
from unittest.mock import patch
from urllib.error import HTTPError, URLError
from urllib.request import Request, urlopen

from pypdf import PdfWriter
from pypdf.generic import DecodedStreamObject, DictionaryObject, NameObject

from src.server import ROOT, StudyHandler, ThreadingHTTPServer, explain, study_payload
from src.study import StudyError, extract, make_quiz, normal_answer, rank, study


def pdf_bytes(content=None, password=None):
    writer = PdfWriter()
    page = writer.add_blank_page(width=595, height=842)
    if content:
        regular = DictionaryObject({
            NameObject("/Type"): NameObject("/Font"),
            NameObject("/Subtype"): NameObject("/Type1"),
            NameObject("/BaseFont"): NameObject("/Helvetica"),
        })
        page[NameObject("/Resources")] = DictionaryObject({
            NameObject("/Font"): DictionaryObject({NameObject("/F1"): regular}),
        })
        stream = DecodedStreamObject()
        stream.set_data(b"BT /F1 12 Tf 50 720 Td (" + content + b") Tj ET")
        page[NameObject("/Contents")] = stream
    if password:
        writer.encrypt(password)
    buffer = BytesIO()
    writer.write(buffer)
    return buffer.getvalue()


class MaterialTests(unittest.TestCase):
    def test_utf8_markdown_preserves_chinese_and_locations(self):
        passages = extract("notes.md", "间隔学习是分散学习时间。\r\n\r\n另一个主题。".encode("utf-8"))
        self.assertEqual([(p.location, p.text) for p in passages],
                         [("section 1", "间隔学习是分散学习时间。"), ("section 2", "另一个主题。")])

    def test_pdf_extracts_text_and_page_number(self):
        passages = extract("lecture.pdf", pdf_bytes(b"Spacing means review over several sessions."))
        self.assertEqual((passages[0].location, passages[0].text),
                         ("page 1", "Spacing means review over several sessions."))

    def test_rejects_encrypted_and_image_only_pdfs(self):
        with self.assertRaisesRegex(StudyError, "^encrypted$"):
            extract("lecture.pdf", pdf_bytes(password="test"))
        with self.assertRaisesRegex(StudyError, "^no_text$"):
            extract("scan.pdf", pdf_bytes())

    def test_rejects_bad_file_formats(self):
        for filename, payload, error in [
            ("wrong.docx", b"Example", "unsupported"),
            ("notes.txt", b"\xff\xfe", "utf8"),
            ("notes.txt", b"", "empty_or_large"),
            ("notes.txt", b"ab\0cd", "invalid_text"),
        ]:
            with self.subTest(filename=filename, error=error), self.assertRaisesRegex(StudyError, error):
                extract(filename, payload)

    def test_ranking_across_languages(self):
        queries = [("en", "elaborative rehearsal", "S002"),
                   ("zh", "间隔学习", "S003"), ("ms", "latihan berselang-seli", "S001")]
        for lang, query, expected in queries:
            with self.subTest(lang=lang):
                notes = ROOT / "data" / f"sample_notes.{lang}.txt"
                self.assertEqual(rank(query, extract(notes.name, notes.read_bytes()))[0][0].id, expected)

    def test_ranker_abstains_without_match(self):
        doc = extract("notes.txt", b"Spacing is a useful way to study.")
        self.assertEqual(rank("capital of Portugal", doc), [])
        self.assertEqual(rank("what is it?", doc), [])

    def test_overview_preserves_original_section_order(self):
        passages = extract("notes.txt", b"First section.\n\nSecond section.")
        self.assertEqual([p.location for p in study("", passages)], ["section 1", "section 2"])

    def test_quiz_can_be_answered_from_source(self):
        doc = extract("notes.txt", "精细复述是指把新信息和记忆中已有的知识联系起来。".encode("utf-8"))
        item, = make_quiz(doc)
        self.assertIn("____", item.question)
        self.assertEqual(item.answer, "精细复述")
        self.assertIn(item.answer, item.passage.text)
        self.assertEqual(normal_answer("Inter-Leaving"), "interleaving")


class ModelTests(unittest.TestCase):
    def setUp(self):
        self.sources = extract("notes.txt", b"Interleaving mixes related problem types.")

    def test_unmatched_query_skips_ollama(self):
        with patch("src.server.build_opener") as opener:
            result = explain("What is the capital of Portugal?", [])
        self.assertEqual(result["status"], "no_evidence")
        opener.assert_not_called()

    def test_unavailable_ollama_returns_fallback(self):
        with patch("src.server.build_opener") as opener:
            opener.return_value.open.side_effect = URLError("test service unavailable")
            result = explain("Explain interleaving", self.sources)
        self.assertEqual(result["status"], "unavailable")

    def test_citation_validation(self):
        for reference, expected in [("S001", "draft"), ("S999", "invalid_draft")]:
            with self.subTest(reference=reference), patch("src.server.build_opener") as opener:
                model_json = json.dumps({"explanation": "Interleaving mixes types.", "citations": [reference]})
                response = {"message": {"content": model_json}}
                opener.return_value.open.return_value.__enter__.return_value = BytesIO(json.dumps(response).encode())
                self.assertEqual(explain("Explain interleaving", self.sources)["status"], expected)

    def test_non_english_draft_retains_source_output(self):
        with patch("src.server.explain") as model:
            result = study_payload({"language": "ms", "topic": "pembelajaran berjarak", "generate": True})
        self.assertEqual(result["draft"], {"status": "english_only"})
        self.assertEqual(result["passages"][0]["id"], "S003")
        model.assert_not_called()


class HttpTests(unittest.TestCase):
    @classmethod
    def setUpClass(cls):
        cls.server = ThreadingHTTPServer(("127.0.0.1", 0), StudyHandler)
        cls.worker = Thread(target=cls.server.serve_forever, daemon=True)
        cls.worker.start()
        cls.origin = f"http://127.0.0.1:{cls.server.server_port}"

    @classmethod
    def tearDownClass(cls):
        cls.server.shutdown()
        cls.server.server_close()
        cls.worker.join()

    def test_home_serves_the_application(self):
        with urlopen(self.origin + "/", timeout=4) as response:
            self.assertEqual(response.status, 200)
            self.assertIn(b"StudyPilot AI", response.read())
            self.assertEqual(response.headers["Cache-Control"], "no-store")

    def test_upload_query_and_citation_through_http(self):
        note = b"Photosynthesis converts light energy into chemical energy."
        body = {
            "language": "en", "topic": "photosynthesis",
            "file": {"name": "lecture.pdf", "data": base64.b64encode(pdf_bytes(note)).decode()},
        }
        request = Request(self.origin + "/api/study", data=json.dumps(body).encode(),
                          headers={"Content-Type": "application/json"})
        with urlopen(request, timeout=4) as response:
            result = json.load(response)
        self.assertEqual(result["passages"][0]["location"], "page 1")
        self.assertEqual(result["passages"][0]["text"], note.decode())

    def test_invalid_request_returns_machine_readable_error(self):
        request = Request(self.origin + "/api/study", data=b'{"language":[]}',
                          headers={"Content-Type": "application/json"})
        with self.assertRaises(HTTPError) as context:
            urlopen(request, timeout=4)
        with context.exception as response:
            self.assertEqual(response.code, 422)
            self.assertEqual(json.load(response), {"error": "bad_request"})


if __name__ == "__main__":
    unittest.main()
