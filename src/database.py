import chromadb
from sentence_transformers import SentenceTransformer
from src.config import CHROMA_DB_DIR, EMBEDDING_MODEL


class VectorDatabase:
    def __init__(self):
        self.client = chromadb.PersistentClient(path=CHROMA_DB_DIR)

        self.collection = self.client.get_or_create_collection(
            name="sports_articles"
        )

        self.embedding_model = SentenceTransformer(EMBEDDING_MODEL)

    def add_documents(self, documents):
        if not documents:
            return

        embeddings = self.embedding_model.encode(documents).tolist()

        ids = [str(i) for i in range(len(documents))]

        self.collection.add(
            documents=documents,
            embeddings=embeddings,
            ids=ids
        )

    def search(self, query, n_results=5):
        query_embedding = self.embedding_model.encode([query]).tolist()[0]

        results = self.collection.query(
            query_embeddings=[query_embedding],
            n_results=n_results
        )

        return results["documents"][0]