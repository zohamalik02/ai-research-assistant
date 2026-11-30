from pathlib import Path


def load_documents_from_folder(folder_path: str = "data") -> list[dict[str, str]]:
    """Loads all non-empty .txt files from a folder and returns their filename and text."""
    folder = Path(folder_path)
    if not folder.exists() or not folder.is_dir():
        raise FileNotFoundError(f"Folder not found: '{folder_path}'")

    documents: list[dict[str, str]] = []
    for file_path in sorted(folder.glob("*.txt")):
        if not file_path.is_file():
            continue

        content = file_path.read_text(encoding="utf-8").strip()
        if content:
            documents.append({
                "filename": file_path.name,
                "source": str(file_path),
                "text": content,
            })

    return documents