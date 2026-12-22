import unittest
from unittest.mock import patch
from pathlib import Path
import sys

sys.path.append(
    str(Path(__file__).resolve().parent.parent / "src")
)

from subject_search import search_selected_subject


class TestSubjectSearch(unittest.TestCase):

    def setUp(self):

        self.subject_indexes = {
            "Python": {
                "index": "python_index",
                "chunks": [{"text": "Python", "source": "Python/a.pdf"}]
            },
            "DBMS": {
                "index": "dbms_index",
                "chunks": [{"text": "DBMS", "source": "DBMS/a.pdf"}]
            },
            "All Subjects": {
                "index": "all_index",
                "chunks": [
                    {"text": "Python", "source": "Python/a.pdf"},
                    {"text": "DBMS", "source": "DBMS/a.pdf"}
                ]
            }
        }

    @patch("subject_search.search_faiss")
    def test_python_search(self, mock_search):

        mock_search.return_value = [{"text": "Python"}]

        results = search_selected_subject(
            "Python functions",
            None,
            self.subject_indexes,
            "Python"
        )

        self.assertEqual(results, [{"text": "Python"}])
        self.assertEqual(
            mock_search.call_args.kwargs["index"],
            "python_index"
        )

    @patch("subject_search.search_faiss")
    def test_all_subjects_search(self, mock_search):

        mock_search.return_value = []

        search_selected_subject(
            "Database and Python",
            None,
            self.subject_indexes,
            "All Subjects"
        )

        self.assertEqual(
            mock_search.call_args.kwargs["index"],
            "all_index"
        )

    def test_invalid_subject(self):

        with self.assertRaises(ValueError):
            search_selected_subject(
                "Test",
                None,
                self.subject_indexes,
                "Java"
            )


if __name__ == "__main__":
    unittest.main()
