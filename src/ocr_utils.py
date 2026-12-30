
from pathlib import Path

import numpy as np
import pymupdf
from PIL import Image
from rapidocr import RapidOCR


# Initialize the OCR engine once and reuse it
ocr_engine = RapidOCR()


def extract_text_with_ocr(pdf_path, page_number):
    """
    Extract text from a scanned PDF page using RapidOCR.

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

        # Convert image bytes into a NumPy array
        image_array = np.frombuffer(
            pix.samples,
            dtype=np.uint8
        ).reshape(
            pix.height,
            pix.width,
            3
        )

        # Convert RGB to BGR for RapidOCR
        image_array = image_array[:, :, ::-1].copy()

        # Recognize text
        result = ocr_engine(image_array)

        if not result or not result.txts:
            return ""

        return "\n".join(result.txts).strip()


def extract_text_from_image(image_file):
    """
    Extract text from an uploaded question image using RapidOCR.
    Supports JPG, JPEG and PNG images.
    """

    # Open uploaded image and convert to RGB
    image = Image.open(image_file).convert("RGB")

    # Convert image into a NumPy array
    image_array = np.array(image)

    # Convert RGB to BGR for RapidOCR
    image_array = image_array[:, :, ::-1].copy()

    # Recognize text
    result = ocr_engine(image_array)

    if not result or not result.txts:
        return ""

    return "\n".join(result.txts).strip()
