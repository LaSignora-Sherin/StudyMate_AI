
from pathlib import Path

import pymupdf
import pytesseract
from PIL import Image


def extract_text_with_ocr(pdf_path, page_number):
    """
    Extract text from a PDF page using OCR.

    page_number is 1-based.
    """

    pdf_path = Path(pdf_path)

    if not pdf_path.exists():
        raise FileNotFoundError(
            f"PDF not found: {pdf_path}"
        )

    if page_number < 1:
        raise ValueError(
            "Page number must start from 1."
        )

    with pymupdf.open(pdf_path) as pdf:

        if page_number > len(pdf):
            raise ValueError(
                f"Page {page_number} does not exist."
            )

        page = pdf[page_number - 1]

        # Convert PDF page into an image
        pix = page.get_pixmap(
            matrix=pymupdf.Matrix(2, 2),
            alpha=False
        )

        image = Image.frombytes(
            "RGB",
            [pix.width, pix.height],
            pix.samples
        )

        # Recognize text using Tesseract
        extracted_text = pytesseract.image_to_string(
            image,
            lang="eng"
        )

        return extracted_text.strip()
