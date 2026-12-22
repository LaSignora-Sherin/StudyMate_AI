
import unittest
from unittest.mock import patch, MagicMock

from pathlib import Path
import sys

sys.path.append(
    str(Path(__file__).resolve().parent.parent / "src")
)

from ocr_utils import extract_text_with_ocr


class TestOCR(unittest.TestCase):

    @patch("ocr_utils.pytesseract.image_to_string")
    @patch("ocr_utils.pymupdf.open")
    def test_extract_text_with_ocr(
        self,
        mock_open,
        mock_ocr
    ):

        mock_pdf = MagicMock()
        mock_page = MagicMock()
        mock_pix = MagicMock()

        mock_open.return_value.__enter__.return_value = mock_pdf

        mock_pdf.__len__.return_value = 1
        mock_pdf.__getitem__.return_value = mock_page

        mock_page.get_pixmap.return_value = mock_pix

        mock_pix.width = 100
        mock_pix.height = 100
        mock_pix.samples = bytes(30000)

        mock_ocr.return_value = "Python is easy to learn."

        with patch("ocr_utils.Image.frombytes") as mock_image:

            mock_image.return_value = MagicMock()

            with patch("ocr_utils.Path.exists", return_value=True):

                result = extract_text_with_ocr(
                    "sample.pdf",
                    1
                )

        self.assertEqual(
            result,
            "Python is easy to learn."
        )

    def test_missing_pdf(self):

        with patch("ocr_utils.Path.exists", return_value=False):

            with self.assertRaises(FileNotFoundError):

                extract_text_with_ocr(
                    "missing.pdf",
                    1
                )


    @patch("ocr_utils.pymupdf.open")
    def test_invalid_page_number(self, mock_open):

        mock_pdf = MagicMock()

        mock_open.return_value.__enter__.return_value = mock_pdf

        mock_pdf.__len__.return_value = 2

        with patch("ocr_utils.Path.exists", return_value=True):

            with self.assertRaises(ValueError):

                extract_text_with_ocr(
                    "sample.pdf",
                    5
                )


if __name__ == "__main__":
    unittest.main()
