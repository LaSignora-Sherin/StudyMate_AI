import unittest

from src.build_faiss import filter_chunks_by_subject


class TestSubjectFiltering(unittest.TestCase):

    def setUp(self):

        self.all_chunks = [
            {"text": "Python basics", "source": "Python/python.pdf"},
            {"text": "Python functions", "source": "Python/functions.pdf"},
            {"text": "DBMS basics", "source": "DBMS/dbms.pdf"},
            {"text": "DBMS queries", "source": "DBMS/queries.pdf"},
        ]

    def test_all_subjects(self):

        result = filter_chunks_by_subject(
            self.all_chunks, "All Subjects"
        )

        self.assertEqual(len(result), 4)

    def test_python_filter(self):

        result = filter_chunks_by_subject(
            self.all_chunks, "Python"
        )

        self.assertEqual(len(result), 2)

        for chunk in result:
            self.assertTrue(
                chunk["source"].startswith("Python/")
            )

    def test_dbms_filter(self):

        result = filter_chunks_by_subject(
            self.all_chunks, "DBMS"
        )

        self.assertEqual(len(result), 2)

        for chunk in result:
            self.assertTrue(
                chunk["source"].startswith("DBMS/")
            )


if __name__ == "__main__":
    unittest.main()