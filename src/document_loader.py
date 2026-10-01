import os


def load_document(file_path: str) -> str:
    """Reads and returns the text content of a local document file.

    Raises FileNotFoundError if the path does not exist.
    """
    if not os.path.exists(file_path):
        raise FileNotFoundError(f"Document not found at path: {file_path}")

    with open(file_path, "r", encoding="utf-8") as f:
        content = f.read().strip()

    if not content:
        raise ValueError(f"Document at {file_path} is empty.")

    return content