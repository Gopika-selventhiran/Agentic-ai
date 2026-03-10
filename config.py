import os
from dotenv import load_dotenv

load_dotenv()

OPENAI_API_KEY = os.getenv("OPENAI_API_KEY")

PDF_FOLDER = "pdfs"
VECTOR_DB = "vector_database"

CHUNK_SIZE = 700
CHUNK_OVERLAP = 100