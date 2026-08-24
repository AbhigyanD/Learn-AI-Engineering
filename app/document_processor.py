def clean_document(text: str) -> str:
    """
    Cleans the input document text by removing unwanted characters and formatting.

    Args:
        text (str): The raw text of the document.
    """
    if text is None:
        return ""
    text = text.strip()  # Remove leading and trailing whitespace
    text = " ".join(text.splitlines())  # Replace newlines with spaces
    text = " ".join(text.split())  # Replace multiple spaces with a single space
    text = text.replace("\r\n", "\n").replace("\r", "\n")  # Normalize line endings
    return text

def chunk_document(text: str, chunk_size: int = 500, overlap: int = 50) -> list[str]:
    """
    Splits the cleaned document text into chunks of specified size with optional overlap.

    Args:
        text (str): The cleaned text of the document.
        chunk_size (int): The maximum size of each chunk.
        overlap (int): The number of overlapping characters between chunks.
    """
    if not text:
        return []

    if chunk_size <= 0:
        raise ValueError("chunk_size must be a positive integer.")
    if overlap < 0:
        raise ValueError("overlap must be a non-negative integer.")
    if overlap >= chunk_size:
        raise ValueError("overlap must be less than chunk_size.")

    chunks = []
    step = chunk_size - overlap
    for i in range(0, len(text), step):
        chunk = text[i:i + chunk_size] # Get the chunk of text
        if chunk:  # Only add non-empty chunks
            chunks.append(chunk)
    return chunks

def document_statistics(text: str) -> dict:
    return {
        "characters": len(text),
        "words": len(text.split()),
        "lines": len(text.splitlines())
    }

class DocumentProcessor:
    def __init__(self, chunk_size: int = 500):
        self.chunk_size = chunk_size

    def clean(self, text: str) -> str:
        return clean_document(text)

    def chunk(self, text: str) -> list[str]:
        return chunk_document(text, chunk_size=self.chunk_size)

    def statistics(self, text: str) -> dict:
        return document_statistics(text)