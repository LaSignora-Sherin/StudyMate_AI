
from pathlib import Path


def create_subject(subject_name, documents_dir):

    subject_name = subject_name.strip()

    if not subject_name:
        raise ValueError("Subject name cannot be empty.")

    if subject_name in (".", ".."):
        raise ValueError("Invalid subject name.")

    invalid_characters = '<>:"/\\|?*'

    if any(
        char in invalid_characters or ord(char) < 32
        for char in subject_name
    ):
        raise ValueError("Subject name contains invalid characters.")

    if subject_name.endswith("."):
        raise ValueError("Subject name cannot end with a period.")

    reserved_names = {
        "CON", "PRN", "AUX", "NUL",
        *(f"COM{i}" for i in range(1, 10)),
        *(f"LPT{i}" for i in range(1, 10))
    }

    if subject_name.upper() in reserved_names:
        raise ValueError("Reserved folder name.")

    documents_path = Path(documents_dir)
    documents_path.mkdir(parents=True, exist_ok=True)

    existing_subjects = [
        folder.name.casefold()
        for folder in documents_path.iterdir()
        if folder.is_dir()
    ]

    if subject_name.casefold() in existing_subjects:
        raise ValueError("Subject already exists.")

    subject_path = documents_path / subject_name
    subject_path.mkdir(parents=True, exist_ok=False)

    return subject_path


def list_subjects(documents_dir):

    documents_path = Path(documents_dir)

    if not documents_path.exists():
        return []

    return sorted(
        folder.name
        for folder in documents_path.iterdir()
        if folder.is_dir()
    )
