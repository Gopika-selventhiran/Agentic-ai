from langchain.vectorstores import Chroma
from pdf_loader import load_pdfs
from text_splitter import split_text
from embeddings_model import get_embeddings
from config import VECTOR_DB


def create_database():

    docs = load_pdfs()

    chunks = split_text(docs)

    embeddings = get_embeddings()

    db = Chroma.from_documents(
        chunks,
        embeddings,
        persist_directory=VECTOR_DB
    )

    db.persist()

    return db


def load_database():

    embeddings = get_embeddings()

    db = Chroma(
        persist_directory=VECTOR_DB,
        embedding_function=embeddings
    )

    return db