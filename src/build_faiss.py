
import faiss
import numpy as np


def build_faiss_index(embeddings):

    vectors = np.asarray(embeddings, dtype="float32")

    if vectors.ndim != 2 or vectors.shape[0] == 0:
        raise ValueError("Embeddings must be a non-empty 2D array.")

    dimension = vectors.shape[1]

    index = faiss.IndexFlatL2(dimension)

    index.add(vectors)

    return index


def filter_chunks_by_subject(all_chunks, selected_subject):

    if selected_subject == "All Subjects":
        return all_chunks

    return [
        chunk for chunk in all_chunks
        if chunk["source"].startswith(selected_subject + "/")
    ]
