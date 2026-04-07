# tools/retriever.py
import chromadb
from models.embeddings import Embeddings

class ReferenceRetriever:
    def __init__(self):
        self.db = chromadb.Client()
        self.embedder = Embeddings()
        self.collection = self.db.get_or_create_collection("creative_refs")

    def add_reference(self, text):
        emb = self.embedder.embed(text)
        self.collection.add(documents=[text], embeddings=[emb])

    def retrieve(self, concepts):
        query_emb = self.embedder.embed(concepts)
        results = self.collection.query(query_embeddings=[query_emb], n_results=3)
        return results["documents"][0]