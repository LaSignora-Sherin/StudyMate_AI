
import unittest
import tempfile
from pathlib import Path
import sys

sys.path.append(
    str(Path(__file__).resolve().parent.parent / "src")
)

from subject_manager import create_subject, list_subjects


class TestSubjectManager(unittest.TestCase):

    def setUp(self):
        self.temp_dir = tempfile.TemporaryDirectory()
        self.documents_dir = Path(self.temp_dir.name)

    def tearDown(self):
        self.temp_dir.cleanup()

    def test_create_subject(self):
        result = create_subject(
            "Computer Networks",
            self.documents_dir
        )
        self.assertTrue(result.exists())
        self.assertTrue(result.is_dir())

    def test_list_subjects(self):
        create_subject("Python", self.documents_dir)
        create_subject("Database", self.documents_dir)

        subjects = list_subjects(self.documents_dir)

        self.assertEqual(subjects, ["Database", "Python"])

    def test_duplicate_subject(self):
        create_subject("Python", self.documents_dir)

        with self.assertRaises(ValueError):
            create_subject("Python", self.documents_dir)

    def test_empty_subject(self):
        with self.assertRaises(ValueError):
            create_subject("", self.documents_dir)

    def test_invalid_subject_name(self):
        with self.assertRaises(ValueError):
            create_subject("../Python", self.documents_dir)


if __name__ == "__main__":
    unittest.main()
