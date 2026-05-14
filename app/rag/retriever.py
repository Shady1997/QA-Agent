from langchain_community.vectorstores import Chroma

from app.rag.embeddings import embeddings

CHROMA_DIR = "app/rag/vectorstore"

vectorstore = Chroma(
    persist_directory=CHROMA_DIR,
    embedding_function=embeddings
)

retriever = vectorstore.as_retriever(
    search_kwargs={"k": 5}
)


def retrieve_context(query: str):

    docs = retriever.invoke(query)

    return "\n\n".join([
        doc.page_content for doc in docs
    ])