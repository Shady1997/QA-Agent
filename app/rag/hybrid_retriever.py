from rank_bm25 import BM25Okapi

from langchain_chroma import Chroma

from app.rag.embeddings import embeddings


CHROMA_DIR = "app/rag/vectorstore"


# =========================================================
# VECTOR STORE
# =========================================================

vectorstore = Chroma(
    persist_directory=CHROMA_DIR,
    embedding_function=embeddings
)


# =========================================================
# HYBRID SEARCH
# =========================================================

def hybrid_search(
    query: str,
    k: int = 5,
    filter_metadata: dict | None = None
):

    # -----------------------------------------
    # VECTOR SEARCH
    # -----------------------------------------

    vector_results = vectorstore.similarity_search(
        query=query,
        k=k,
        filter=filter_metadata
    )

    # -----------------------------------------
    # BM25 SEARCH
    # -----------------------------------------

    corpus = [
        doc.page_content
        for doc in vector_results
    ]

    if not corpus:

        return ""

    tokenized_corpus = [
        doc.split()
        for doc in corpus
    ]

    bm25 = BM25Okapi(tokenized_corpus)

    tokenized_query = query.split()

    bm25_scores = bm25.get_scores(tokenized_query)

    ranked = sorted(
        zip(vector_results, bm25_scores),
        key=lambda x: x[1],
        reverse=True
    )

    # -----------------------------------------
    # FINAL RESULTS
    # -----------------------------------------

    final_docs = [
        doc.page_content
        for doc, score in ranked[:k]
    ]

    return "\n\n".join(final_docs)