
import unittest
from pathlib import Path
import sys

sys.path.append(
    str(Path(__file__).resolve().parent.parent / "src")
)

from extract_text import (
    extract_documents,
    extract_documents_with_pages
)


class TestPDFExtraction(unittest.TestCase):

    def setUp(self):

        self.documents_dir = (
            Path(__file__).resolve().parent.parent
            / "documents"
        )

    def test_extract_documents(self):

        documents = extract_documents(self.documents_dir)

        self.assertIsInstance(documents, dict)
        self.assertGreater(len(documents), 0)

        self.assertTrue(
            any(text.strip() for text in documents.values())
        )

    def test_extract_documents_with_pages(self):

        documents = extract_documents_with_pages(
            self.documents_dir
        )

        self.assertGreater(len(documents), 0)

        readable_documents = [
            pages
            for pages in documents.values()
            if pages
        ]

        self.assertGreater(len(readable_documents), 0)

        first_page = readable_documents[0][0]

        self.assertIn("page", first_page)
        self.assertIn("text", first_page)

        self.assertEqual(first_page["page"], 1)
        self.assertTrue(first_page["text"].strip())


if __name__ == "__main__":
    unittest.main()
