
import unittest
import numpy as np
from pathlib import Path
import sys

sys.path.append(
    str(Path(__file__).resolve().parent.parent / "src")
)

from search_faiss import search_faiss
from build_faiss import build_faiss_index


class TestFAISSSearch(unittest.TestCase):

    def test_search_faiss(self):

        all_chunks = [
            {
                "source": "python_guide.pdf",
                "text": "Python installation instructions."
            },
            {
                "source": "database_guide.pdf",
                "text": "Database connection troubleshooting."
            }
        ]

        embeddings = np.array([
            [1.0, 0.0, 0.0],
            [0.0, 1.0, 0.0]
        ], dtype="float32")

        index = build_faiss_index(embeddings)

        class FakeModel:

            def encode(self, questions):
                return np.array([
                    [1.0, 0.0, 0.0]
                ], dtype="float32")

        results = search_faiss(
            "How to install Python?",
            FakeModel(),
            index,
            all_chunks,
            top_k=1
        )

        self.assertEqual(len(results), 1)

        self.assertEqual(
            results[0]["source"],
            "python_guide.pdf"
        )

        self.assertEqual(
            results[0]["text"],
            "Python installation instructions."
        )

    def test_search_faiss_with_page_metadata(self):

        all_chunks = [
            {
                "source": "python_guide.pdf",
                "page": 5,
                "text": "Python installation instructions."
            },
            {
                "source": "database_guide.pdf",
                "page": 12,
                "text": "Database connection troubleshooting."
            }
        ]

        embeddings = np.array([
            [1.0, 0.0, 0.0],
            [0.0, 1.0, 0.0]
        ], dtype="float32")

        index = build_faiss_index(embeddings)

        class FakeModel:

            def encode(self, questions):
                return np.array([
                    [1.0, 0.0, 0.0]
                ], dtype="float32")

        results = search_faiss(
            "How to install Python?",
            FakeModel(),
            index,
            all_chunks,
            top_k=1
        )

        self.assertEqual(len(results), 1)

        self.assertEqual(
            results[0]["source"],
            "python_guide.pdf"
        )

        self.assertEqual(
            results[0]["page"],
            5
        )

        self.assertEqual(
            results[0]["text"],
            "Python installation instructions."
        )

    def test_search_returns_multiple_results(self):

        all_chunks = [
            {
                "source": "python_guide.pdf",
                "text": "Python installation instructions."
            },
            {
                "source": "database_guide.pdf",
                "text": "Database connection troubleshooting."
            }
        ]

        embeddings = np.array([
            [1.0, 0.0, 0.0],
            [0.0, 1.0, 0.0]
        ], dtype="float32")

        index = build_faiss_index(embeddings)

        class FakeModel:

            def encode(self, questions):
                return np.array([
                    [1.0, 0.0, 0.0]
                ], dtype="float32")

        results = search_faiss(
            "How to install Python?",
            FakeModel(),
            index,
            all_chunks,
            top_k=2
        )

        self.assertEqual(len(results), 2)

        self.assertEqual(
            results[0]["source"],
            "python_guide.pdf"
        )

        self.assertEqual(
            results[1]["source"],
            "database_guide.pdf"
        )


if __name__ == "__main__":
    unittest.main()
