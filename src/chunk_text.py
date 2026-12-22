
def validate_chunk_settings(chunk_size, overlap):

    if not isinstance(chunk_size, int) or chunk_size <= 0:
        raise ValueError("chunk_size must be a positive integer.")

    if not isinstance(overlap, int) or overlap < 0:
        raise ValueError("overlap must be a non-negative integer.")

    if overlap >= chunk_size:
        raise ValueError("overlap must be smaller than chunk_size.")


def create_chunks(documents, chunk_size=500, overlap=50):

    validate_chunk_settings(chunk_size, overlap)

    all_chunks = []

    step = chunk_size - overlap

    for filename, text in documents.items():

        start = 0

        while start < len(text):

            end = start + chunk_size
            chunk = text[start:end]

            if chunk.strip():

                all_chunks.append({
                    "source": filename,
                    "text": chunk.strip()
                })

            start += step

    return all_chunks


def create_page_aware_chunks(documents, chunk_size=500, overlap=50):

    validate_chunk_settings(chunk_size, overlap)

    all_chunks = []

    step = chunk_size - overlap

    for filename, pages in documents.items():

        for page_data in pages:

            text = page_data["text"]
            page_number = page_data["page"]

            start = 0

            while start < len(text):

                end = start + chunk_size
                chunk = text[start:end]

                if chunk.strip():

                    all_chunks.append({
                        "source": filename,
                        "page": page_number,
                        "text": chunk.strip()
                    })

                start += step

    return all_chunks
