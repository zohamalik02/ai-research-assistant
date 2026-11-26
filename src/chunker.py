def chunk_text(text: str, chunk_size: int = 500, overlap: int = 50) -> list[str]:
    """
    Splits a long text into smaller chunks with a specified character length and overlap.
    
    Args:
        text (str): The raw document text.
        chunk_size (int): Maximum length of each chunk in characters.
        overlap (int): Number of overlapping characters between consecutive chunks.
        
    Returns:
        list[str]: A list of text chunks.
    """
    if not text:
        return []

    chunks = []
    start = 0
    text_length = len(text)

    while start < text_length:
        end = min(start + chunk_size, text_length)
        chunk = text[start:end]
        chunks.append(chunk)
        
        # Move the start pointer forward, leaving room for the overlap
        start += chunk_size - overlap

    return chunks