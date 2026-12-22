
import unittest
from pathlib import Path
import sys

sys.path.append(
    str(Path(__file__).resolve().parent.parent / "src")
)

from chunk_text import create_chunks, create_page_aware_chunks


class TestChunking(unittest.TestCase):

    def test_create_chunks(self):

        documents = {
            "sample.pdf": "Python is easy to learn. " * 50
        }

        chunks = create_chunks(documents)

        self.assertGreater(len(chunks), 0)
        self.assertEqual(chunks[0]["source"], "sample.pdf")
        self.assertEqual(len(chunks), 3)

    def test_create_page_aware_chunks(self):

        documents = {
            "sample.pdf": [
                {
                    "page": 1,
                    "text": "Python is easy to learn. " * 30
                },
                {
                    "page": 2,
                    "text": "Machine learning uses data. " * 30
                }
            ]
        }

        chunks = create_page_aware_chunks(documents)

        self.assertGreater(len(chunks), 0)
        self.assertEqual(chunks[0]["source"], "sample.pdf")
        self.assertEqual(chunks[0]["page"], 1)

        page_numbers = {
            chunk["page"] for chunk in chunks
        }

        self.assertEqual(page_numbers, {1, 2})

        for chunk in chunks:
            self.assertIn("text", chunk)

    def test_invalid_chunk_size(self):

        documents = {
            "sample.pdf": "Python is easy."
        }

        with self.assertRaises(ValueError):
            create_chunks(
                documents,
                chunk_size=0
            )

    def test_invalid_overlap(self):

        documents = {
            "sample.pdf": "Python is easy."
        }

        with self.assertRaises(ValueError):
            create_chunks(
                documents,
                chunk_size=100,
                overlap=100
            )


if __name__ == "__main__":
    unittest.main()
