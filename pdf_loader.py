import os
from langchain_community.document_loaders import PyPDFLoader
from config import PDF_FOLDER

def load_pdfs():

    documents = []

    for file in os.listdir(PDF_FOLDER):

        if file.endswith(".pdf"):

            path = os.path.join(PDF_FOLDER, file)

            loader = PyPDFLoader(path)

            pages = loader.load()

            documents.extend(pages)

    return documents