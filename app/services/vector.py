import chromadb
from chromadb.utils import embedding_functions
from app.core.config import settings
from typing import List, Dict, Any

class VectorService:
    def __init__(self):
        self.client = chromadb.PersistentClient(path=settings.VECTOR_DB_PATH)
        self.embedding_fn = embedding_functions.SentenceTransformerEmbeddingFunction(
            model_name=settings.EMBEDDING_MODEL
        )
        self.collection = self.client.get_or_create_collection(
            name="incidents", 
            embedding_function=self.embedding_fn
        )

    def add_incident(self, incident_id: int, text: str, metadata: Dict[str, Any]):
        self.collection.upsert(
            documents=[text],
            metadatas=[metadata],
            ids=[str(incident_id)]
        )

    def search_similar(self, query: str, n_results: int = 5):
        results = self.collection.query(
            query_texts=[query],
            n_results=n_results
        )
        return results

    def delete_incident(self, incident_id: int):
        self.collection.delete(ids=[str(incident_id)])
