
from document.processor import extract_text
from document.retriever import chunk_text, search_chunks


def search_document(file_path: str, query: str) -> dict:
    """Search a document and return relevant evidence."""

    try:
        if not isinstance(query, str) or not query.strip():
            return {
                "success": False,
                "message": "Search query cannot be empty.",
                "results": []
            }

        text = extract_text(file_path)

        chunks = chunk_text(
            text,
            chunk_size=100,
            overlap=20
        )

        results = search_chunks(
            query=query,
            chunks=chunks,
            top_k=3
        )

        if not results:
            return {
                "success": True,
                "message": "No relevant information found.",
                "results": []
            }

        return {
            "success": True,
            "message": "Relevant evidence retrieved successfully.",
            "results": [
                {
                    "chunk_id": item["chunk_id"],
                    "text": item["text"],
                    "score": item["score"],
                    "coverage": item["coverage"]
                }
                for item in results
            ]
        }

    except Exception as error:
        return {
            "success": False,
            "message": f"Document search failed: {error}",
            "results": []
        }


def get_document_summary(file_path: str) -> dict:
    """Retrieve document text for general summarization."""

    try:
        text = extract_text(file_path)

        return {
            "success": True,
            "text": text
        }

    except Exception as error:
        return {
            "success": False,
            "message": f"Document retrieval failed: {error}"
        }
