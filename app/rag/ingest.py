import uuid
import shutil

from pathlib import Path

from langchain_text_splitters import RecursiveCharacterTextSplitter
from langchain_chroma import Chroma
from langchain_core.documents import Document

from app.rag.embeddings import embeddings
from app.rag.cache import vectorstore_exists


MARKDOWN_DIR = Path("app/markdown")
CHROMA_DIR = Path("app/rag/vectorstore")


def detect_section_type(text: str):

    text = text.lower()

    if any(word in text for word in [
        "login",
        "authentication",
        "password",
        "jwt",
        "token"
    ]):
        return "security"

    if any(word in text for word in [
        "api",
        "endpoint",
        "request",
        "response"
    ]):
        return "api"

    if any(word in text for word in [
        "payment",
        "transaction",
        "checkout"
    ]):
        return "payment"

    return "functional"


def ingest_documents(force_rebuild=False):

    # Skip rebuilding if vector DB already exists
    if vectorstore_exists() and not force_rebuild:

        print("Using cached vector database")

        return

    print("Building vector database...")

    # Remove old DB if rebuilding
    if force_rebuild and CHROMA_DIR.exists():

        shutil.rmtree(CHROMA_DIR)

        print("Old vector database removed")

    splitter = RecursiveCharacterTextSplitter(
        chunk_size=700,
        chunk_overlap=100
    )

    docs = []

    for file in MARKDOWN_DIR.glob("*.md"):

        print(f"Embedding: {file.name}")

        content = file.read_text(
            encoding="utf-8",
            errors="ignore"
        )

        chunks = splitter.split_text(content)

        for index, chunk in enumerate(chunks):

            section_type = detect_section_type(chunk)

            doc = Document(
                page_content=chunk,
                metadata={
                    "source": file.name,
                    "chunk_id": str(uuid.uuid4()),
                    "section_type": section_type,
                    "chunk_index": index
                }
            )

            docs.append(doc)

    Chroma.from_documents(
        documents=docs,
        embedding=embeddings,
        persist_directory=str(CHROMA_DIR)
    )

    print(f"Ingested {len(docs)} chunks")