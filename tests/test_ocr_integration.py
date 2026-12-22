
import unittest
from unittest.mock import patch, MagicMock
from pathlib import Path
import sys

sys.path.append(
    str(Path(__file__).resolve().parent.parent / "src")
)

from extract_text import extract_documents_with_pages


class TestOCRIntegration(unittest.TestCase):

    @patch("extract_text.extract_text_with_ocr")
    @patch("extract_text.PdfReader")
    def test_ocr_fallback_for_empty_page(
        self,
        mock_reader,
        mock_ocr
    ):

        mock_page1 = MagicMock()
        mock_page2 = MagicMock()
        mock_page3 = MagicMock()

        mock_page1.extract_text.return_value = "Python basics"
        mock_page2.extract_text.return_value = ""
        mock_page3.extract_text.return_value = "Machine learning"

        mock_pdf = MagicMock()

        mock_pdf.is_encrypted = False

        mock_pdf.pages = [
            mock_page1,
            mock_page2,
            mock_page3
        ]

        mock_reader.return_value = mock_pdf

        mock_ocr.return_value = "OCR recognized content"

        with patch("extract_text.Path.exists", return_value=True):

            with patch("extract_text.Path.rglob") as mock_rglob:

                mock_rglob.return_value = [
                    Path("Python/sample.pdf")
                ]

                with patch(
                    "extract_text.Path.relative_to",
                    return_value=Path("Python/sample.pdf")
                ):

                    documents = extract_documents_with_pages(
                        "documents"
                    )

        pages = documents["Python/sample.pdf"]

        self.assertEqual(len(pages), 3)

        self.assertEqual(pages[0]["page"], 1)
        self.assertEqual(pages[1]["page"], 2)
        self.assertEqual(pages[2]["page"], 3)

        self.assertEqual(
            pages[1]["text"],
            "OCR recognized content"
        )

        mock_ocr.assert_called_once()


if __name__ == "__main__":
    unittest.main()

