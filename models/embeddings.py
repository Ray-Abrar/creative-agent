# models/embeddings.py
from sentence_transformers import SentenceTransformer
from dotenv import load_dotenv
import os

load_dotenv()

class Embeddings:
    def __init__(self):
        model_name = os.getenv("EMBEDDING_MODEL", "BAAI/bge-small-en")
        self.model = SentenceTransformer(model_name)

    def embed(self, text):
        return self.model.encode([text])[0]