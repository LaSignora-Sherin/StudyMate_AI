
from build_faiss import (
    build_faiss_index,
    filter_chunks_by_subject
)


def build_subject_indexes(all_chunks, embeddings, subject_names):

    if len(all_chunks) != len(embeddings):
        raise ValueError(
            "Number of chunks must match number of embeddings."
        )

    subject_indexes = {}

    # Build the All Subjects index
    subject_indexes["All Subjects"] = {
        "chunks": all_chunks,
        "index": build_faiss_index(embeddings)
    }

    # Build individual subject indexes
    for subject in subject_names:

        filtered_chunks = filter_chunks_by_subject(
            all_chunks,
            subject
        )

        if not filtered_chunks:
            continue

        # Find positions of chunks belonging to this subject
        matching_positions = [
            i
            for i, chunk in enumerate(all_chunks)
            if chunk["source"].startswith(subject + "/")
        ]

        # Select matching embeddings
        matching_embeddings = embeddings[matching_positions]

        # Build the subject-specific index
        subject_indexes[subject] = {
            "chunks": filtered_chunks,
            "index": build_faiss_index(matching_embeddings)
        }

    return subject_indexes
