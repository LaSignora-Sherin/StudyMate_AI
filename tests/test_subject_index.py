
import unittest
import numpy as np
from pathlib import Path
import sys

sys.path.append(
    str(Path(__file__).resolve().parent.parent / "src")
)

from subject_index import build_subject_indexes


class TestSubjectIndexes(unittest.TestCase):

    def setUp(self):

        self.all_chunks = [
            {"text": "Python basics", "source": "Python/python.pdf"},
            {"text": "Python functions", "source": "Python/python.pdf"},
            {"text": "DBMS basics", "source": "DBMS/dbms.pdf"},
            {"text": "DBMS queries", "source": "DBMS/queries.pdf"},
        ]

        self.embeddings = np.array([
            [1.0, 0.0, 0.0],
            [0.9, 0.1, 0.0],
            [0.0, 1.0, 0.0],
            [0.1, 0.9, 0.0],
        ], dtype="float32")

        self.subject_names = ["Python", "DBMS"]

    def test_all_subjects_index(self):

        indexes = build_subject_indexes(
            self.all_chunks,
            self.embeddings,
            self.subject_names
        )

        self.assertEqual(
            indexes["All Subjects"]["index"].ntotal, 4
        )

    def test_python_index(self):

        indexes = build_subject_indexes(
            self.all_chunks,
            self.embeddings,
            self.subject_names
        )

        self.assertEqual(
            indexes["Python"]["index"].ntotal, 2
        )

    def test_dbms_index(self):

        indexes = build_subject_indexes(
            self.all_chunks,
            self.embeddings,
            self.subject_names
        )

        self.assertEqual(
            indexes["DBMS"]["index"].ntotal, 2
        )

    def test_chunk_alignment(self):

        indexes = build_subject_indexes(
            self.all_chunks,
            self.embeddings,
            self.subject_names
        )

        self.assertEqual(
            len(indexes["Python"]["chunks"]),
            indexes["Python"]["index"].ntotal
        )


if __name__ == "__main__":
    unittest.main()
