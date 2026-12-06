
from pathlib import Path
import pymupdf


SUPPORTED_EXTENSIONS = {".pdf", ".txt"}


class DocumentProcessingError(Exception):
    """Raised when a document cannot be processed."""


def extract_text(file_path: str) -> str:
    path = Path(file_path)

    if not path.exists():
        raise DocumentProcessingError("The file was not found.")

    if path.suffix.lower() not in SUPPORTED_EXTENSIONS:
        raise DocumentProcessingError(
            "Unsupported file type. Please upload a PDF or TXT file."
        )

    try:
        if path.suffix.lower() == ".txt":
            text = path.read_text(encoding="utf-8")
        else:
            with pymupdf.open(path) as pdf:
                text = "\n".join(page.get_text() for page in pdf)

    except Exception as error:
        raise DocumentProcessingError(
            f"Could not read the document: {error}"
        ) from error

    text = text.strip()

    if not text:
        raise DocumentProcessingError(
            "No readable text found in this document."
        )

    return text
