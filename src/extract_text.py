
from pathlib import Path
from pypdf import PdfReader

try:
    from .ocr_utils import extract_text_with_ocr
except ImportError:
    from ocr_utils import extract_text_with_ocr

def extract_documents(documents_dir):

    documents = {}

    documents_path = Path(documents_dir)

    if not documents_path.exists():
        raise FileNotFoundError(
            f"Documents directory not found: {documents_path}"
        )

    for pdf_file in sorted(documents_path.rglob("*.pdf")):

        try:
            reader = PdfReader(pdf_file)

            if reader.is_encrypted:
                print(f"Skipping encrypted PDF: {pdf_file.name}")
                continue

            extracted_text = ""

            for page_number, page in enumerate(
                reader.pages,
                start=1
            ):

                text = page.extract_text()

                # Use RapidOCR when normal extraction returns no text
                if not text or not text.strip():
                    text = extract_text_with_ocr(
                        pdf_file,
                        page_number
                    )

                if text and text.strip():
                    extracted_text += text.strip() + "\n"

            source = pdf_file.relative_to(
                documents_path
            ).as_posix()

            if extracted_text.strip():
                documents[source] = extracted_text

        except Exception as e:
            print(f"Error extracting {pdf_file.name}: {e}")

    return documents


def extract_documents_with_pages(documents_dir):

    documents = {}

    documents_path = Path(documents_dir)

    if not documents_path.exists():
        raise FileNotFoundError(
            f"Documents directory not found: {documents_path}"
        )

    for pdf_file in sorted(documents_path.rglob("*.pdf")):

        try:
            reader = PdfReader(pdf_file)

            if reader.is_encrypted:
                print(f"Skipping encrypted PDF: {pdf_file.name}")
                continue

            pages = []

            for page_number, page in enumerate(
                reader.pages,
                start=1
            ):

                text = page.extract_text()

                # Use RapidOCR when normal extraction returns no text
                if not text or not text.strip():
                    text = extract_text_with_ocr(
                        pdf_file,
                        page_number
                    )

                if text and text.strip():

                    pages.append({
                        "page": page_number,
                        "text": text.strip()
                    })

            source = pdf_file.relative_to(
                documents_path
            ).as_posix()

            if pages:
                documents[source] = pages

        except Exception as e:
            print(f"Error extracting {pdf_file.name}: {e}")

    return documents
