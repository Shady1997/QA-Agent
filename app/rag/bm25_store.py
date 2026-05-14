from pathlib import Path

from rank_bm25 import BM25Okapi

MARKDOWN_DIR = Path("app/markdown")

documents = []
tokenized_docs = []

for file in MARKDOWN_DIR.glob("*.md"):

    text = file.read_text(encoding="utf-8")

    documents.append(text)

    tokenized_docs.append(text.lower().split())

bm25 = BM25Okapi(tokenized_docs)


def bm25_search(query: str, top_k=3):

    tokenized_query = query.lower().split()

    scores = bm25.get_scores(tokenized_query)

    ranked = sorted(
        zip(documents, scores),
        key=lambda x: x[1],
        reverse=True
    )

    return [doc for doc, score in ranked[:top_k]]