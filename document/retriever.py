
import math
import re
from typing import List

from nltk.stem import PorterStemmer


STOPWORDS = {
    "a", "an", "the", "and", "or", "but", "if",
    "is", "are", "was", "were", "be", "been",
    "being", "to", "of", "in", "on", "for", "with",
    "by", "at", "from", "as", "this", "that", "these",
    "those", "it", "its", "i", "you", "he", "she",
    "we", "they", "them", "their", "what", "which",
    "who", "when", "where", "how", "does", "do",
    "did", "can", "could", "would", "should", "will",
    "shall", "may", "might", "must", "have", "has",
    "had", "not", "no", "yes", "about", "into",
    "than", "then", "there", "here", "such"
}

stemmer = PorterStemmer()


def tokenize(text: str) -> List[str]:
    if not isinstance(text, str):
        return []

    tokens = re.findall(r"[^\W_]+", text.lower(), flags=re.UNICODE)

    return [
        stemmer.stem(token)
        for token in tokens
        if token not in STOPWORDS
    ]


def chunk_text(
    text: str,
    chunk_size: int = 100,
    overlap: int = 20
) -> List[str]:

    if not isinstance(text, str):
        raise TypeError("Document text must be a string.")

    if chunk_size <= 0:
        raise ValueError("chunk_size must be greater than zero.")

    if overlap < 0 or overlap >= chunk_size:
        raise ValueError("Invalid overlap value.")

    text = text.strip()

    if not text:
        return []

    # Preserve numbered clauses and their content.
    clause_pattern = re.compile(
        r"(?m)^\s*(?=\d+\.\s+)"
    )

    sections = clause_pattern.split(text)

    chunks = []

    for section in sections:
        section = section.strip()

        if not section:
            continue

        words = section.split()

        if len(words) <= chunk_size:
            chunks.append(section)
            continue

        start = 0

        while start < len(words):
            end = start + chunk_size
            chunks.append(" ".join(words[start:end]))

            if end >= len(words):
                break

            start = end - overlap

    return chunks


def search_chunks(
    query: str,
    chunks: List[str],
    top_k: int = 3,
    k1: float = 1.5,
    b: float = 0.75
) -> List[dict]:

    if not isinstance(query, str):
        raise TypeError("Query must be a string.")

    if not isinstance(chunks, list):
        raise TypeError("Chunks must be provided as a list.")

    if top_k <= 0 or not chunks:
        return []

    if k1 <= 0 or not 0 <= b <= 1:
        raise ValueError("Invalid BM25 parameters.")

    query_tokens = list(dict.fromkeys(tokenize(query)))

    if not query_tokens:
        return []

    tokenized_chunks = [tokenize(chunk) for chunk in chunks]

    valid_chunks = [
        (index, tokens)
        for index, tokens in enumerate(tokenized_chunks)
        if tokens
    ]

    if not valid_chunks:
        return []

    document_count = len(valid_chunks)

    average_length = (
        sum(len(tokens) for _, tokens in valid_chunks)
        / document_count
    )

    document_frequency = {}

    for _, tokens in valid_chunks:
        for term in set(tokens):
            document_frequency[term] = (
                document_frequency.get(term, 0) + 1
            )

    results = []

    for index, tokens in valid_chunks:

        term_frequencies = {}

        for term in tokens:
            term_frequencies[term] = (
                term_frequencies.get(term, 0) + 1
            )

        document_length = len(tokens)
        score = 0.0
        matched_terms = 0

        for term in query_tokens:

            frequency = term_frequencies.get(term, 0)

            if frequency == 0:
                continue

            matched_terms += 1

            df = document_frequency[term]

            idf = math.log(
                1 + (document_count - df + 0.5) / (df + 0.5)
            )

            denominator = frequency + k1 * (
                1 - b + b * document_length / average_length
            )

            score += idf * (
                frequency * (k1 + 1) / denominator
            )

        # Require stronger lexical overlap.
        if matched_terms == 0:

            continue

        coverage = matched_terms / len(query_tokens)

        results.append({
            "chunk_id": index,
            "text": chunks[index],
            "score": round(score, 4),
            "matched_terms": matched_terms,
            "coverage": round(coverage, 4)
        })

    results.sort(
        key=lambda item: (
            item["score"],
            item["coverage"]
        ),
        reverse=True
    )

    return results[:top_k]
