
from search_faiss import search_faiss


def search_selected_subject(
    question,
    model,
    subject_indexes,
    selected_subject,
    top_k=3
):

    if selected_subject not in subject_indexes:
        raise ValueError(
            f"Subject '{selected_subject}' does not exist."
        )

    selected_data = subject_indexes[selected_subject]

    results = search_faiss(
        question=question,
        model=model,
        index=selected_data["index"],
        all_chunks=selected_data["chunks"],
        top_k=top_k
    )

    return results
