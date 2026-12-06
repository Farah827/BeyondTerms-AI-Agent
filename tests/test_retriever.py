
from document.processor import extract_text
from document.retriever import chunk_text, search_chunks


def test_contract_search():
    text = extract_text("samples/sample_contract.txt")

    chunks = chunk_text(text, chunk_size=50, overlap=10)

    results = search_chunks(
        "What are the cancellation requirements?",
        chunks,
        top_k=3
    )

    assert results, "No relevant results found."

    print("\nSearch results:")
    for result in results:
        print(result["text"])
        print("Score:", result["score"])


if __name__ == "__main__":
    test_contract_search()
